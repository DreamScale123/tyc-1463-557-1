"""Generic control-sample statistics following CRITERIA.md."""
import numpy as np
import pandas as pd
from scipy import stats


def absmag(g, plx):
    return g + 5 * np.log10(plx) - 10.0


def locus_fit(bprp, mg, nit=10):
    m = np.isfinite(bprp) & np.isfinite(mg)
    keep = m.copy()
    p = None
    for _ in range(nit):
        p = np.polyfit(bprp[keep], mg[keep], 1)
        res = mg - np.polyval(p, bprp)
        s = 1.4826 * np.nanmedian(np.abs(res[keep] - np.nanmedian(res[keep])))
        new = m & (np.abs(res - np.nanmedian(res[keep])) < 3 * s)
        if new.sum() == keep.sum():
            break
        keep = new
    return p


def ridge_fit(bprp, mg, lo=-0.35, hi=0.5, nit=20):
    """Main-sequence ridge: linear fit iterated on stars within [lo, hi] mag of the current fit
    (asymmetric: drops evolved stars and binaries above the ridge). Start: faint half of the sample."""
    m = np.isfinite(bprp) & np.isfinite(mg)
    p = np.polyfit(bprp[m], mg[m], 1)
    res = mg - np.polyval(p, bprp)
    keep = m & (res > np.nanmedian(res[m]))
    for _ in range(nit):
        p = np.polyfit(bprp[keep], mg[keep], 1)
        res = mg - np.polyval(p, bprp)
        new = m & (res > lo) & (res < hi)
        if (new == keep).all():
            break
        keep = new
    return p


def select(pool, star, tcol, fcol, scol, dT=100, dF=0.15, sfac=1.5, min_n=50, wide=(150, 0.2, 2.0), locus=None):
    """Return (matched pool, windows used). Pool must have columns MG, BPRP.
    locus: fixed [slope, intercept] ridge (fit on the whole catalogue pool); if None, fit on matched pool."""
    def cut(dT, dF, sfac):
        m = (np.abs(pool[tcol] - star[tcol]) <= dT) & (np.abs(pool[fcol] - star[fcol]) <= dF)
        if scol is not None and np.isfinite(star.get(scol, np.nan)):
            m &= (pool[scol] >= star[scol] / sfac) & (pool[scol] <= star[scol] * sfac)
        return pool[m].copy()
    sub = cut(dT, dF, sfac)
    win = dict(dT=dT, dF=dF, sfac=sfac)
    if locus is not None:
        p = np.asarray(locus)
    else:
        p = locus_fit(sub["BPRP"].values, sub["MG"].values) if len(sub) > 20 else None
    if p is not None:
        sub["dMG"] = sub["MG"] - np.polyval(p, sub["BPRP"])
    else:
        sub["dMG"] = np.nan
    norm = sub[np.abs(sub["dMG"]) < 0.3]
    if len(norm) < min_n:
        dT, dF, sfac = wide
        sub = cut(dT, dF, sfac)
        win = dict(dT=dT, dF=dF, sfac=sfac, widened=True)
        if locus is None:
            p = locus_fit(sub["BPRP"].values, sub["MG"].values)
        sub["dMG"] = sub["MG"] - np.polyval(p, sub["BPRP"])
    win["locus"] = [float(x) for x in p] if p is not None else None
    return sub, win


def compare(x, ex, ctl, trend_cols=None, ctl_full=None, qname=""):
    """x: star value; ex: star error; ctl: array of control values (finite)."""
    c = np.asarray(ctl, float)
    c = c[np.isfinite(c)]
    n = len(c)
    if n < 5 or not np.isfinite(x):
        return dict(q=qname, n=n, star=x, err=ex, verdict="no-control" if n < 5 else "no-value")
    med = float(np.median(c)); p16, p84 = np.percentile(c, [16, 84])
    nh = int((c > x).sum()); nl = int((c < x).sum())
    pct = 100.0 * (c < x).mean()
    p_emp = min(1.0, 2 * min(nh + 1, nl + 1) / (n + 1))
    half = (p84 - p16) / 2
    exx = ex if np.isfinite(ex) else 0.0
    z = (x - med) / np.sqrt(exx ** 2 + half ** 2) if half > 0 else np.nan
    if p_emp <= 0.01 and abs(z) >= 3:
        v = "OUTLIER"
    elif p_emp <= 0.05 and abs(z) >= 2:
        v = "marginal"
    else:
        v = "normal"
    side_n = nh if x > med else nl
    return dict(q=qname, n=n, star=float(x), err=float(exx), median=med, p16=float(p16), p84=float(p84),
                pct=float(pct), n_beyond=side_n, p_emp=float(p_emp), z=float(z), verdict=v,
                p_min_possible=float(2 / (n + 1)))


def trend_resid(df, qcol, x_star, star_row, cols):
    """Fit local linear model q ~ cols on controls; return star residual vs control residual spread."""
    d = df[[qcol] + cols].dropna()
    if len(d) < 30:
        return None
    A = np.column_stack([np.ones(len(d))] + [d[c].values for c in cols])
    coef, *_ = np.linalg.lstsq(A, d[qcol].values, rcond=None)
    res = d[qcol].values - A @ coef
    a = np.array([1.0] + [star_row[c] for c in cols])
    rs = x_star - a @ coef
    s = np.percentile(res, [16, 84])
    n_beyond = int((res > rs).sum()) if rs > np.median(res) else int((res < rs).sum())
    rho = {c: float(stats.spearmanr(d[c].values, d[qcol].values).correlation) for c in cols}
    return dict(coef=[float(v) for v in coef], cols=cols, star_resid=float(rs),
                resid_p16=float(s[0]), resid_p84=float(s[1]), n_beyond=n_beyond, n=len(d), spearman=rho)


def ridge_fit2(bprp, feh, mg, lo=-0.35, hi=0.5, nit=30):
    """Ridge M_G = a + b*BPRP + c*[Fe/H], iterated on stars within [lo, hi] of the current fit."""
    m = np.isfinite(bprp) & np.isfinite(mg) & np.isfinite(feh)
    A = np.column_stack([np.ones_like(bprp), bprp, feh])
    coef, *_ = np.linalg.lstsq(A[m], mg[m], rcond=None)
    res = mg - A @ coef
    keep = m & (res > np.nanmedian(res[m]))
    for _ in range(nit):
        coef, *_ = np.linalg.lstsq(A[keep], mg[keep], rcond=None)
        res = mg - A @ coef
        new = m & (res > lo) & (res < hi)
        if (new == keep).all():
            break
        keep = new
    return coef


def add_dmg(df, coef, bcol="BPRP", fcol="feh"):
    df = df.copy()
    df["dMG"] = df["MG"] - (coef[0] + coef[1] * df[bcol] + coef[2] * df[fcol])
    return df


def select2(pool, star, tcol, fcol, scol, dT=100, dF=0.15, sfac=1.5, min_n=50, wide=(150, 0.2, 2.0)):
    """Pool must already have dMG (from ridge_fit2 over the whole catalogue pool)."""
    def cut(dT, dF, sfac):
        m = (np.abs(pool[tcol] - star[tcol]) <= dT) & (np.abs(pool[fcol] - star[fcol]) <= dF)
        if scol is not None and np.isfinite(star.get(scol, np.nan)):
            m &= (pool[scol] >= star[scol] / sfac) & (pool[scol] <= star[scol] * sfac)
        return pool[m].copy()
    sub = cut(dT, dF, sfac); win = dict(dT=dT, dF=dF, sfac=sfac)
    if (np.abs(sub["dMG"]) < 0.3).sum() < min_n:
        dT, dF, sfac = wide
        sub = cut(dT, dF, sfac); win = dict(dT=dT, dF=dF, sfac=sfac, widened=True)
    return sub, win
