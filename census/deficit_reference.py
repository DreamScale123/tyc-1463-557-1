import numpy as np, pandas as pd, sys
D = "census"
exec(open(f"{D}/analyse.py").read().split("# ---- ecliptic test")[0].replace('print(', '(lambda *a, **k: None)('))
w = sys.stdout.write
c = d[d.clean]
five = {"T":"1247688175582546688","S1":"817780125554614912","S2":"369906845803082880","S3":"4991372058087030144","S4":"5040370900425205760","X":"1150102120571406208"}
for nm, sid in five.items():
    s = d[d.source_id == sid].iloc[0]
    sl = c[(c.bp_rp - s.bp_rp).abs() < 0.012]
    med = sl.MG.median()
    h, e = np.histogram(sl.MG, bins=np.arange(2.5, 6.6, 0.05)); k = np.convolve(h, np.ones(3)/3, "same"); mode = e[k.argmax()] + 0.025
    # near-solar single-star sequence: mode among stars with good near-solar metal content
    ns = sl[sl.mh_ok & sl.mh_gspspec.between(-0.15, 0.15)]
    h2, _ = np.histogram(ns.MG, bins=np.arange(2.5, 6.6, 0.05)); k2 = np.convolve(h2, np.ones(3)/3, "same"); mode2 = e[k2.argmax()] + 0.025
    w(f"{nm}: colour {s.bp_rp:.3f} MG {s.MG:.2f} | slice n={len(sl)} median {med:.2f} mode {mode:.2f} | near-solar n={len(ns)} median {ns.MG.median():.2f} mode {mode2:.2f} | ridge(solar) {s.MG - s.D_solar:.2f} | below median {s.MG-med:.2f}, below mode {s.MG-mode:.2f}, D_solar {s.D_solar:.2f}\n")
