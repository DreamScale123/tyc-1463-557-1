# GALEX AIS (II/335) NUV/FUV within 4 arcsec for too-faint stars and 400 random teff-matched comparison stars (VizieR Harvard mirror ASU).
import requests, time, pandas as pd, numpy as np, os, io
D="."; H={"User-Agent":"astro-archive-client/1.0"}
m=pd.read_pickle(f"{D}/work/final.pkl"); pt=pd.read_csv(f"{D}/work/match_teff.csv")
tf=m[m.cuts&m.toofaint]; cp=m[m.sid.isin(pt.sid.sample(400,random_state=9))]
L=pd.concat([tf.assign(grp="tf"),cp.assign(grp="comp")])[["sid","ra","dec","grp"]]
out=f"{D}/work/galex.csv"; done=set(pd.read_csv(out).sid) if os.path.exists(out) else set()
f=open(out,"a"); 
if not done: f.write("sid,grp,n,NUV,e_NUV,FUV,e_FUV,sep\n")
for _,r in L.iterrows():
    if r.sid in done: continue
    url=f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=II/335/galex_ais&-c={r.ra:.6f}%20{r.dec:+.6f}&-c.rs=4&-out=NUVmag,e_NUVmag,FUVmag,e_FUVmag&-out.add=_r&-sort=_r"
    for att in range(3):
        try:
            q=requests.get(url,headers=H,timeout=60)
            if q.status_code==200: break
        except Exception: pass
        time.sleep(5*(att+1))
    else: continue
    rows=[l for l in q.text.split("\n") if l and not l.startswith("#")]
    data=[]
    for l in rows:
        p=l.split("\t")
        try: data.append([float(x) if x.strip() else np.nan for x in p])
        except ValueError: pass
    if data:
        d=data[0]; f.write(f"{r.sid},{r.grp},{len(data)},{d[1]},{d[2]},{d[3]},{d[4]},{d[0]}\n")
    else: f.write(f"{r.sid},{r.grp},0,,,,,\n")
    f.flush(); time.sleep(0.5)
print("DONE")
