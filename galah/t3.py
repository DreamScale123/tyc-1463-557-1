import pandas as pd, numpy as np
d=pd.read_csv("data/dwarfs_cells.csv", dtype={"gaiadr3_source_id":str,"sobject_id":str})
d=d[d.bp_rp.notna()&d.phot_g_mean_mag.notna()].copy()
d["MG"]=d.phot_g_mean_mag-5*np.log10(1000/d.parallax)+5
d["cc"]=np.floor(d.bp_rp/0.02).astype(int)
g=d.groupby(["cc","mc"])
d["ridge"]=g.MG.transform("median"); d["nc"]=g.MG.transform("size"); d["tcol"]=g.teff.transform("median")
d["D"]=d.MG-d.ridge; d["dT"]=d.teff-d.tcol
x=d[(d.nc>=100)&(d.ebv<0.10)]
print("usable",len(x),"D scatter %.3f"%(1.4826*(x.D-x.D.median()).abs().median()))
print("counts D>=0.6:",(x.D>=0.6).sum()," with fe_h>=-0.4:",((x.D>=0.6)&(x.fe_h>=-0.4)).sum()," and sane Teff:",((x.D>=0.6)&(x.fe_h>=-0.4)&(x.dT.abs()<150)).sum())
print("counts 0.4<=D<0.6, fe_h>=-0.4, sane:",((x.D>=0.4)&(x.D<0.6)&(x.fe_h>=-0.4)&(x.dT.abs()<150)).sum())
cols=["gaiadr3_source_id","ra","dec","phot_g_mean_mag","bp_rp","ebv","teff","dT","fe_h","snr_px_ccd2","MG","D","logg","logg_spec","delta","r","ruwe","parallax","rv_comp_1","rv_gaia_dr3","vsini","mg_fe"]
t=x[(x.D>=0.6)&(x.fe_h>=-0.4)&(x.dT.abs()<150)].sort_values("D",ascending=False)
pd.set_option("display.width",250)
print(t[cols].round(3).to_string())
t.to_csv("data/t3_tier1.csv",index=False)
t2=x[(x.D>=0.4)&(x.D<0.6)&(x.fe_h>=-0.4)&(x.dT.abs()<150)]
t2.to_csv("data/t3_tier2.csv",index=False)
for nm,s in (("tier1",t),("tier2",t2)):
    print(nm,len(s),"mean r %.3f median r %.3f  mean delta %.3f  pred(missing light, slope 0.8) %.3f"%(s.r.mean(),s.r.median(),s.delta.mean(),-0.8*s.delta.mean()))
# metal-poor subdwarfs selected the same way: D>=0.6 relative to SOLAR ridge? (they are in their own cells; report r for fe_h<-0.8)
mp=x[(x.fe_h<-0.8)]
print("metal-poor dwarfs",len(mp),"mean r %.3f"%mp.r.mean())
x.to_csv("data/dwarfs_D.csv",index=False)
