"""Common gravity-residual machinery for both surveys (rules in CRITERIA.md).
Input: a standardized per-spectrum DataFrame with columns
 sid, spec, teff, logg_spec, feh, snr, plx, plx_err, G, BP, RP, ks, ruwe, ipd, nss, dup, excess, b  (+ survey extras)
"""
import numpy as np, pandas as pd, sys
W = "gravity_census"
sys.path.insert(0, f"{W}/scripts")
import phys

TR = [(3800, 4200), (4200, 4600), (4600, 5000), (5000, 5500), (5500, 6000), (6000, 6500)]
SNB = {"lamost": [30, 50, 80, 130], "apogee": [30, 70, 150, 300]}


def mad(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x))) if len(x) else np.nan


def cstar_sig(d):
    x = d.BP - d.RP
    f = np.where(x < 0.5, 1.154360 + 0.033772 * x + 0.032277 * x**2,
                 np.where(x < 4, 1.162004 + 0.011464 * x + 0.049255 * x**2 - 0.005879 * x**3, 1.057572 + 0.140537 * x))
    C = d.excess - f
    return C / (0.0059898 + 8.817481e-12 * d.G ** 7.618399)


def prepare(d, survey, use_ks=True):
    d = d[d.teff.notna() & d.feh.notna() & d.logg_spec.notna() & (d.plx > 0)].copy()
    d["bprp"] = d.BP - d.RP
    d["MG"] = d.G + 5 * np.log10(d.plx / 100)
    d["cs"] = cstar_sig(d)
    if use_ks:
        d["loggL"] = phys.loggL_ks(d.ks.values, d.plx.values, d.teff.values, d.feh.values)
    else:
        d["loggL"] = phys.loggL_g(d.G.values, d.plx.values, d.teff.values, d.feh.values)
    e = SNB[survey]
    d["sc"] = np.select([d.snr < e[1], d.snr < e[2], d.snr < e[3]], [0, 1, 2], 3)
    d["tc"] = np.floor(d.teff / 100).astype(int)
    d["mc"] = np.floor((d.feh + 3.0) / 0.2).astype(int)
    d["tr"] = -1
    for k, (a, b) in enumerate(TR):
        d.loc[(d.teff >= a) & (d.teff < b), "tr"] = k
    d["dl"] = d.logg_spec - d.loggL
    q = (d.plx / d.plx_err >= 20) & (d.b.abs() >= 10) & (~d.dup.astype(bool)) & (d.cs.abs() < 3) & d.snr.ge(30) & d.tr.ge(0)
    q &= d.teff.notna() & d.logg_spec.notna() & d.feh.notna() & np.isfinite(d.loggL)
    d["qual"] = q
    d["single"] = (d.ruwe < 1.2) & (d.ipd <= 2) & (d.nss == 0)
    return d


def control_medians(d, extra_single=None):
    """clean single dwarfs, one spectrum per star (highest S/N)."""
    m = d.qual & d.single & (d.loggL >= 4.10)
    if extra_single is not None: m &= extra_single
    c = d[m].sort_values("snr", ascending=False).drop_duplicates("sid")
    m3 = c.groupby(["tc", "mc", "sc"]).agg(dmed3=("dl", "median"), n3=("dl", "size")).reset_index()
    m2 = c.groupby(["tc", "mc"]).agg(dmed2=("dl", "median"), lmed=("loggL", "median"), n2=("dl", "size"), smed=("logg_spec", "median")).reset_index()
    return c, m3, m2


def apply_cells(d, m3, m2):
    d = d.drop(columns=[c for c in ["dmed3", "n3", "dmed2", "lmed", "n2", "smed"] if c in d.columns])
    d = d.merge(m3, on=["tc", "mc", "sc"], how="left").merge(m2, on=["tc", "mc"], how="left")
    dmed = np.where(d.n3 >= 30, d.dmed3, np.where(d.n2 >= 30, d.dmed2, np.nan))
    d["r"] = d.dl - dmed
    d["delta"] = np.where(d.n2 >= 30, d.loggL - d.lmed, np.nan)
    return d


def sigma_table(c):
    """sigma_r per (S/N band, Teff range) from controls with r (cells >= 50)."""
    rows = []
    for (s, t), x in c[c.r.notna() & (c.n3 >= 50)].groupby(["sc", "tr"]):
        rows.append(dict(sc=s, tr=t, sig=mad(x.r), n=len(x)))
    return pd.DataFrame(rows)


def gate_a(d, col="logg_spec", nboot=200, seed=1):
    rng = np.random.default_rng(seed)
    base = d[d.qual & d.single & d.feh.between(-0.5, 0.4)]
    dw = base[base.loggL >= 4.10]; sg = base[base.loggL.between(3.50, 3.95, inclusive="left")]
    out = []
    for k, (a, b) in enumerate(TR):
        cells = []
        for tc in range(a // 100, b // 100):
            x = dw[dw.tc == tc]; y = sg[sg.tc == tc]
            if len(x) >= 30 and len(y) >= 15:
                cells.append((x[col].values, x.loggL.values, y[col].values, y.loggL.values))
        if len(cells) < 3:
            out.append(dict(tr=k, range=f"{a}-{b}", ncells=len(cells), s=np.nan, err=np.nan, n_sg=int(sum(len(c[2]) for c in cells))))
            continue
        def slope(cs):
            num = den = 0.0
            for xs, xl, ys, yl in cs:
                w = 2 / (1 / len(xs) + 1 / len(ys))
                num += w * (np.median(ys) - np.median(xs)); den += w * (np.median(yl) - np.median(xl))
            return num / den
        s0 = slope(cells); bs = []
        for _ in range(nboot):
            cs = []
            for xs, xl, ys, yl in cells:
                i = rng.integers(0, len(xs), len(xs)); j = rng.integers(0, len(ys), len(ys))
                cs.append((xs[i], xl[i], ys[j], yl[j]))
            bs.append(slope(cs))
        out.append(dict(tr=k, range=f"{a}-{b}", ncells=len(cells), s=s0, err=float(np.std(bs)), n_sg=int(sum(len(c[2]) for c in cells))))
    return pd.DataFrame(out)


def ridge_fit(c):
    """M_G ridge: quintic in BP-RP + feh + feh^2, robust, on clean single dwarfs (one per star)."""
    def X(t):
        u = (t.bprp.values - 0.85) / 0.25
        return np.vstack([u**k for k in range(6)] + [t.feh.values, t.feh.values**2]).T
    m = np.ones(len(c), bool)
    for _ in range(10):
        co, *_ = np.linalg.lstsq(X(c)[m], c.MG.values[m], rcond=None); r = c.MG.values - X(c) @ co
        s = mad(r[m]); m = np.abs(r - np.median(r[m])) < 2.5 * s
    return co, s, X


def tcolour_fit(c):
    """Teff_colour(BP-RP, feh): cubic in colour + feh + feh*colour, on clean single dwarfs at |b|>=30, d<=300 pc."""
    z = c[(c.b.abs() >= 30) & (c.plx >= 1000 / 300)]
    def X(t):
        u = t.bprp.values - 0.85; f = t.feh.values
        return np.vstack([np.ones_like(u), u, u**2, u**3, f, f * u, f**2]).T
    m = np.ones(len(z), bool)
    for _ in range(10):
        co, *_ = np.linalg.lstsq(X(z)[m], z.teff.values[m], rcond=None); r = z.teff.values - X(z) @ co
        s = mad(r[m]); m = np.abs(r - np.median(r[m])) < 3 * s
    return co, s, X, len(z)
