# NUV excess test: NUV - G against teff/[Fe/H] fitted on comparison stars; too-faint residuals; CN-strong subset.
import pandas as pd, numpy as np, json
from scipy.stats import mannwhitneyu
D="."
g=pd.read_csv(f"{D}/work/galex.csv").drop_duplicates("sid")
m=pd.read_pickle(f"{D}/work/final.pkl"); A=pd.read_pickle(f"{D}/work/analysis.pkl"); m2=A["tabs"]["teff"]["m"][["sid","z_CN3883","usable"]]
x=g.merge(m[["sid","G","teff_L","feh_L","logg_L","bprp"]],on="sid").merge(m2,on="sid",how="left")
x["det"]=x.NUV.notna(); x["nuvg"]=x.NUV-x.G
c=x[(x.grp=="comp")&x.det]
def dsn(d): t=(d.teff_L-5500)/1000; return np.c_[np.ones(len(d)),t,t**2,d.feh_L]
keep=np.ones(len(c),bool)
for it in range(5):
    cf,*_=np.linalg.lstsq(dsn(c[keep]),c.nuvg.values[keep],rcond=None); r=c.nuvg.values-dsn(c)@cf; s=1.4826*np.median(np.abs(r[keep])); keep=np.abs(r)<3*s
x["dnuv"]=x.nuvg-dsn(x)@cf
t=x[(x.grp=="tf")]; cc=x[x.grp=="comp"]
res=dict(n_tf=len(t),n_tf_det=int(t.det.sum()),n_comp=len(cc),n_comp_det=int(cc.det.sum()),sigma_comp=float(s),
 median_dnuv_tf=float(t.dnuv.median()),median_dnuv_comp=float(cc.dnuv.median()),mw_p=float(mannwhitneyu(t.dnuv.dropna(),cc.dnuv.dropna()).pvalue),
 frac_excess_tf=float((t.dnuv<-0.75).sum()/t.det.sum()),frac_excess_comp=float((cc.dnuv<-0.75).sum()/cc.det.sum()),
 fuv_det_tf=int(t.FUV.notna().sum()),fuv_det_comp=int(cc.FUV.notna().sum()))
cs=t[t.z_CN3883>4]; res["cnstrong_tf"]=cs[["sid","NUV","FUV","dnuv","z_CN3883"]].to_dict("records")
print(json.dumps(res,indent=1,default=float))
json.dump(res,open(f"{D}/work/galex_result.json","w"),indent=1,default=float)
