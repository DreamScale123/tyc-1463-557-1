# Stratified look (exploratory): CN-strong rate by LAMOST [Fe/H] in too-faint vs their own matched comparison stars; Fe lines; |RV|.
import pandas as pd, numpy as np, json
from scipy.stats import fisher_exact, mannwhitneyu
D="."
A=pd.read_pickle(f"{D}/work/analysis.pkl"); out={}
for var in ["teff","colour"]:
    T=A["tabs"][var]; tf=T["tf"]; comp=T["comp"]; pairs=pd.read_csv(f"{D}/work/match_{var}.csv")
    comp=comp.merge(pairs,on="sid"); comp=comp.merge(tf[["sid","feh_L"]].rename(columns={"sid":"tf_sid","feh_L":"tf_feh"}),on="tf_sid")
    for lab,sel_t,sel_c in [("tf feh>-0.2",tf.feh_L>-0.2,comp.tf_feh>-0.2),("tf feh<=-0.2",tf.feh_L<=-0.2,comp.tf_feh<=-0.2)]:
        k=int((tf[sel_t].z_CN3883>4).sum()); n=int(sel_t.sum()); K=int((comp[sel_c].z_CN3883>4).sum()); N=int(sel_c.sum())
        p=fisher_exact([[k,n-k],[K,N-K]],alternative="greater")[1]
        out[f"{var} {lab}"]=dict(k=k,n=n,K=K,N=N,p_one=p); print(var,lab,f"k={k}/{n} K={K}/{N} p={p:.2e}")
T=A["tabs"]["teff"]; tf=T["tf"]; comp=T["comp"]
cs=tf[tf.z_CN3883>4]; ot=tf[tf.z_CN3883<=4]
for c in ["z_Fe5270","z_Fe5335","z_Mgb","z_NaD","z_CN1","z_G4300"]:
    print(c,"strong",round(cs[c].median(),2),"other tf",round(ot[c].median(),2),"comp",round(comp[c].median(),2))
for nm,d in [("strong",cs),("other tf",ot),("comp",comp)]:
    print("|rv_L|",nm,"median",round(d.rv_L.abs().median(),1),"frac>100",round((d.rv_L.abs()>100).mean(),3))
json.dump(out,open(f"{D}/work/strata.json","w"),indent=1)
