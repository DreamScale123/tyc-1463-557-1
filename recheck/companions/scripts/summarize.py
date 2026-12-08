"""Summaries of the detected-fraction maps (RV mode given on command line; default epoch).
(1) 0.6 Msun excluded ranges (90/50%) per star, e, M1;  (2) minimum grid mass excluded at >=90% over every grid
period in [1 d, 100 yr];  (3) minimum detected fraction of 0.6 Msun over [1 d, 100 yr] (worst orientation-averaged cell);
(4) which test carries each part of the range.  Output: out/summary_<mode>.json
"""
import sys, json, numpy as np
D = "recheck/companions/"
mode = sys.argv[1] if len(sys.argv) > 1 else "epoch"
fr = json.load(open(D + f"out/fractions_{mode}.json"))
out = {}
for M1 in (0.9, 0.5):
    print(f"=== M1={M1}  mode={mode}")
    for nm in ["T", "S1", "S2", "S3", "S4"]:
        for e in [0.0, 0.3, 0.6, 0.9]:
            r = fr[f"{nm}|e{e}|M1{M1}"]
            P = np.array(r["P_days"]); M2 = np.array(r["M2"]); A = np.array(r["any"])
            win = (P >= P[P <= 1.0].max()) & (P <= P[P >= 36525.0].min())   # bracketing grid points (conservative)
            minfrac = A[:, win].min(1)
            okm = [float(m) for m, f in zip(M2, minfrac) if f >= 0.9]
            # smallest mass such that it AND all heavier grid masses pass
            mmin = None
            for m, f in zip(M2[::-1], minfrac[::-1]):
                if f >= 0.9: mmin = float(m)
                else: break
            i6 = list(M2).index(0.6)
            worst6 = float(minfrac[i6]); Pw = float(P[win][np.argmin(A[i6, win])])
            # 1-day..1000-yr: first grid period where 0.6 Msun drops below 90% beyond 1 d
            d = dict(range90_06=r["range90_any_0.6"], range50_06=r["range50_any_0.6"],
                     min_mass_all_heavier_excluded_1d_100yr=mmin, worst_frac_06_1d_100yr=worst6, worst_P_days=Pw,
                     astro90_06=r["range90_astro_0.6"], rv90_06=r["range90_rv_0.6"], rv2_90_06=r["range90_rv2_0.6"])
            out[f"{nm}|e{e}|M1{M1}"] = d
            f_ = lambda x: "none" if x is None else f"{x[0]:.3g}-{x[1]:.4g} d ({x[1] / 365.25:.0f} yr)"
            print(f"{nm:3s} e={e}: 0.6Msun 90% {f_(d['range90_06'])}; 50% {f_(d['range50_06'])}; "
                  f"min M2 excl. 1d-100yr: {mmin}; worst f(0.6) in 1d-100yr = {worst6:.3f} at {Pw:.3g} d")
json.dump(out, open(D + f"out/summary_{mode}.json", "w"), indent=1)
