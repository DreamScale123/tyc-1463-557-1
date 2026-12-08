# Same-plate neighbours (same planid, lmjd, spid) for each too-faint star's chosen spectrum, via LAMOST SQL.
import requests, time, pandas as pd, numpy as np, io, os
D="."
URL="https://www.lamost.org/dr10/v2.0/sql/q"; H={"User-Agent":"astro-archive-client/1.0"}
m=pd.read_pickle(f"{D}/work/final.pkl"); tf=m[m.cuts&m.toofaint]
out=f"{D}/work/sameplate.csv"; done=set(pd.read_csv(out).tf_obsid) if os.path.exists(out) else set()
for _,r in tf.iterrows():
    if int(r.obsid) in done: continue
    sql=(f"select c.obsid,c.gaia_source_id,c.planid,c.lmjd,c.spid,c.fiberid,c.snru,c.snrg,s.teff,s.logg,s.feh,s.rv from catalogue c join stellar s on c.obsid=s.obsid "
         f"where c.planid='{r.planid}' and c.lmjd={int(r.lmjd)} and c.spid={int(r.spid)} and s.teff between {r.teff_L-300:.0f} and {r.teff_L+300:.0f} "
         f"and s.logg>=3.8 and s.feh>-0.4 and c.snru>=10 and c.obsid<>{int(r.obsid)}")
    for att in range(4):
        try:
            q=requests.post(URL,data={"sql":sql,"output.fmt":"csv"},headers=H,timeout=120)
            if q.status_code==200 and q.text.lstrip("﻿").startswith("obsid"): break
        except Exception as e: pass
        time.sleep(10*(att+1))
    else: print("fail",r.obsid); continue
    t=pd.read_csv(io.StringIO(q.text.lstrip("﻿")))
    if len(t):
        t["dT"]=(t.teff-r.teff_L).abs(); t=t.sort_values("dT").head(8)
    else: t=pd.DataFrame(columns=["obsid"])
    t["tf_obsid"]=int(r.obsid); t["tf_sid"]=r.sid
    if len(t)==0: t=pd.DataFrame({"tf_obsid":[int(r.obsid)],"tf_sid":[r.sid]})
    t.to_csv(out,mode="a",header=not os.path.exists(out),index=False)
print("DONE")
