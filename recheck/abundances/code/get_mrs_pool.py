"""LAMOST DR11 v1 MRS parameter catalogue (V/162/dr11sm) control pool via VizieR + Gaia DR3 astrometry."""
import sys, io, os
sys.path.insert(0, "recheck/abundances/code")
import net
from vz_parse import parse
import numpy as np, pandas as pd
from gaia_upload import fetch

B = "recheck/abundances"
cols = "GaiaDR3,Gmag,BPmag,RPmag,snr,Band,Obs.Date,Tefflasp,logglasp,[Fe/H]lasp,vsinilasp,Teffcnn,loggcnn,[Fe/H]cnn,alphacnn,[C/Fe],[N/Fe],[Mg/Fe],[Si/Fe],[Ca/Fe],[Ni/Fe],alphalasp"
frames = []
for tag, trng, frng in [("cool", "5530..5760", "-0.45..-0.12"), ("warm", "5700..6040", "-0.34..0.10")]:
    fn = f"{B}/q/mrs_pool_{tag}.csv"
    if os.path.exists(fn):
        frames.append(pd.read_csv(fn)); continue
    p = {"-source": "V/162/dr11sm", "-out": cols, "-out.max": "400000", "Teffcnn": trng, "[Fe/H]cnn": frng,
         "snr": "30..400", "Gmag": "9.5..13.5"}
    txt = net.get("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", params=p, timeout=900)
    t = parse(txt)
    rows = [r for tt in t for r in tt["rows"]]
    df = pd.DataFrame(rows)
    for c in df.columns:
        if c not in ("Band", "Obs.Date"):
            df[c] = pd.to_numeric(df[c], errors="coerce")
    df["pool"] = tag
    df.to_csv(fn, index=False)
    print(tag, len(df), flush=True)
    frames.append(df)
pool = pd.concat(frames, ignore_index=True)
ids = pool.GaiaDR3.dropna().astype(np.int64).unique()
print("unique gaia ids", len(ids), flush=True)
gfn = f"{B}/q/mrs_pool_gaia.csv"
if not os.path.exists(gfn):
    g = fetch(ids, chunk=25000)
    g.to_csv(gfn, index=False)
print("done")
