# SIMBAD (Harvard mirror TAP) identification of all too-faint stars: nearest object within 5 arcsec.
import requests, time, pandas as pd, numpy as np, json
D="."; S=requests.Session(); S.headers.update({"User-Agent":"astro-archive-client/1.0"})
def tap(q):
    for a in range(4):
        try:
            r=S.get("https://simbad.cfa.harvard.edu/simbad/sim-tap/sync",params=dict(request="doQuery",lang="adql",format="json",query=q),timeout=90)
            if r.status_code==200: return r.json()["data"]
        except Exception as e: pass
        time.sleep(2+2*a)
    return None
m=pd.read_pickle(f"{D}/work/final.pkl"); tf=m[m.cuts&m.toofaint]
out=[]
for r in tf.itertuples():
    rows=tap(f"SELECT main_id, otype, sp_type, ra, dec, nbref FROM basic WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {r.ra:.6f}, {r.dec:.6f}, {5/3600:.6f}))=1")
    if rows is None: out.append(dict(sid=r.sid,status="fail")); continue
    objs=sorted([dict(main_id=o[0],otype=o[1],sp=o[2],sep=float(3600*np.hypot((o[3]-r.ra)*np.cos(np.radians(r.dec)),o[4]-r.dec)),nbref=o[5]) for o in rows],key=lambda o:o["sep"])
    out.append(dict(sid=r.sid,status="ok",objs=objs)); time.sleep(0.5)
json.dump(out,open(f"{D}/work/simbad_toofaint.json","w"),indent=0,default=str); print("DONE",len(out))
