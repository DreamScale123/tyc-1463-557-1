"""Nominal L_X/L_bol upper limits (Part B check of C9). ASSUMED nominal survey limits (not position-specific):
RASS/2RXS 2e-13 erg/s/cm2 (0.1-2.4 keV), eRASS1 5e-14 erg/s/cm2 (0.2-2.3 keV; S3, S4 only). L_bol from DR3 M_G with
BC_G = +0.07 (assumed, solar-type). Distances 1000/plx(DR4)."""
import json, numpy as np, pandas as pd
D = "recheck/companions/"
ms = json.load(open(D + "out/ms_companion.json")); g = pd.read_csv(D + "dl/gaia/dr4_gaia_source.csv").set_index("source_id")
NM = {'T': 1247688175582546688, 'S1': 817780125554614912, 'S2': 369906845803082880, 'S3': 4991372058087030144, 'S4': 5040370900425205760}
out = {}
for nm, sid in NM.items():
    d = 1000 / g.loc[sid].parallax * 3.0857e18; A = 4 * np.pi * d ** 2
    Lbol = 3.828e33 * 10 ** (-0.4 * (ms[nm]["M_G_obs"] + 0.07 - 4.74))
    r = dict(Lbol=Lbol, LX_RASS=2e-13 * A, ratio_RASS=2e-13 * A / Lbol)
    if nm in ("S3", "S4"): r.update(LX_eRASS1=5e-14 * A, ratio_eRASS1=5e-14 * A / Lbol)
    out[nm] = r; print(nm, {k: f"{v:.2g}" for k, v in r.items()})
json.dump(out, open(D + "out/xray_ratio.json", "w"), indent=1)
