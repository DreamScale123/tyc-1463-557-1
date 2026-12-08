"""Turn injection coefficients into detected fractions on the (M2, P) grid, per star and eccentricity.
Tests exactly as in CRITERIA.md: A1 RUWE-emulation >= 1.4; A2 F-test p < 1e-4 (7 or 9 par);
RV: chi2 constancy p < 1e-4 (mode given on the command line: 'epoch' or 'summary').
Usage: python3 -I evaluate.py [rvmode]
"""
import sys, json, numpy as np, pandas as pd
from scipy import stats
D = "recheck/companions/"
NM = {'T': 1247688175582546688, 'S1': 817780125554614912, 'S2': 369906845803082880,
      'S3': 4991372058087030144, 'S4': 5040370900425205760}
M2GRID = np.array([0.05, 0.08, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.4])
ES = [0.0, 0.3, 0.6, 0.9]
cat = pd.read_csv(D + "dl/gaia/dr4_gaia_source.csv").set_index("source_id")
real = json.load(open(D + "out/real_fit.json"))
rvmode = sys.argv[1] if len(sys.argv) > 1 else "summary"
rvin = json.load(open(D + "out/rv_inputs.json"))   # per star: chi2_0, dof, sigma (from rv_prep.py)
rv2 = json.load(open(D + "out/rv_second_epoch.json"))
RV2 = {"S1": (rv2["S1_APOGEE"]["dv_corr"], rv2["S1_APOGEE"]["sigma"]),
       "S2": (rv2["S2_LAMOST"]["epochs"][0]["dv_corr"], rv2["S2_LAMOST"]["epochs"][0]["sigma"])}


def fractions(nm, e, M1):
    z = np.load(D + f"out/inj_{nm}_e{e:.1f}.npz")
    P = z["P"]; N = int(z["N"]); nt = int(z["nt"])
    plx = cat.loc[NM[nm]].parallax
    u0 = real[nm]["u0"]
    rss0 = z["rss0"]
    F7c = stats.f.isf(1e-4, 2, nt - 7); F9c = stats.f.isf(1e-4, 4, nt - 9)
    ri = rvin[nm]
    chi2c_rv = stats.chi2.isf(1e-4, ri["dof"])
    out = {k: np.zeros((len(M2GRID), len(P))) for k in ("A1", "A2", "astro", "rv", "rv2", "any")}
    use_rv = ri["pvalue"] >= 1e-3 or ri["mode"] == "epoch"     # LOG decision: summary-mode RV test off if real p < 1e-3
    if rvmode == "epoch":   # exact G1 on DR4 epoch RVs (rv_epoch.py); usable only if the real star is not detected
        rvdet = np.load(D + f"out/rvep_{nm}_e{e:.1f}.npz")["det"][(0.9, 0.5).index(M1)]
        use_rv = not json.load(open(D + f"out/rvep_real_{nm}.json"))["detected"]
    u2 = np.load(D + f"out/rv2_{nm}_e{e:.1f}.npy") if nm in RV2 else None
    for im, M2 in enumerate(M2GRID):
        q = M2 / (M1 + M2) ** (2 / 3)
        alpha = (q * P ** (2 / 3) * plx)[:, None]          # mas
        K = (29.78 * q * P ** (-1 / 3))[:, None]           # km/s
        chi2 = z["chi2_0"] + 2 * alpha * z["c1"] + alpha ** 2 * z["c2"]
        A1 = np.sqrt(chi2 / (N - 5)) / u0 >= 1.4
        r5 = rss0[0] + 2 * alpha * z["d1_5"] + alpha ** 2 * z["d2_5"]
        r7 = rss0[1] + 2 * alpha * z["d1_7"] + alpha ** 2 * z["d2_7"]
        r9 = rss0[2] + 2 * alpha * z["d1_9"] + alpha ** 2 * z["d2_9"]
        F7 = ((r5 - r7) / 2) / (r7 / (nt - 7)); F9 = ((r5 - r9) / 4) / (r9 / (nt - 9))
        A2 = (F7 >= F7c) | (F9 >= F9c)
        rvchi2 = ri["chi2_0"] + K ** 2 * z["rvS"] / ri["sigma"] ** 2
        if rvmode == "epoch":
            RV = rvdet[im] if use_rv else np.zeros_like(A1)
        else:
            RV = (rvchi2 >= chi2c_rv) if use_rv else np.zeros_like(A1)
        if u2 is not None:
            R2 = np.abs(RV2[nm][0] + K * u2) > 3 * RV2[nm][1]
        else:
            R2 = np.zeros_like(A1)
        ast = A1 | A2
        for k, v in (("A1", A1), ("A2", A2), ("astro", ast), ("rv", RV), ("rv2", R2), ("any", ast | RV | R2)):
            out[k][im] = v.mean(1)
    return P, out


def excluded_range(P, f, thr):
    """Longest contiguous run of grid periods with fraction >= thr; returns (Pmin, Pmax) in days or None."""
    ok = f >= thr
    best, cur, bs = None, 0, None
    for i, o in enumerate(ok):
        if o:
            if cur == 0: s = i
            cur += 1
            if best is None or cur > best[1] - best[0] + 1: best = (s, i)
        else:
            cur = 0
    if best is None: return None
    return (float(P[best[0]] * 365.25), float(P[best[1]] * 365.25))


if __name__ == "__main__":
    res = {}
    for M1 in (0.9, 0.5):
        for nm in NM:
            for e in ES:
                P, out = fractions(nm, e, M1)
                key = f"{nm}|e{e}|M1{M1}"
                res[key] = {"P_days": (P * 365.25).tolist(), "M2": M2GRID.tolist(),
                            **{k: v.tolist() for k, v in out.items()}}
                i6 = list(M2GRID).index(0.6)
                for k in ("A1", "A2", "astro", "rv", "rv2", "any"):
                    res[key][f"range90_{k}_0.6"] = excluded_range(P, out[k][i6], 0.9)
                    res[key][f"range50_{k}_0.6"] = excluded_range(P, out[k][i6], 0.5)
                # also for every mass, the 90% range of the combined test
                res[key]["range90_any_bymass"] = {str(m): excluded_range(P, out["any"][j], 0.9) for j, m in enumerate(M2GRID)}
                res[key]["range90_astro_bymass"] = {str(m): excluded_range(P, out["astro"][j], 0.9) for j, m in enumerate(M2GRID)}
    json.dump(res, open(D + f"out/fractions_{rvmode}.json", "w"))
    for M1 in (0.9, 0.5):
        print(f"=== M1 = {M1} Msun, M2 = 0.6 Msun: excluded period range [days] (90% / 50% of orientations) RV mode={rvmode}")
        for nm in NM:
            for e in ES:
                r = res[f"{nm}|e{e}|M1{M1}"]
                f = lambda x: "none" if x is None else f"{x[0]:.3g}-{x[1]:.4g}"
                print(f"{nm:3s} e={e}: astro90 {f(r['range90_astro_0.6'])} | rv90 {f(r['range90_rv_0.6'])} | ANY90 {f(r['range90_any_0.6'])} | ANY50 {f(r['range50_any_0.6'])} | astro50 {f(r['range50_astro_0.6'])}")
