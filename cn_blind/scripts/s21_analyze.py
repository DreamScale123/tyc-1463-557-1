# Main analysis per CRITERIA.md (sections 6-9). Writes work/analysis.pkl and prints numbers.
import pandas as pd, numpy as np, json, os
from scipy.stats import fisher_exact, mannwhitneyu
D="."
m=pd.read_pickle(f"{D}/work/final.pkl"); m["obsid"]=m.obsid.astype(np.int64)
meas=pd.read_csv(f"{D}/work/meas.csv").drop_duplicates("obsid")
m=m.merge(meas,on="obsid",how="left")
m["usable"]=(m.CN3883_fgood>=0.9)&(m.sn_cont>=5)&m.CN3883.notna()
pt=pd.read_csv(f"{D}/work/match_teff.csv"); pc=pd.read_csv(f"{D}/work/match_colour.csv"); dose=pd.read_csv(f"{D}/work/dose_sample.csv")
tfall=m[m.cuts&m.toofaint]; tf=tfall[tfall.usable].copy()
IDX=["CN3883","FALSE","CAK","CN1","G4300","NaD","Mgb","Fe5270","Fe5335"]
def design(df,var):
    x=(df.teff_L-5500)/1000 if var=="teff" else (df.bprp-0.85)/0.2
    f=df.feh_L; g=df.logg_L-4.4
    return np.c_[np.ones(len(df)),x,x**2,x**3,f,f**2,g,x*f]
def fit(df,col,var):
    ok=df[col].notna().values; A=design(df,var); y=df[col].values; keep=ok.copy()
    for it in range(5):
        c,*_=np.linalg.lstsq(A[keep],y[keep],rcond=None); r=y-A@c
        s=1.4826*np.nanmedian(np.abs(r[keep]-np.nanmedian(r[keep])))
        keep=ok&(np.abs(r)<3*s)
    return c
def sigfun(res,snru):
    ok=np.isfinite(res); res=res[ok]; ls=np.log10(snru[ok])
    q=np.quantile(ls,[0,.2,.4,.6,.8,1]); cen=[];sg=[]
    for a,b in zip(q[:-1],q[1:]):
        mm=(ls>=a)&(ls<=b); cen.append(np.median(ls[mm])); sg.append(1.4826*np.median(np.abs(res[mm]-np.median(res[mm]))))
    return lambda s: np.interp(np.log10(s),cen,sg)
R={}; tabs={}
for var,pairs in [("teff",pt),("colour",pc)]:
    comp=m[m.sid.isin(pairs.sid)&m.usable].copy()
    dnorm=m[m.sid.isin(dose[dose.bin=="-0.25,0.25"].sid)&m.usable]
    normals=pd.concat([comp,dnorm]).drop_duplicates("sid")
    out={}
    for col in IDX:
        c=fit(normals,col,var)
        for df in (normals,comp,tf,m):
            df[f"res_{col}"]=df[col].values-design(df,var)@c
        sf=sigfun(normals[f"res_{col}"].values,normals.snru.values)
        for df in (normals,comp,tf,m):
            df[f"z_{col}"]=df[f"res_{col}"]/sf(df.snru.values)
        out[col]=dict(coef=c.tolist(),sig_med=float(np.median(sf(normals.snru.values))))
        if col=="CN3883":
            p995=float(np.nanpercentile(normals.res_CN3883,99.5)); out["p995"]=p995
    # main count
    k=int((tf.z_CN3883>4).sum()); n=len(tf); K=int((comp.z_CN3883>4).sum()); N=len(comp)
    k2=int((tf.res_CN3883>out["p995"]).sum()); K2=int((comp.res_CN3883>out["p995"]).sum())
    R[var]=dict(n=n,k=k,N=N,K=K,p_one=fisher_exact([[k,n-k],[K,N-K]],alternative="greater")[1],p_two=fisher_exact([[k,n-k],[K,N-K]])[1],
                k_p995=k2,K_p995=K2,p995_one=fisher_exact([[k2,n-k2],[K2,N-K2]],alternative="greater")[1],
                median_z_tf=float(tf.z_CN3883.median()),median_z_comp=float(comp.z_CN3883.median()),
                n_normals_fit=len(normals),p995=out["p995"],fits=out)
    # other indices: group median offset in sigma units
    oth={}
    for col in IDX:
        a=tf[f"z_{col}"].dropna(); b=comp[f"z_{col}"].dropna()
        if len(a)>3 and len(b)>3:
            oth[col]=dict(median_z_tf=float(a.median()),median_z_comp=float(b.median()),diff=float(a.median()-b.median()),
                          mw_p=float(mannwhitneyu(a,b).pvalue),n_tf=len(a),n_comp=len(b),frac_z_gt4_tf=float((a>4).mean()),frac_z_gt4_comp=float((b>4).mean()))
    R[var]["other_indices"]=oth
    tabs[var]=dict(tf=tf.copy(),comp=comp.copy(),normals=normals.copy(),m=m.copy())
    print(var,json.dumps({k:v for k,v in R[var].items() if k not in("fits","other_indices")},default=float))
    for col,v in oth.items(): print("   ",col,{k:round(x,4) if isinstance(x,float) else x for k,x in v.items()})
pd.to_pickle(dict(R=R,tabs=tabs,tfall=tfall),f"{D}/work/analysis.pkl")
