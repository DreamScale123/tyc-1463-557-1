# Part B: companion exclusion maps (dark companion; mass vs period) from Gaia DR4 epoch astrometry and Gaia RV statistics.
# Usage: python3 -I companion.py <epoch data dir with ea_<id>.csv> <rv_summary.json> <out dir> [M1]
# Criteria: CRITERIA.md (Part B).  Per-transit averaging; epsilon fitted so 5-par reduced chi2 = 1; tests:
#   (a) 4 sinusoid terms at the trial period (P <= 4000 d), (b) 2 acceleration terms; each rejects at p < 0.025
#   using the noncentral chi2 of the injected signal against the OBSERVED delta-chi2 of the same test in the real data;
#   (c) RV scatter: noncentral chi2 with N-1 dof, noise = observed std; (d) second-epoch RV shifts (if given).
import sys, csv, json, math
import numpy as np
from scipy.stats import ncx2, chi2
csv.field_size_limit(10**9)
DD, RVJ, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
M1 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.9
T0 = 2739.375  # J2017.5 in days after J2010.0 (TCB), as in plxfit/fit_lib.py
STARS = {"T": 1247688175582546688, "S1": 817780125554614912, "S2": 369906845803082880, "S3": 4991372058087030144, "S4": 5040370900425205760}
RV = json.load(open(RVJ))
rng = np.random.default_rng(20261207)

def arr(s):
    s = s.strip().strip("()[]{}"); out = []
    for x in s.split(","):
        x = x.strip().strip('"')
        if x in ("", "nan", "NaN", "null"): out.append(float("nan"))
        elif x.lower() == "true": out.append(1.0)
        elif x.lower() == "false": out.append(0.0)
        else: out.append(float(x))
    return out

def load(sid):
    rows = list(csv.DictReader(open(f"{DD}/ea_{sid}.csv", newline=""))); tr = []
    for r in rows:
        try: pf = float(r["parallax_factor_al"]); bc = float(r["obs_time_bary_corr"])
        except Exception: continue
        if not (np.isfinite(pf) and np.isfinite(bc)): continue
        t = np.array(arr(r["obs_time_tcb"])); psi = np.array(arr(r["scan_pos_angle"])); w = np.array(arr(r["centroid_pos_al"]))
        e = np.array(arr(r["centroid_pos_error_al"])); used = np.array(arr(r["used_by_agis_al"]))
        k = np.arange(len(w)); m = (used == 1) & (k >= 1) & np.isfinite(w) & np.isfinite(psi) & np.isfinite(e) & np.isfinite(t)
        if m.sum() == 0: continue
        wt = 1 / e[m] ** 2
        tr.append(dict(tid=int(r["transit_id"]), t=float(np.mean((t[m] + bc) * 1e-9 / 86400.0)), psi=math.radians(float(np.mean(psi[m]))),
                       w=float(np.sum(w[m] * wt) / np.sum(wt)), e=float(1 / math.sqrt(np.sum(wt))), pf=pf, n=int(m.sum()),
                       wccd=w[m], eccd=e[m]))
    return tr, float(rows[0]["ra0"]), float(rows[0]["dec0"])

def design(tr):
    tau = np.array([(x["t"] - T0) / 365.25 for x in tr]); s = np.sin([x["psi"] for x in tr]); c = np.cos([x["psi"] for x in tr])
    pf = np.array([x["pf"] for x in tr]); return np.vstack([s, c, pf, tau * s, tau * c]).T, tau, s, c

def wls(A, y, sig):
    Aw = A / sig[:, None]; yw = y / sig; p, *_ = np.linalg.lstsq(Aw, yw, rcond=None); r = yw - Aw @ p
    return p, float(r @ r)

res = {}
for name, sid in STARS.items():
    tr, ra0, de0 = load(sid)
    # CCD-level 5-sigma clip like refit.py would be done per CCD; here clip transits whose mean deviates > 5 sigma after a first fit
    A, tau, s, c = design(tr); y = np.array([x["w"] for x in tr]); e = np.array([x["e"] for x in tr])
    p, ch = wls(A, y, e); r0 = y - A @ p
    # epsilon such that reduced chi2 = 1
    def rchi(eps):
        sig = np.sqrt(e ** 2 + eps ** 2); _, cc = wls(A, y, sig); return cc / (len(y) - 5)
    lo, hi = 0.0, 2.0
    if rchi(0.0) <= 1.0: eps = 0.0
    else:
        for _ in range(60):
            mid = 0.5 * (lo + hi); (lo, hi) = (mid, hi) if rchi(mid) > 1 else (lo, mid)
        eps = 0.5 * (lo + hi)
    sig = np.sqrt(e ** 2 + eps ** 2)
    p, ch = wls(A, y, sig); r = (y - A @ p) / sig
    keep = np.abs(r) < 5
    if (~keep).sum():
        tr = [x for x, k in zip(tr, keep) if k]; A, tau, s, c = design(tr); y = y[keep]; e = e[keep]; sig = sig[keep]
        p, ch = wls(A, y, sig)
    n = len(tr); plx = p[2]; tday = tau * 365.25
    Aw = A / sig[:, None]; Q0, _ = np.linalg.qr(Aw); yw = y / sig
    def dchi_obs(extra):
        Xw = np.hstack([Aw, extra / sig[:, None]]); Q1, _ = np.linalg.qr(Xw)
        return float(np.sum((Q1.T @ yw) ** 2) - np.sum((Q0.T @ yw) ** 2)), Q1
    acc_cols = np.vstack([0.5 * tau ** 2 * s, 0.5 * tau ** 2 * c]).T
    dchi_acc, Qacc = dchi_obs(acc_cols)
    periods = np.exp(np.linspace(math.log(1.0), math.log(1000 * 365.25), 64))
    masses = np.exp(np.linspace(math.log(0.05), math.log(1.4), 28))
    NOR = 300
    cosi = rng.uniform(0, 1, NOR); Om = rng.uniform(0, 2 * math.pi, NOR); ph0 = rng.uniform(0, 2 * math.pi, NOR)
    sini = np.sqrt(1 - cosi ** 2)
    lam_a = np.zeros((len(periods), NOR)); lam_b = np.zeros((len(periods), NOR)); dchi_per = np.full(len(periods), np.nan)
    # RV epochs: draw N_rv of the transit times (all transits incl. those without astrometry are not on disk; use astrometric ones)
    rvinfo = RV[name]; Nrv = int(rvinfo["n"]); s_obs = float(rvinfo["std"])
    tsel = np.sort(rng.choice(tday, size=min(Nrv, n), replace=Nrv > n))
    rv_unit = np.zeros((len(periods), NOR))   # sum of squared deviations from mean for K=1
    sec = rvinfo.get("second_epochs", [])     # list of {t_days (same origin as tday), dv_obs, sigma}
    sec_unit = np.zeros((len(periods), NOR, len(sec)))
    tg = np.linspace(tday.min(), tday.max(), 400)  # Gaia RV window for the mean (uniform sampling of the window)
    for ip, P in enumerate(periods):
        if P <= 4000:
            ph = 2 * math.pi * tday / P
            ex = np.vstack([np.cos(ph) * s, np.sin(ph) * s, np.cos(ph) * c, np.sin(ph) * c]).T
            dchi_per[ip], Qp = dchi_obs(ex)
        else:
            Qp = None
        u = 2 * math.pi * tday[:, None] / P + ph0[None, :]
        # photocentre displacement for unit semi-major axis (circular orbit), Thiele-Innes form
        ddec = np.cos(Om)[None, :] * np.cos(u) - np.sin(Om)[None, :] * np.sin(u) * cosi[None, :]
        dra = np.sin(Om)[None, :] * np.cos(u) + np.cos(Om)[None, :] * np.sin(u) * cosi[None, :]
        sal = (dra * s[:, None] + ddec * c[:, None]) / sig[:, None]
        base = np.sum((Q0.T @ sal) ** 2, axis=0)
        lam_b[ip] = np.sum((Qacc.T @ sal) ** 2, axis=0) - base
        if Qp is not None: lam_a[ip] = np.sum((Qp.T @ sal) ** 2, axis=0) - base
        # RV for K = 1 km/s (sin i applied later through sini)
        v = np.cos(2 * math.pi * tsel[:, None] / P + ph0[None, :]) * sini[None, :]
        rv_unit[ip] = np.sum((v - v.mean(axis=0)) ** 2, axis=0)
        if sec:
            vg = np.cos(2 * math.pi * tg[:, None] / P + ph0[None, :]).mean(axis=0) * sini
            for j, se in enumerate(sec):
                sec_unit[ip, :, j] = np.cos(2 * math.pi * se["t_days"] / P + ph0) * sini - vg
    # scale with mass: photocentre semi-major axis (mas) and K (km/s)
    frac = {k: np.zeros((len(masses), len(periods))) for k in ("astro", "rv", "rv2", "all")}
    for im, M2 in enumerate(masses):
        Mt = M1 + M2
        a_au = (Mt * (periods / 365.25) ** 2) ** (1 / 3); alpha = plx * a_au * M2 / Mt          # mas
        K = 212.9 * M2 / Mt ** (2 / 3) / periods ** (1 / 3)                                          # km/s for sin i = 1
        la = lam_a * alpha[:, None] ** 2; lb = lam_b * alpha[:, None] ** 2
        rej_a = np.zeros_like(la, bool); okP = periods <= 4000
        rej_a[okP] = ncx2.cdf(np.maximum(dchi_per[okP], 1e-9)[:, None], 4, np.maximum(la[okP], 1e-12)) < 0.025
        rej_b = ncx2.cdf(max(dchi_acc, 1e-9), 2, np.maximum(lb, 1e-12)) < 0.025
        lrv = rv_unit * K[:, None] ** 2 / s_obs ** 2
        rej_rv = ncx2.cdf(len(tsel), len(tsel) - 1, np.maximum(lrv, 1e-12)) < 0.025
        rej_2 = np.zeros_like(rej_rv)
        for j, se in enumerate(sec):
            pred = sec_unit[:, :, j] * K[:, None]
            rej_2 |= np.abs(pred - se["dv_obs"]) > 2.24 * se["sigma"] * (1 if len(sec) == 1 else 1.12)  # 2.5 sigma if 2 epochs
        frac["astro"][im] = (rej_a | rej_b).mean(axis=1); frac["rv"][im] = rej_rv.mean(axis=1)
        frac["rv2"][im] = rej_2.mean(axis=1); frac["all"][im] = (rej_a | rej_b | rej_rv | rej_2).mean(axis=1)
    # injection check of the noncentral-chi2 shortcut: inject one orbit into the real residuals and refit
    res[name] = dict(source_id=sid, n_transits=n, eps_mas=eps, plx=float(plx), dchi_acc=dchi_acc, M1=M1,
                     dchi_per_max=float(np.nanmax(dchi_per)), P_at_max=float(periods[int(np.nanargmax(dchi_per))]),
                     periods_d=periods.tolist(), masses=masses.tolist(), dchi_per=dchi_per.tolist(), rv_n=len(tsel), rv_std=s_obs,
                     frac={k: v.tolist() for k, v in frac.items()}, n_second_epochs=len(sec))
    print(f"{name}: {n} transits, eps {eps:.3f} mas, plx {plx:.3f}, obs dchi2 acc {dchi_acc:.2f} (2 dof), max periodic dchi2 {np.nanmax(dchi_per):.1f} at {periods[int(np.nanargmax(dchi_per))]:.1f} d; RV N {len(tsel)} std {s_obs}; 2nd epochs {len(sec)}")
json.dump(res, open(f"{OUT}/companion_M1_{M1:g}.json", "w"))
