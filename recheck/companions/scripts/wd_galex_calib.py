"""Empirical calibration: GALEX NUV/FUV of nearby 0.55-0.65 Msun DA-like WDs (Gentile Fusillo+2021 TeffH)."""
import sys, time, json, numpy as np, pandas as pd, io
sys.path.insert(0, "recheck/companions/scripts")
from viz import viz
D = "recheck/companions/"
L = [l for l in open(D + "dl/wd/gf21.tsv").read().splitlines() if l and not l.startswith("#")]
hdr = L[0].split("\t"); rows = [x.split("\t") for x in L[3:]]
d = pd.DataFrame(rows, columns=hdr)
for col in ["RA_ICRS", "DE_ICRS", "Plx", "pmRA", "pmDE", "TeffH", "MassH", "GmagCorr", "Gmag"]:
    d[col] = pd.to_numeric(d[col], errors="coerce")
out = []
for _, r in d.iterrows():
    dt = 2007.5 - 2016.0
    ra = r.RA_ICRS + r.pmRA * dt / 3.6e6 / np.cos(np.radians(r.DE_ICRS)); de = r.DE_ICRS + r.pmDE * dt / 3.6e6
    t = viz("II/335/galex_ais", ra, de, 5, D + "dl/wd/galex_tmp.tsv", cols="_r,NUVmag,e_NUVmag,FUVmag,e_FUVmag,Fafl,Nafl")
    LL = [l for l in t.splitlines() if l and not l.startswith("#")]
    best = None
    for l in LL[3:]:
        p = l.split("\t")
        try:
            rr = float(p[0]); nuv = float(p[1]) if p[1].strip() else np.nan; fuv = float(p[3]) if p[3].strip() else np.nan
            enuv = float(p[2]) if p[2].strip() else np.nan; efuv = float(p[4]) if p[4].strip() else np.nan
        except Exception:
            continue
        if best is None or rr < best[0]:
            best = (rr, nuv, enuv, fuv, efuv)
    rec = dict(name=r.WDJname, Plx=r.Plx, TeffH=r.TeffH, MassH=r.MassH, G=r.Gmag)
    if best: rec.update(sep=best[0], NUV=best[1], eNUV=best[2], FUV=best[3], eFUV=best[4])
    out.append(rec)
    time.sleep(0.4)
json.dump(out, open(D + "out/wd_galex_calib.json", "w"), indent=1, default=float)
print(len(out), sum(1 for o in out if "NUV" in o and np.isfinite(o["NUV"])))
