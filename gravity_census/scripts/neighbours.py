"""Gaia DR3 neighbours within 5" of each target via single VizieR cone searches (I/355/gaiadr3), one request at a time.
usage: python3 -I neighbours.py <ids file: sid ra dec> <out csv>
Resumable: progress is appended to <out csv>.progress after each target; targets already there are skipped. A target whose query fails
after the retries gets no self row (so stage 3 treats its neighbour check as missing)."""
import sys, os, time, csv, numpy as np, pandas as pd
sys.path.insert(0, "gravity_census/scripts")
from viz import viz_query, read_tsv
inp, outp = sys.argv[1], sys.argv[2]
t = pd.read_csv(inp, sep=" ", header=None, names=["sid", "ra", "dec"])
prog = outp + ".progress"; tmp = outp + ".tsv"
F = ["sid", "source_id", "phot_g_mean_mag", "sep", "self_found"]
done = set()
if os.path.exists(prog):
    p = pd.read_csv(prog)
    done = set(p[p.source_id == -1].sid.astype(np.int64))
new = not os.path.exists(prog)
fh = open(prog, "a", newline=""); w = csv.DictWriter(fh, fieldnames=F)
if new: w.writeheader()
nfail = 0; T0 = time.time(); TMAX = float(sys.argv[3]) if len(sys.argv) > 3 else 1e12   # optional time cap in seconds
for r in t.itertuples():
    if int(r.sid) in done: continue
    if time.time() - T0 > TMAX: print("time cap reached", flush=True); break
    p = {"-source": "I/355/gaiadr3", "-out": "Source,RA_ICRS,DE_ICRS,Gmag", "-c": f"{r.ra:.7f} {r.dec:+.7f}", "-c.rs": "5", "-out.max": "50", "-out.add": "_r"}
    try:
        viz_query(p, tmp, timeout=120)
    except RuntimeError as e:
        if "403" in str(e): raise
        nfail += 1; print("failed", r.sid, str(e)[:120], flush=True); continue
    z = read_tsv(tmp, ["_r", "Gmag"])
    seen = False; rows = []
    for q in z.to_dict("records"):
        if str(q["Source"]) == str(r.sid): seen = True; continue
        rows.append(dict(sid=r.sid, source_id=q["Source"], phot_g_mean_mag=q["Gmag"], sep=q["_r"], self_found=""))   # _r in arcsec (checked)
    rows.append(dict(sid=r.sid, source_id=-1, phot_g_mean_mag=np.nan, sep=np.nan, self_found=seen))
    w.writerows(rows); fh.flush()
    time.sleep(0.5)
fh.close()
o = pd.read_csv(prog)
o.to_csv(outp, index=False); print(len(t), "targets;", (o.source_id != -1).sum(), "neighbours within 5\";", nfail, "failed")
