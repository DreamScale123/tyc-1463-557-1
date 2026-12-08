# LAMOST DR10 v2.0 catalogue+stellar rows (all spectra) for a list of Gaia DR3 ids, via the public SQL interface.
import requests, time, sys, io, pandas as pd, numpy as np, os
D="."
URL="https://www.lamost.org/dr10/v2.0/sql/q"; H={"User-Agent":"astro-archive-client/1.0"}
idfile, out = sys.argv[1], sys.argv[2]
ids=[str(int(x)) for x in pd.read_csv(idfile).sid]
done=set()
if os.path.exists(out):
    try: done=set(pd.read_csv(out,usecols=["gaia_source_id"]).gaia_source_id.astype(str))
    except Exception: pass
todo=[i for i in ids if i not in done]
# note: stars with no LAMOST row will be re-queried on restart; fine.
COLS="c.obsid,c.gaia_source_id,c.obsdate,c.lmjd,c.planid,c.spid,c.fiberid,c.ra_obs,c.dec_obs,c.snru,c.snrg,c.snrr,c.class,c.subclass,c.fibertype,s.teff,s.teff_err,s.logg,s.logg_err,s.feh,s.feh_err,s.rv,s.rv_err"
B=400; first=not os.path.exists(out) or os.path.getsize(out)==0
f=open(out,"a")
for k in range(0,len(todo),B):
    chunk=todo[k:k+B]
    sql=f"select {COLS} from catalogue c join stellar s on c.obsid=s.obsid where c.gaia_source_id in ("+",".join(f"'{i}'" for i in chunk)+")"
    for att in range(5):
        try:
            r=requests.post(URL,data={"sql":sql,"output.fmt":"csv"},headers=H,timeout=180)
            if r.status_code==200 and r.text.lstrip("﻿").startswith("obsid"): break
            print("bad",r.status_code,r.text[:200],flush=True)
        except Exception as e: print("err",repr(e)[:200],flush=True)
        time.sleep(10*(att+1))
    else:
        print("GIVEUP chunk",k,flush=True); continue
    t=r.text.lstrip("﻿")
    if not first: t=t.split("\n",1)[1] if "\n" in t else ""
    f.write(t if t.endswith("\n") or not t else t+"\n"); f.flush(); first=False
    print(k+len(chunk),"/",len(todo),flush=True)
f.close(); print("DONE",flush=True)
