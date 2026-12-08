"""Own reader and 5/7/9-parameter fitter for Gaia DR4 epoch astrometry (recheck_comp).
Column meanings from the DR4 data model page 25.3.1 (saved in dl/gaia/dm_epoch_astrometry.txt).
"""
import numpy as np, pandas as pd

DATA = "census/epoch/data/ea_{}.csv"
NS_PER_YR = 365.25 * 86400e9
REF = 2017.5  # DR4 ref_epoch (Julian year)


def _arr(s, dtype=float):
    s = str(s).strip().strip("()")
    out = []
    for x in s.split(","):
        x = x.strip()
        if x in ("", "null", "None", "nan", "NaN"):
            out.append(np.nan if dtype is float else None)
        elif dtype is bool:
            out.append(x.lower() == "true")
        else:
            out.append(float(x))
    return out


def load(sid):
    d = pd.read_csv(DATA.format(sid))
    rows = []
    for _, r in d.iterrows():
        t = _arr(r.obs_time_tcb)          # ns since J2010.0 TCB, as float (precision ~ 64 ns at 3e17 fine)
        th = _arr(r.scan_pos_angle)
        w = _arr(r.centroid_pos_al)
        e = _arr(r.centroid_pos_error_al)
        u = _arr(r.used_by_agis_al, bool)
        for k in range(1, 10):           # AF1..AF9 only; SM (index 0) excluded
            if k >= len(w):
                continue
            if not (u[k] is True):
                continue
            if not (np.isfinite(w[k]) and np.isfinite(e[k]) and np.isfinite(th[k]) and np.isfinite(t[k])):
                continue
            if abs(w[k]) > 1e4 or e[k] <= 0:
                continue
            tb = t[k] + r.obs_time_bary_corr
            rows.append((r.transit_id, tb / NS_PER_YR + 2010.0 - REF, np.radians(th[k]), r.parallax_factor_al,
                         w[k], e[k], k, bool(r.multipeak), bool(r.blended)))
    c = pd.DataFrame(rows, columns=["tid", "tau", "theta", "fw", "w", "err", "ccd", "multipeak", "blended"])
    meta = dict(ra0=d.ra0.iloc[0], dec0=d.dec0.iloc[0], exn=d.agis_source_excess_noise.iloc[0],
                n_rows=len(d), n_multipeak=int(d.multipeak.sum()), n_blended=int(d.blended.sum()))
    return c, meta


def design(tau, theta, fw, npar=5):
    s, co = np.sin(theta), np.cos(theta)
    cols = [s, co, fw, tau * s, tau * co]
    if npar >= 7:
        cols += [0.5 * tau ** 2 * s, 0.5 * tau ** 2 * co]
    if npar >= 9:
        cols += [tau ** 3 / 6 * s, tau ** 3 / 6 * co]
    return np.vstack(cols).T


def wls(A, y, wt):
    Aw = A * wt[:, None]
    C = np.linalg.inv(A.T @ Aw)
    x = C @ (Aw.T @ y)
    r = y - A @ x
    return x, C, r, float(np.sum(wt * r ** 2))


def transit_level(c):
    """Aggregate CCD-level data into one weighted mean per FoV transit."""
    c = c.copy()
    c["wt"] = 1.0 / c.err ** 2
    g = c.groupby("tid")
    out = pd.DataFrame({
        "wt": g.wt.sum(),
        "n": g.wt.size(),
        "tau": g.apply(lambda x: np.sum(x.wt * x.tau) / x.wt.sum(), include_groups=False),
        "sin": g.apply(lambda x: np.sum(x.wt * np.sin(x.theta)) / x.wt.sum(), include_groups=False),
        "cos": g.apply(lambda x: np.sum(x.wt * np.cos(x.theta)) / x.wt.sum(), include_groups=False),
        "fw": g.fw.first(),
        "w": g.apply(lambda x: np.sum(x.wt * x.w) / x.wt.sum(), include_groups=False),
    })
    out["err"] = 1 / np.sqrt(out.wt)
    return out.sort_values("tau")


def design_t(tl, npar=5):
    tau, s, co, fw = tl.tau.values, tl["sin"].values, tl["cos"].values, tl.fw.values
    cols = [s, co, fw, tau * s, tau * co]
    if npar >= 7:
        cols += [0.5 * tau ** 2 * s, 0.5 * tau ** 2 * co]
    if npar >= 9:
        cols += [tau ** 3 / 6 * s, tau ** 3 / 6 * co]
    return np.vstack(cols).T
