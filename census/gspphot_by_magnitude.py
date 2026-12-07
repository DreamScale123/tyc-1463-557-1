# No-GSP-Phot base rate as a function of G magnitude and parallax precision (check of the "1.5%" statement)
import numpy as np, pandas as pd, sys
D = "census"  # run from the repository root; needs the bulk query result that census/fetch.py downloads
exec(open(f"{D}/analyse.py").read().split("# ---- ecliptic test")[0].replace('print(', '(lambda *a, **k: None)('))
c = d[d.clean].copy()
c["nophot"] = c.teff_gspphot.isna()
c["poe"] = c.parallax / c.parallax_error
w = sys.stdout.write
w(f"clean {len(c)}  nophot {c.nophot.mean()*100:.2f}%\n")
o = c[c.D_solar.abs() < 0.2]
w(f"ordinary |D|<0.2: {len(o)} nophot {o.nophot.mean()*100:.2f}%\n")
w("by G (ordinary stars only):\n")
for lo, hi in [(5,8),(8,9),(9,9.5),(9.5,10),(10,10.5),(10.5,11),(11,11.5),(11.5,12),(12,12.5),(12.5,13),(13,14),(14,16)]:
    s = o[(o.phot_g_mean_mag >= lo) & (o.phot_g_mean_mag < hi)]
    if len(s): w(f"  G [{lo:4.1f},{hi:4.1f}): n={len(s):6d} nophot {int(s.nophot.sum()):5d} ({100*s.nophot.mean():5.2f}%)  median plx/err {s.poe.median():6.0f}\n")
w("by parallax/error (ordinary stars, G 10.5-13):\n")
s0 = o[(o.phot_g_mean_mag >= 10.5) & (o.phot_g_mean_mag < 13)]
for lo, hi in [(0,200),(200,400),(400,600),(600,900),(900,1500),(1500,1e9)]:
    s = s0[(s0.poe >= lo) & (s0.poe < hi)]
    if len(s): w(f"  poe [{lo:6.0f},{hi:8.0f}): n={len(s):6d} nophot {int(s.nophot.sum()):5d} ({100*s.nophot.mean():5.2f}%)\n")
five = [1247688175582546688, 817780125554614912, 369906845803082880, 4991372058087030144, 5040370900425205760]
f = c[c.source_id.astype(str).isin([str(x) for x in five])]
w(f"\nfive: \n{f[['source_id','phot_g_mean_mag','poe','D_solar','nophot']].round(2).to_string(index=False)}\n")
# matched comparison: for each of the five, ordinary stars within 0.25 mag in G and within 25% in plx/err
for _, r in f.iterrows():
    m = o[(abs(o.phot_g_mean_mag - r.phot_g_mean_mag) < 0.25) & (abs(o.poe / r.poe - 1) < 0.25)]
    w(f"  matched to {int(r.source_id)} (G {r.phot_g_mean_mag:.2f}, poe {r.poe:.0f}): n={len(m)} nophot {int(m.nophot.sum())} ({100*m.nophot.mean():.2f}%)\n")
# and by offset from the sequence at the five's magnitudes
s1 = c[(c.phot_g_mean_mag >= 10.5) & (c.phot_g_mean_mag < 13)]
w("G 10.5-13, by D_solar:\n")
for lo, hi in [(-9,-0.5),(-0.5,-0.2),(-0.2,0.2),(0.2,0.4),(0.4,0.6),(0.6,0.8),(0.8,9)]:
    s = s1[(s1.D_solar >= lo) & (s1.D_solar < hi)]
    if len(s): w(f"  D [{lo:5.1f},{hi:4.1f}): n={len(s):6d} nophot {int(s.nophot.sum()):5d} ({100*s.nophot.mean():5.1f}%)\n")
