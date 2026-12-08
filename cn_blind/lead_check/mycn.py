#!/usr/bin/env python3
"""Lead's own re-measurement of the CN 3883 band on the blind agent's downloaded LAMOST spectra.
Independent of its code: medians not means, a continuum on BOTH sides of the band (3894-3912 red side and the
3840-3848 point is avoided; blue side 3785-3795 is too noisy, so red side + a slope from 3894-3912 to 4000-4020 is
NOT fitted): index = -2.5 log10( median F[3862-3884] / median F[3895-3912] ), air wavelengths, rest frame from the
catalogue velocity. Then, with no model at all: each too-faint star against its own matched normal stars
(the agent's Teff matching), z = (index - median of matches) / (1.4826 MAD of ALL normals' offsets from their own
group median). Usage: mycn.py"""
import os, numpy as np, pandas as pd
from astropy.io import fits
D = "."; C = 299792.458
def a2v(l):
    s2 = (1e4 / l) ** 2
    return l * (1 + 8.34254e-5 + 2.406147e-2 / (130 - s2) + 1.5998e-4 / (38.9 - s2))
def idx(obsid, rv):
    p = f"{D}/raw/spec/{int(obsid)}.fits"
    if not os.path.exists(p): return np.nan, np.nan
    with fits.open(p, memmap=False) as h:
        d = h[1].data; w = d["WAVELENGTH"][0].astype(float); f = d["FLUX"][0].astype(float); iv = d["IVAR"][0].astype(float)
    w = w / (1 + (rv if np.isfinite(rv) and rv > -9000 else 0.0) / C)
    g = (iv > 0) & np.isfinite(f)
    b = g & (w >= a2v(3862.0)) & (w < a2v(3884.0)); c = g & (w >= a2v(3895.0)) & (w < a2v(3912.0))
    k = g & (w >= a2v(3926.0)) & (w < a2v(3941.0))
    if b.sum() < 8 or c.sum() < 6: return np.nan, np.nan
    Fb, Fc = np.median(f[b]), np.median(f[c])
    if Fb <= 0 or Fc <= 0: return np.nan, np.nan
    cak = -2.5 * np.log10(np.median(f[k]) / Fc) if k.sum() > 5 and np.median(f[k]) > 0 else np.nan
    return -2.5 * np.log10(Fb / Fc), cak
m = pd.read_csv(f"{D}/members.csv", dtype={"sid": str}); m = m[m.usable]
n = pd.read_csv(f"{D}/normals.csv", dtype={"sid": str, "tf_sid": str}, low_memory=False)
n = n[n.matching == "teff"] if "teff" in set(n.matching) else n
print("too-faint", len(m), "normal rows (teff matching)", len(n), "unique normals", n.sid.nunique(), "matching values", pd.read_csv(f"{D}/normals.csv", usecols=["matching"]).matching.value_counts().to_dict())
m[["my", "mycak"]] = [idx(o, r) for o, r in zip(m.obsid, m.rv_L)]
lam = pd.read_pickle(f"{D}/work/lam_all.pkl")[["obsid", "rv"]].drop_duplicates("obsid")
n = n.merge(lam, on="obsid", how="left")
u = n.drop_duplicates("obsid").copy(); u[["my", "mycak"]] = [idx(o, r) for o, r in zip(u.obsid, u.rv)]
n = n.merge(u[["obsid", "my", "mycak"]], on="obsid", how="left")
print("measured: too-faint", m.my.notna().sum(), "normals", u.my.notna().sum())
grp = n.groupby("tf_sid").my.median().rename("gmed"); n = n.merge(grp, left_on="tf_sid", right_index=True)
off = (n.my - n.gmed).dropna(); sig = 1.4826 * np.median(np.abs(off - np.median(off)))
print(f"normals' offsets from their own group median: robust sigma {sig:.4f} mag, n {len(off)}")
m = m.merge(grp, left_on="sid", right_index=True, how="left"); m["myz"] = (m.my - m.gmed) / sig
nz = (n.my - n.gmed) / sig; nu = n.assign(z=nz).drop_duplicates("obsid")
for thr in (4, 5):
    print(f"z > {thr}: too-faint {(m.myz > thr).sum()} of {m.myz.notna().sum()} ; normals {(nu.z > thr).sum()} of {nu.z.notna().sum()}")
from scipy.stats import fisher_exact
k, N = int((m.myz > 4).sum()), int(m.myz.notna().sum()); K, NN = int((nu.z > 4).sum()), int(nu.z.notna().sum())
print("Fisher one-sided p", fisher_exact([[k, N - k], [K, NN - K]], alternative="greater")[1])
m["agent"] = m.z_CN3883 > 4; m["mine"] = m.myz > 4
print("agent CN-strong and mine:", (m.agent & m.mine).sum(), "| agent only:", (m.agent & ~m.mine).sum(), "| mine only:", (~m.agent & m.mine).sum())
print("rank correlation my z vs agent z (too-faint):", m[["myz", "z_CN3883"]].corr(method="spearman").iloc[0, 1].round(3))
print(m[m.agent | m.mine][["sid", "feh_L", "teff_L", "snru", "z_CN3883", "myz", "my", "gmed"]].sort_values("myz", ascending=False).to_string())
ns = m.feh_L > -0.2
print("near-solar (> -0.2): mine", (m.mine & ns).sum(), "of", ns.sum(), "| -0.4..-0.2:", (m.mine & ~ns).sum(), "of", (~ns).sum())
# Ca K control with the same recipe
gk = n.groupby("tf_sid").mycak.median().rename("kmed"); n2 = n.merge(gk, left_on="tf_sid", right_index=True)
offk = (n2.mycak - n2.kmed).dropna(); sk = 1.4826 * np.median(np.abs(offk - np.median(offk)))
mk = m.merge(gk, left_on="sid", right_index=True, how="left"); zk = (mk.mycak - mk.kmed) / sk
print("Ca K control, z > 4: too-faint", (zk > 4).sum(), "of", zk.notna().sum(), "; median z of my CN-strong stars", np.nanmedian(zk[m.mine.values]).round(2))
m[["sid", "obsid", "feh_L", "teff_L", "snru", "depth3", "depth4c", "z_CN3883", "my", "gmed", "myz"]].to_csv("my_cn_check.csv", index=False)
