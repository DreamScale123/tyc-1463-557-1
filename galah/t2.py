import pandas as pd, numpy as np, sys
d=pd.read_csv("data/galah_unique.csv", dtype={"gaiadr3_source_id":str,"sobject_id":str})
d["dl"]=d.logg_spec-d.logg
d["tc"]=(d.teff//100).astype(int); d["mc"]=np.floor((d.fe_h+2.0)/0.2).astype(int); d["sc"]=np.select([d.snr_px_ccd2<50,d.snr_px_ccd2<80],[0,1],2)
dw=d[d.logg>=4.2].copy()
g=dw.groupby(["tc","mc"]).logg
dw["p975"]=g.transform(lambda x: np.percentile(x,97.5)); dw["lmed"]=g.transform("median"); dw["ncell"]=g.transform("size")
g3=dw.groupby(["tc","mc","sc"]).dl
dw["dmed"]=g3.transform("median"); dw["n3"]=g3.transform("size")
dw["r"]=dw.dl-dw.dmed; dw["delta"]=dw.logg-dw.lmed
ok=dw[(dw.ncell>=200)&(dw.n3>=50)]
for s in (0,1,2):
    x=ok[ok.sc==s]; print("S/N band",s,len(x),"sigma r %.3f"%(1.4826*(x.r-x.r.median()).abs().median()))
sig={s:1.4826*(ok[ok.sc==s].r-ok[ok.sc==s].r.median()).abs().median() for s in (0,1,2)}
t=ok[(ok.fe_h>=-0.4)&(ok.logg>=ok.p975+0.10)].copy()
print("T2 candidates before astrometry check:",len(t))
print(t[["gaiadr3_source_id","teff","fe_h","snr_px_ccd2","logg","logg_spec","lmed","p975","delta","r","ruwe","parallax","phot_g_mean_mag","bp_rp","ebv","mass","lbol"]].sort_values("delta",ascending=False).to_string())
t.to_csv("data/t2_candidates.csv",index=False)
ok.to_csv("data/dwarfs_cells.csv",index=False)
print("mean r %.3f, median r %.3f, mean delta %.3f"%(t.r.mean(), t.r.median(), t.delta.mean()))
