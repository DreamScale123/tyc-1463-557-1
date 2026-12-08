# Exploratory extras: (1) how many K cooler would a CN-strong star need to be to explain its CN residual (teff model);
# (2) CN-strong fraction vs depth among near-solar ([Fe/H]>-0.2) stars of the dose sample; (3) DR3-only >=0.75 stars.
import pandas as pd, numpy as np, json
D="."
A=pd.read_pickle(f"{D}/work/analysis.pkl"); R=A["R"]; T=A["tabs"]["teff"]; tf=T["tf"]; m=T["m"]
def design(teff,feh,logg):
    x=(np.asarray(teff,float)-5500)/1000; f=np.asarray(feh,float); g=np.asarray(logg,float)-4.4
    return np.c_[np.ones(len(x)),x,x**2,x**3,f,f**2,g,x*f]
out={}
cs=tf[tf.z_CN3883>4]
for col in ["CN3883","Mgb","NaD","G4300","Fe5270"]:
    c=np.array(R["teff"]["fits"][col]["coef"])
    d200=(design(cs.teff_L-200,cs.feh_L,cs.logg_L)@c-design(cs.teff_L,cs.feh_L,cs.logg_L)@c)
    out[f"{col}_change_if_200K_cooler_median"]=float(np.median(d200))
    out[f"{col}_median_residual_cnstrong"]=float(cs[f"res_{col}"].median())
# needed cooling for CN residual
c=np.array(R["teff"]["fits"]["CN3883"]["coef"]); need=[]
for _,r in cs.iterrows():
    base=design([r.teff_L],[r.feh_L],[r.logg_L])@c
    for dT in range(0,3001,25):
        if (design([r.teff_L-dT],[r.feh_L],[r.logg_L])@c-base)[0]>=r.res_CN3883: need.append(dT); break
    else: need.append(">3000")
out["K_cooler_needed_to_explain_CN_residual"]=need
print(json.dumps(out,indent=1,default=str))
dose=pd.read_csv(f"{D}/work/dose_sample.csv"); dd=dose.merge(m[["sid","usable","z_CN3883","feh_L","toofaint","depth3"]],on="sid"); dd=dd[dd.usable]
rows=[]
for b,g in dd.groupby("bin",sort=False):
    h=g[g.feh_L>-0.2]; rows.append((b,int((h.z_CN3883>4).sum()),len(h),int((g[g.feh_L<=-0.2].z_CN3883>4).sum()),int((g.feh_L<=-0.2).sum())))
print("dose by feh (bin, k feh>-0.2, n, k feh<=-0.2, n):"); [print(r) for r in rows]
out["dose_by_feh"]=rows
d75=dd[dd.bin=="0.75,99"]; only3=d75[~d75.toofaint.astype(bool)]
out["dr3_only_ge075"]=dict(k=int((only3.z_CN3883>4).sum()),n=len(only3))
print("DR3>=0.75 but not DR4-confirmed:",out["dr3_only_ge075"])
json.dump(out,open(f"{D}/work/extra.json","w"),indent=1,default=str)
