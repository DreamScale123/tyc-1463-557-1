"""Fit smooth BC_Ks(Teff,[Fe/H],logg), log M(Teff,[Fe/H],logL) and the dwarf ridge logL_ridge(Teff,[Fe/H]) to GALAH DR4 (isochrone masses, CV18 BCs);
verify logg_L formula against GALAH logg. Writes out/calib.json and prints a report."""
import json, numpy as np, pandas as pd
W = "gravity_census"
d = pd.read_csv(f"{W}/data/galah/galah_cal.csv")
d = d[d.fe_h.between(-1.5, 0.6) & d.mass.notna() & d.lbol.notna() & d.bc_ks.notna() & d.ks_m.notna()].copy()
x = (d.teff - 5772) / 1000; f = d.fe_h; g = d.logg - 4.4; l = np.log10(d.lbol)
def robfit(X, y, k=3.0, it=8):
    m = np.ones(len(y), bool)
    for _ in range(it):
        co, *_ = np.linalg.lstsq(X[m], y[m], rcond=None); r = y - X @ co
        s = 1.4826 * np.median(np.abs(r[m] - np.median(r[m]))); m = np.abs(r) < k * s
    return co, s, r
def Xbc(x, f, g): return np.vstack([np.ones_like(x), x, x**2, x**3, x**4, f, f*x, f**2, g, g*x]).T
cbc, sbc, _ = robfit(Xbc(x.values, f.values, g.values), d.bc_ks.values)
def Xm(x, f, l): return np.vstack([np.ones_like(x), x, x**2, x**3, f, f**2, f*x, l, l**2, l*x, l*f, l**3]).T
cm, sm, _ = robfit(Xm(x.values, f.values, l.values), np.log10(d.mass.values))
dw = d[d.logg >= 4.2]; xd = (dw.teff - 5772) / 1000
def Xr(x, f): return np.vstack([np.ones_like(x), x, x**2, x**3, f, f**2, f*x]).T
cr, sr, _ = robfit(Xr(xd.values, dw.fe_h.values), np.log10(dw.lbol.values))
out = dict(bc_ks=list(cbc), bc_ks_rms=sbc, logm=list(cm), logm_rms=sm, ridge=list(cr), ridge_rms=sr)
json.dump(out, open(f"{W}/out/calib.json", "w"), indent=1)
print("BC_Ks fit robust rms %.4f mag | logM fit rms %.4f dex | ridge logL rms %.4f dex (n dwarfs %d)" % (sbc, sm, sr, len(dw)))
import sys; sys.path.insert(0, f"{W}/scripts"); import phys
# verification: my logg_L from GALAH parallax, Ks, Teff, [Fe/H] (no extinction) vs GALAH logg (which uses A_Ks)
lg = phys.loggL_ks(d.ks_m.values, d.parallax.values, d.teff.values, d.fe_h.values)
lg2 = phys.loggL_ks(d.ks_m.values - d.a_ks.values, d.parallax.values, d.teff.values, d.fe_h.values)
for nm, v in (("no A_Ks", lg), ("with GALAH A_Ks", lg2)):
    dd = v - d.logg.values
    print(f"{nm}: my logg_L - GALAH logg: median {np.median(dd):+.4f}, robust sd {1.4826*np.median(np.abs(dd-np.median(dd))):.4f}, 1/99 pct {np.percentile(dd,1):+.3f}/{np.percentile(dd,99):+.3f}")
    for a, b in ((3800, 4600), (4600, 5200), (5200, 5800), (5800, 6400), (6400, 6800)):
        m = (d.teff >= a) & (d.teff < b) & (d.logg >= 4.1)
        if m.sum() > 20: print(f"   dwarfs {a}-{b}: n {m.sum()}, median {np.median(dd[m]):+.4f}, sd {1.4826*np.median(np.abs(dd[m]-np.median(dd[m]))):.4f}")
    m = d.logg.between(3.5, 3.95); print(f"   subgiants 3.5-3.95: n {m.sum()}, median {np.median(dd[m]):+.4f}, sd {1.4826*np.median(np.abs(dd[m]-np.median(dd[m]))):.4f}")
