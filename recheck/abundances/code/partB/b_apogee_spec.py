"""Part B supplementary (non-blind): is S1's APOGEE spectrum itself unusual in the pixels that track carbon and
nitrogen among matched normal dwarfs?  A per-pixel linear model (a first-order 'Cannon') is trained on matched
ASPCAP controls: f_j = a_j + b_j dT + c_j dlogg + d_j d[Fe/H] + e_j d[C/Fe] (+ g_j d[N/Fe]).  Offsets are relative to
S1's ASPCAP Teff/logg/[Fe/H] and to the control medians of [C/Fe], [N/Fe].  S1's spectrum is then projected onto
the carbon (and nitrogen) directions with T, logg, [Fe/H] fixed (test A) or free (test B).  Controls get the same
treatment in 10-fold cross-validation, giving the null distribution.  The label SCALE comes from ASPCAP, but the
result does not use ASPCAP's fit of S1 at all."""
import sys, os, glob, json
import numpy as np, pandas as pd
from astropy.io import fits
B = "recheck/abundances"
S1ID = 57187273
WAVE = 10 ** (4.179 + 6e-6 * np.arange(8575))
NUIS = len(sys.argv) > 1 and sys.argv[1] == "nuis"   # add ASPCAP v_sini and v_micro as nuisance labels

def load(i):
    fn = f"{B}/dl/mwm/mwmStar-0.6.0-{i}.fits"
    if not os.path.exists(fn): return None
    try:
        with fits.open(fn, memmap=False) as h:
            d = h["APOGEE/APO"].data
            if d is None or len(d) == 0: return None
            fl = np.array(d["flux"][0], float); iv = np.array(d["ivar"][0], float); co = np.array(d["continuum"][0], float)
    except Exception:
        return None
    good = np.isfinite(fl) & np.isfinite(iv) & np.isfinite(co) & (iv > 0) & (co > 0)
    f = np.where(good, fl / np.where(co > 0, co, 1), np.nan)
    ivf = np.where(good, iv * co ** 2, 0.0)
    bad = good & ((f < 0.05) | (f > 1.3)); f[bad] = np.nan; ivf[bad] = 0
    return f, ivf

ctl = pd.read_csv(f"{B}/q/partB_apogee_spec_controls.csv")
pool = pd.read_csv(f"{B}/q/ctl_aspcap_pool.csv", skiprows=1).replace(-9999, np.nan)
for _c in ["v_sini", "v_micro", "teff", "logg", "fe_h", "c_h", "n_h"]:
    pool[_c] = pd.to_numeric(pool[_c], errors="coerce")
s = pool[pool.sdss_id == S1ID].iloc[0]
S1 = load(S1ID)
F, IV, rows = [], [], []
for _, r in ctl.iterrows():
    x = load(int(r.sdss_id))
    if x is None: continue
    F.append(x[0]); IV.append(x[1]); rows.append(r)
F = np.array(F); IV = np.array(IV); L = pd.DataFrame(rows).reset_index(drop=True)
print("controls loaded", len(L), "S1 S/N", s.snr)
L = L.dropna(subset=["v_sini", "v_micro"]) if NUIS else L
keep = L.index.values; F = F[keep]; IV = IV[keep]; L = L.reset_index(drop=True)
L["cfe"] = L.c_h - L.fe_h; L["nfe"] = L.n_h - L.fe_h
s_cfe = s.c_h - s.fe_h; s_nfe = s.n_h - s.fe_h
cmed = L.cfe.median(); nmed = L.nfe[L.n_h_flags == 0].median()
SC = dict(T=100.0, g=0.1, Fe=0.1, C=0.1, N=0.1, vs=1.0, vm=0.1)

def design(df, withN):
    cols = [np.ones(len(df)), (df.teff - s.teff) / SC["T"], (df.logg - s.logg) / SC["g"], (df.fe_h - s.fe_h) / SC["Fe"]]
    if NUIS:
        cols += [(df.v_sini - s.v_sini) / SC["vs"], (df.v_micro - s.v_micro) / SC["vm"]]
    cols.append((df.cfe - cmed) / SC["C"])
    if withN: cols.append((df.nfe - nmed) / SC["N"])
    return np.column_stack(cols)

def train(X, F, IV):
    """Per-pixel weighted LS with one iteration for intrinsic scatter s2."""
    n, p = X.shape; P = F.shape[1]
    Fz = np.where(np.isfinite(F), F, 0.0); W0 = (IV > 0).astype(float)
    def solve(W):
        A = np.einsum("ip,ij,iq->jpq", X, W, X) + 1e-9 * np.eye(p)[None]
        bvec = np.einsum("ip,ij,ij->jp", X, W, Fz)
        return np.linalg.solve(A, bvec[..., None])[..., 0]   # (P, p)
    th = solve(W0)
    R = np.where(W0 > 0, Fz - X @ th.T, np.nan)
    noise = np.where(IV > 0, 1 / np.where(IV > 0, IV, 1), np.nan)
    s2 = np.clip(np.nanmean(R ** 2, 0) - np.nanmean(noise, 0), 1e-8, None)
    W = np.where(IV > 0, 1 / (np.where(IV > 0, 1 / np.where(IV > 0, IV, 1), 0) + s2[None]), 0.0)
    th = solve(W)
    # parameter uncertainties per pixel
    A = np.einsum("ip,ij,iq->jpq", X, W, X) + 1e-9 * np.eye(X.shape[1])[None]
    cov = np.linalg.inv(A)
    return th, s2, cov

PIXMASK = None   # optional boolean mask of pixels to use in fit_star

def fit_star(f, iv, th, s2, free, fixed_offsets):
    """f: star flux. free: list of column indices (>=1) to fit; fixed_offsets: dict col->value for others.
    Returns fitted offsets (in scaled units) for free columns, and chi2."""
    pred = th[:, 0].copy()
    for k, v in fixed_offsets.items(): pred += th[:, k] * v
    r = f - pred
    w = np.where((iv > 0) & np.isfinite(r), 1 / (1 / np.where(iv > 0, iv, 1) + s2), 0.0)
    if PIXMASK is not None: w = np.where(PIXMASK, w, 0.0)
    r = np.where(w > 0, r, 0.0)
    G = th[:, free]
    A = (G * w[:, None]).T @ G; b = (G * w[:, None]).T @ r
    x = np.linalg.solve(A, b); e = np.sqrt(np.diag(np.linalg.inv(A)))
    return x, e

out = {"n_controls": int(len(L)), "S1_aspcap": dict(teff=float(s.teff), logg=float(s.logg), fe_h=float(s.fe_h), cfe=float(s_cfe), nfe=float(s_nfe)),
       "control_median_cfe": float(cmed), "control_median_nfe_unflagged": float(nmed)}
for withN in [False, True]:
    tag = "TgFeCN" if withN else "TgFeC"
    m = np.ones(len(L), bool) if not withN else (L.n_h_flags == 0).values & L.nfe.notna().values
    Lm = L[m].reset_index(drop=True); Fm = F[m]; IVm = IV[m]
    X = design(Lm, withN)
    th, s2, cov = train(X, Fm, IVm)
    kC = 6 if NUIS else 4; kN = kC + 1
    # physical sanity: most carbon-sensitive pixels
    tC = th[:, kC] / np.sqrt(cov[:, kC, kC])
    top = np.argsort(-np.abs(tC))[:25]
    feats = sorted([(round(float(WAVE[j]), 1), round(float(th[j, kC]), 4), round(float(tC[j]), 1)) for j in top])
    res = {"n_train": int(len(Lm)), "top_C_pixels(wave_vac, dflux per 0.1 dex, t)": feats}
    if withN:
        tN = th[:, kN] / np.sqrt(cov[:, kN, kN]); topN = np.argsort(-np.abs(tN))[:25]
        res["top_N_pixels"] = sorted([(round(float(WAVE[j]), 1), round(float(th[j, kN]), 4), round(float(tN[j]), 1)) for j in topN])
    # S1, test A: T, logg, Fe fixed at S1's ASPCAP values (offsets 0); fit C (and N)
    free = [kC, kN] if withN else [kC]
    xA, eA = fit_star(S1[0], S1[1], th, s2, free, {})
    res["S1_testA_dCFe"] = float(xA[0] * SC["C"]); res["S1_testA_dCFe_err"] = float(eA[0] * SC["C"])
    if withN: res["S1_testA_dNFe"] = float(xA[1] * SC["N"]); res["S1_testA_dNFe_err"] = float(eA[1] * SC["N"])
    # S1, test B: all labels free
    freeB = [1, 2, 3] + ([4, 5] if NUIS else []) + [kC] + ([kN] if withN else [])
    xB, eB = fit_star(S1[0], S1[1], th, s2, freeB, {})
    iC = freeB.index(kC)
    res["S1_testB"] = dict(teff=float(s.teff + xB[0] * SC["T"]), logg=float(s.logg + xB[1] * SC["g"]), fe_h=float(s.fe_h + xB[2] * SC["Fe"]),
                           dCFe=float(xB[iC] * SC["C"]), dCFe_err=float(eB[iC] * SC["C"]))
    if withN: res["S1_testB"].update(dNFe=float(xB[iC + 1] * SC["N"]), dNFe_err=float(eB[iC + 1] * SC["N"]))
    # S1, test C: logg forced to 4.70 (compact normal-mass star; extrapolated beyond the training range)
    xC, eC = fit_star(S1[0], S1[1], th, s2, free, {2: (4.70 - s.logg) / SC["g"]})
    res["S1_testC_logg4.70_dCFe"] = float(xC[0] * SC["C"])
    if withN: res["S1_testC_logg4.70_dNFe"] = float(xC[1] * SC["N"])
    # cross-validation for controls
    rng = np.random.default_rng(0); fold = rng.integers(0, 10, len(Lm))
    cvA = np.full((len(Lm), len(free)), np.nan)
    for k in range(10):
        tr = fold != k
        thk, s2k, _ = train(X[tr], Fm[tr], IVm[tr])
        for i in np.where(~tr)[0]:
            fixed = {k: X[i, k] for k in range(1, kC)}
            x, _ = fit_star(Fm[i], IVm[i], thk, s2k, free, fixed)
            cvA[i] = x
    def cvstats(true, hat, s1val):
        ok = np.isfinite(true) & np.isfinite(hat)
        t, h = true[ok], hat[ok]
        sl = np.polyfit(t, h, 1)[0]
        return dict(n=int(ok.sum()), corr_with_aspcap=float(np.corrcoef(t, h)[0, 1]), slope_hat_vs_aspcap=float(sl),
                    median_hat=float(np.median(h)), p16=float(np.percentile(h, 16)), p84=float(np.percentile(h, 84)),
                    max_hat=float(np.max(h)), n_ge_S1=int(np.sum(h >= s1val)), pct_S1=float(100 * np.mean(h < s1val)),
                    S1_calibrated=float(s1val / sl) if sl > 0.05 else None,
                    aspcap_scatter_of_controls=float(np.std(t)))
    trueC = (Lm.cfe - cmed).values; hatC = cvA[:, 0] * SC["C"]
    res["cv_controls_C"] = cvstats(trueC, hatC, res["S1_testA_dCFe"])
    res["S1_aspcap_dCFe"] = float(s_cfe - cmed)
    if withN:
        trueN = (Lm.nfe - nmed).values; hatN = cvA[:, 1] * SC["N"]
        res["cv_controls_N"] = cvstats(trueN, hatN, res["S1_testA_dNFe"])
        res["S1_aspcap_dNFe"] = float(s_nfe - nmed)
    out[tag] = res
    print(json.dumps(res, indent=1))
json.dump(out, open(f"{B}/q/partB_apogee_spec{'_nuis' if NUIS else ''}.json", "w"), indent=1)
