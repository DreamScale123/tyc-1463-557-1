# Robustness (not pre-registered): CN model without logg term; thresholds z>3, z>5; raw index without any model (matched sets).
import pandas as pd, numpy as np, json
from scipy.stats import fisher_exact
D="."
A=pd.read_pickle(f"{D}/work/analysis.pkl"); out={}
T=A["tabs"]["teff"]; tf=T["tf"].copy(); comp=T["comp"].copy(); nor=T["normals"].copy()
for thr in [3,5]:
    k=int((tf.z_CN3883>thr).sum()); K=int((comp.z_CN3883>thr).sum())
    out[f"z>{thr}"]=dict(k=k,n=len(tf),K=K,N=len(comp),p=fisher_exact([[k,len(tf)-k],[K,len(comp)-K]],alternative="greater")[1])
def X(d,logg=True):
    x=(d.teff_L-5500)/1000; f=d.feh_L; cols=[np.ones(len(d)),x,x**2,x**3,f,f**2,x*f]
    if logg: cols.append(d.logg_L-4.4)
    return np.c_[tuple(cols)]
y=nor.CN3883.values; keep=np.ones(len(nor),bool)
for it in range(5):
    c,*_=np.linalg.lstsq(X(nor,False)[keep],y[keep],rcond=None); r=y-X(nor,False)@c; s=1.4826*np.median(np.abs(r[keep]-np.median(r[keep]))); keep=np.abs(r)<3*s
rt=(tf.CN3883-X(tf,False)@c); rc=(comp.CN3883-X(comp,False)@c)
# same sigma(snru) as main: rescale by ratio of main z to main residual
st=tf.res_CN3883/tf.z_CN3883; sc=comp.res_CN3883/comp.z_CN3883
k=int((rt/st>4).sum()); K=int((rc/sc>4).sum()); out["no_logg_term"]=dict(k=k,n=len(tf),K=K,N=len(comp),p=fisher_exact([[k,len(tf)-k],[K,len(comp)-K]],alternative="greater")[1])
# model-free: each too-faint star vs its own 20 matched normals (raw index), robust z
pt=pd.read_csv(f"{D}/work/match_teff.csv"); zz=[]
for _,r in tf.iterrows():
    g=comp[comp.sid.isin(pt[pt.tf_sid==r.sid].sid)].CN3883
    if len(g)>=8:
        med=g.median(); sd=1.4826*np.median(np.abs(g-med)); zz.append((r.CN3883-med)/np.hypot(sd,r.CN3883_e))
zz=np.array(zz); out["model_free_vs_own_matches"]=dict(n=len(zz),k_gt4=int((zz>4).sum()))
print(json.dumps(out,indent=1,default=float)); json.dump(out,open(f"{D}/work/robust.json","w"),indent=1,default=float)
