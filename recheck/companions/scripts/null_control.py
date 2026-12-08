"""Null control for test A2: random sign flips of the real 5-par transit-level residuals (2000 per star)."""
import sys, json, numpy as np
sys.path.insert(0, "recheck/companions/scripts")
from inject import prep, NM
from scipy import stats
rng = np.random.default_rng(7)
out = {}
for nm in NM:
    pr = prep(nm); y = pr["y"]; nt = pr["nt"]
    Q5 = pr["Q"][5]
    # 5-par fitted model part: y - r5 where r5 = W^-1 Q5 y ; recover with weights: Q5 = W P, residual r = P y
    W = np.diag(Q5).copy()  # not exactly W; rebuild W from prep's construction instead
    # simpler: refit using design + weights saved in prep via Q matrices: residual r5 = solve(W, Q5 y)
    import json as js
    real = js.load(open("recheck/companions/out/real_fit.json"))[nm]
    from astro import load, transit_level, design_t, wls
    c, _ = load(NM[nm]); tl = transit_level(c)
    wt = 1 / (tl.err.values ** 2 + real["s_extra_mas"] ** 2)
    A5 = design_t(tl, 5); x5, _, r5, _ = wls(A5, y, wt)
    model = A5 @ x5
    F7c = stats.f.isf(1e-4, 2, nt - 7); F9c = stats.f.isf(1e-4, 4, nt - 9)
    hits = 0; p7s = []
    N = 2000
    for k in range(N):
        yy = model + r5 * rng.choice([-1, 1], nt)
        rss = {kk: float(yy @ pr["Q"][kk] @ yy) for kk in (5, 7, 9)}
        F7 = ((rss[5] - rss[7]) / 2) / (rss[7] / (nt - 7)); F9 = ((rss[5] - rss[9]) / 4) / (rss[9] / (nt - 9))
        hits += (F7 >= F7c) or (F9 >= F9c); p7s.append(stats.f.sf(F7, 2, nt - 7))
    p7s = np.array(p7s)
    out[nm] = dict(n=N, false_alarms=int(hits), rate=hits / N, frac_p7_below_0p01=float(np.mean(p7s < 0.01)), frac_p7_below_0p05=float(np.mean(p7s < 0.05)))
    print(nm, out[nm])
json.dump(out, open("recheck/companions/out/null_control.json", "w"), indent=1)
