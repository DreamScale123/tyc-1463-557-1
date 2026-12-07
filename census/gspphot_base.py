# Base rate: how often does Gaia DR3's photometric star-fitting (GSP-Phot) return no answer, as a function of how far below the main sequence a star sits?
import numpy as np, pandas as pd, sys
D = "./census"
exec(open(f"{D}/analyse.py").read().split("# ---- ecliptic test")[0].replace('print(', '(lambda *a, **k: None)('))
c = d[d.clean].copy()
c["nophot"] = c.teff_gspphot.isna()
w = sys.stdout.write
w(f"clean stars {len(c)}; no GSP-Phot {c.nophot.sum()} ({100*c.nophot.mean():.2f}%)\n")
bins = [-9, -0.5, -0.2, 0.2, 0.4, 0.6, 0.8, 9]
for lo, hi in zip(bins[:-1], bins[1:]):
    s = c[(c.D_solar >= lo) & (c.D_solar < hi)]
    w(f"D_solar [{lo:5.1f},{hi:4.1f}): n={len(s):6d}  no GSP-Phot {s.nophot.sum():5d}  ({100*s.nophot.mean():5.1f}%)\n")
five = ["1247688175582546688","817780125554614912","369906845803082880","4991372058087030144","5040370900425205760"]
f = c[c.source_id.isin(five)]
w(f"five in clean sample: {len(f)}; no GSP-Phot: {int(f.nophot.sum())}\n")
k = c[(c.D_solar >= 0.8) & (c.vtan < 60)]
w(f"low-speed faint 38: {len(k)}; no GSP-Phot {int(k.nophot.sum())}\n")
k2 = c[(c.D_solar >= 0.8)]
w(f"all >=0.8 faint: {len(k2)}; no GSP-Phot {int(k2.nophot.sum())} ({100*k2.nophot.mean():.1f}%)\n")
# among stars with GSP-Phot and D>=0.8: what does it say? median mh_gspphot
g = k2[~k2.nophot]
w(f"with GSP-Phot, D>=0.8: median [M/H]_gspphot {g.mh_gspphot.astype(float).median():.2f}, n={len(g)}\n")
nine = pd.read_csv(f"{D}/candidates9.csv", dtype=str)
w("nine: " + ", ".join(f"{sid[-6:]}:{'none' if c[c.source_id==sid].nophot.any() else 'has'}" for sid in nine.source_id) + "\n")
