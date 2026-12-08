#!/usr/bin/env python3
"""Residuals of each index about a fit in (Teff, [Fe/H]) on the other-plate comparison dwarfs; z of the member; same-plate check."""
import pandas as pd, numpy as np
m = pd.read_csv("meas.csv")
MEM = 2684259515376887808
m["same"] = (m.plate == 2384) & (m.mjd == 53763)
mem = m[m.specObjID == MEM].iloc[0]
print("member: SSPP Teff %.0f logg %.2f [Fe/H] %.2f S/N %.0f, S/N per pixel at 3900 A %.1f, wmin %.0f, rv %.1f (pipeline z %.1f)" % (mem.teff, mem.logg, mem.feh, mem.snr, mem.snr_3900, mem.wmin, mem.rv, mem.zpipe))
ctl = m[~m.same & m.teff.between(5280, 5680) & m.feh.between(-0.6, 0.05) & (m.logg > 4.0)]
sp = m[m.same & (m.specObjID != MEM) & m.teff.between(5280, 5880)]
print("comparison stars: other plates %d, same plate %d; median S/N at 3900 A: other %.1f, same plate %.1f" % (len(ctl), len(sp), ctl.snr_3900.median(), sp.snr_3900.median()))
def rs(x): x = np.asarray(x); x = x[np.isfinite(x)]; return 1.4826 * np.median(np.abs(x - np.median(x)))
def design(d): t = (d.teff - 5500) / 200.0; return np.c_[np.ones(len(d)), t, t * t, d.feh, d.feh * t]
print("%-11s %8s %8s %8s %7s %7s | %s" % ("index", "member", "expected", "excess", "scatter", "z", "rank among other-plate / same-plate comparison stars"))
for k in ("CN3883", "CN3883head", "CN4216", "CH4300", "CaK", "NaD", "Mgb", "Fe5270", "Fe5335", "Hbeta"):
    g = ctl[np.isfinite(ctl[k])]
    A = design(g); y = g[k].values; keep = np.ones(len(g), bool)
    for _ in range(4):
        co = np.linalg.lstsq(A[keep], y[keep], rcond=None)[0]; r = y - A @ co; s = rs(r[keep]); keep = np.abs(r) < 4 * s
    # scatter among comparison stars with blue S/N like the member's (within a factor 1.5)
    like = g.snr_3900.between(mem.snr_3900 / 1.5, mem.snr_3900 * 1.5).values
    s_like = rs(r[like]) if like.sum() >= 30 else s
    pm = (design(pd.DataFrame([mem])) @ co).item(); ex = mem[k] - pm
    rsp = sp[k].values - design(sp) @ co; rsp = rsp[np.isfinite(rsp)]
    print("%-11s %8.3f %8.3f %+8.3f %7.3f %+7.1f | above %d of %d (max other %.3f, p99 %.3f) ; above %d of %d same-plate (max %.3f, median %+.3f)" % (
        k, mem[k], pm, ex, s_like, ex / s_like, (r < ex).sum(), len(r), np.nanmax(r), np.nanpercentile(r, 99), (rsp < ex).sum(), len(rsp), rsp.max() if len(rsp) else np.nan, np.median(rsp) if len(rsp) else np.nan))
