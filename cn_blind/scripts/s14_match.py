# Build comparison samples (teff- and colour-matched), dose-bin samples, and the download list. CRITERIA sections 4, 8.
import pandas as pd, numpy as np
D="."
m=pd.read_pickle(f"{D}/work/final.pkl")
ok=m[m.cuts]
tf=ok[ok.toofaint].sample(frac=1,random_state=1)
pool=ok[ok.normal].copy()
n=len(tf); M=20 if n<=150 else int(np.ceil(3000/n))
print("n too-faint",n,"M",M,"pool",len(pool))
def match(xcol,xs,xtol):
    used=np.zeros(len(pool),bool); pairs=[]
    X=pool[xcol].values; F=pool.feh_L.values; S=np.log10(pool.snru.values)
    for _,r in tf.iterrows():
        dx=(X-r[xcol])/xs; df=(F-r.feh_L)/0.1; ds=(S-np.log10(r.snru))/0.1
        okm=(~used)&(np.abs(X-r[xcol])<=xtol)&(np.abs(F-r.feh_L)<=0.15)&(np.abs(S-np.log10(r.snru))<=0.2)
        d2=np.where(okm,dx**2+df**2+ds**2,np.inf)
        idx=np.argsort(d2)[:M]; idx=idx[np.isfinite(d2[idx])]
        used[idx]=True
        pairs+= [(r.sid,pool.sid.iloc[i]) for i in idx]
    return pd.DataFrame(pairs,columns=["tf_sid","sid"])
pt=match("teff_L",100.0,150.0); pc=match("bprp",0.02,0.03)
print("teff-matched",len(pt),"colour-matched",len(pc),"union",len(set(pt.sid)|set(pc.sid)))
pt.to_csv(f"{D}/work/match_teff.csv",index=False); pc.to_csv(f"{D}/work/match_colour.csv",index=False)
# dose bins (DR3 depth), up to 300 random stars per bin passing cuts
bins=[(-1.0,-0.5),(-0.5,-0.25),(-0.25,0.25),(0.25,0.5),(0.5,0.75),(0.75,99)]
dose=[]
for lo,hi in bins:
    b=ok[(ok.depth3>=lo)&(ok.depth3<hi)]
    b=b.sample(min(300,len(b)),random_state=5)
    dose.append(pd.DataFrame({"sid":b.sid,"bin":f"{lo},{hi}"})); print("dose bin",lo,hi,"available",((ok.depth3>=lo)&(ok.depth3<hi)).sum(),"taken",len(b))
dose=pd.concat(dose); dose.to_csv(f"{D}/work/dose_sample.csv",index=False)
need=set(pt.sid)|set(pc.sid)|set(dose.sid)
lst=m[m.sid.isin(need)][["obsid","sid","rv_L"]]
# order: comparison first, then dose
pri=lst.sid.isin(set(pt.sid)|set(pc.sid))
lst=pd.concat([lst[pri],lst[~pri]])
lst.obsid.astype(np.int64).to_csv(f"{D}/work/dl_normals.txt",index=False,header=False)
print("download list",len(lst))
