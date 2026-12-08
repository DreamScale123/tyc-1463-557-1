"""Brute-force check of the quadratic-coefficient injection: add an orbit to the CCD-level data, refit."""
import sys, json, numpy as np
sys.path.insert(0, "recheck/companions/scripts")
from inject import *
from astro import load, design, wls, transit_level, design_t
nm = sys.argv[1]; e = float(sys.argv[2])
pr = prep(nm)
c, meta = load(NM[nm])
tl = transit_level(c); tids = tl.index.values; idx = {t: i for i, t in enumerate(tids)}
ti = np.array([idx[t] for t in c.tid.values])
A = design(c.tau.values, c.theta.values, c.fw.values); wt = 1 / c.err.values ** 2
real = json.load(open("out/real_fit.json"))[nm]; sx = real["s_extra_mas"]
for P in [3 / 365.25, 0.7, 4.0, 60.0]:
    cosi, Om, om, M0 = orient(123, 3)
    dra, ddec = orbit(pr["tau_t"], P, e, cosi, Om, om, M0)
    for j in range(3):
        alpha = 0.3
        sig = alpha * (dra[j][ti] * np.sin(c.theta.values) + ddec[j][ti] * np.cos(c.theta.values))
        _, _, _, chi2b = wls(A, c.w.values + sig, wt)
        c1 = dra[j] @ pr["Rs"] + ddec[j] @ pr["Rc"]
        sWs = (dra[j] ** 2) @ pr["Sss"] + 2 * (dra[j] * ddec[j]) @ pr["Ssc"] + (ddec[j] ** 2) @ pr["Scc"]
        b = dra[j] @ pr["Ms"] + ddec[j] @ pr["Mc"]
        c2 = sWs - b @ pr["C"] @ b
        chi2q = pr["chi2_0"] + 2 * alpha * c1 + alpha ** 2 * c2
        # transit level brute force
        c2df = c.copy(); c2df["w"] = c.w.values + sig
        tl2 = transit_level(c2df)
        wtt = 1 / (tl2.err.values ** 2 + sx ** 2)
        out = []
        for k in (5, 7, 9):
            _, _, _, rss = wls(design_t(tl2, k), tl2.w.values, wtt)
            st = dra[j] * pr["sin_t"] + ddec[j] * pr["cos_t"]
            Qk = pr["Q"][k]
            rssq = pr["rss0"][k] + 2 * alpha * st @ Qk @ pr["y"] + alpha ** 2 * st @ Qk @ st
            out.append((round(rss, 3), round(rssq, 3)))
        print(f"P={P:.4f} yr j={j}: chi2 brute {chi2b:.3f} quad {chi2q:.3f} | RSS (brute,quad) {out}")
