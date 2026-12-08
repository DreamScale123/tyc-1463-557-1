# Stream the LAMOST DR10 v2.0 LRS stellar (AFGK) catalogue, keep rows whose gaia_source_id is in our star list.
import requests, zlib, csv, io, sys, time, pandas as pd, numpy as np
D="."
URL="https://www.lamost.org/dr10/v2.0/catdl?name=dr10_v2.0_LRS_stellar.csv.gz"
sids=set(pd.read_pickle(f"{D}/work/stars.pkl")["sid"].astype(np.int64).astype(str))
KEEP=["obsid","obsdate","lmjd","planid","spid","fiberid","ra_obs","dec_obs","snru","snrg","snrr","class","subclass","gaia_source_id","gaia_g_mean_mag","fibertype","teff","logg","feh","rv","rv_err"]
out=open(f"{D}/work/lamost_dr10_match.csv","w"); w=csv.writer(out); w.writerow(KEEP)
dec=zlib.decompressobj(31); buf=b""; hdr=None; idx=None; n=0; kept=0; nb=0; t0=time.time()
with requests.get(URL,headers={"User-Agent":"astro-archive-client/1.0"},stream=True,timeout=120) as r:
    r.raise_for_status()
    for ch in r.iter_content(1<<20):
        nb+=len(ch); buf+=dec.decompress(ch)
        lines=buf.split(b"\n"); buf=lines.pop()
        for ln in lines:
            row=ln.decode("utf-8","replace").split(",")
            if hdr is None:
                hdr=row; idx=[hdr.index(k) for k in KEEP]; gi=hdr.index("gaia_source_id"); continue
            n+=1
            if len(row)!=len(hdr): continue
            if row[gi] in sids:
                w.writerow([row[i] for i in idx]); kept+=1
        if nb % (50<<20) < (1<<20):
            print(f"{time.time()-t0:.0f}s {nb/1e6:.0f}MB rows={n} kept={kept}",flush=True)
out.close()
print("DONE",n,kept,time.time()-t0,flush=True)
