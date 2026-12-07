# GALAH gravity test, final assembly. Controls -> cell medians; faint stars -> residual r and deficit delta; groups by astrometry and metal content.
import numpy as np, pandas as pd, json, os
dt={"gaiadr3_source_id":str,"sobject_id":str}
c=pd.concat([pd.read_csv("data/galah_ctrl.csv",dtype=dt), pd.read_csv("data/galah_ctrl_lowsn.csv",dtype=dt)], ignore_index=True)
c=c[c.logg_spec.notna()&(c.parallax/c.e_parallax>50)].sort_values("snr_px_ccd2",ascending=False).drop_duplicates("gaiadr3_source_id")
def cells(d):
    d=d.copy(); d["tc"]=(d.teff//100).astype(int); d["mc"]=np.floor((d.fe_h+3.0)/0.2).astype(int)
    d["sc"]=np.select([d.snr_px_ccd2<30,d.snr_px_ccd2<50,d.snr_px_ccd2<80],[0,1,2],3); d["dl"]=d.logg_spec-d.logg; return d
c=cells(c); dw=c[c.logg>=4.2]
med=dw.groupby(["tc","mc","sc"]).agg(dmed=("dl","median"),n3=("dl","size")).reset_index()
lmed=dw.groupby(["tc","mc"]).agg(lmed=("logg","median"),lsmed=("logg_spec","median"),ncell=("logg","size")).reset_index()
dw=dw.merge(med,on=["tc","mc","sc"]).merge(lmed,on=["tc","mc"]); dw["r"]=dw.dl-dw.dmed
sig={s:1.4826*(dw[(dw.sc==s)&(dw.n3>=50)].r).abs().median() for s in range(4)}
print("controls (dwarfs):",len(dw),"sigma r by S/N band 20-30/30-50/50-80/80+:",{k:round(v,3) for k,v in sig.items()})
# --- does logg_spec follow real smallness? metal-poor dwarfs vs solar dwarfs at the same temperature
print("\nReal small stars (metal-poor dwarfs) vs solar-metal dwarfs, S/N>=30:  Teff | solar: n, logg(L), logg_spec | metal-poor [Fe/H]<-0.8: n, logg(L), logg_spec | recovered slope")
for a in range(5200,6400,200):
    x=dw[(dw.teff>=a)&(dw.teff<a+200)&(dw.sc>=1)]; s=x[x.fe_h.between(-0.2,0.2)]; m=x[x.fe_h<-0.8]
    if len(m)<15: print(a,"few metal-poor",len(m)); continue
    print(a,len(s),"%.3f %.3f"%(s.logg.median(),s.logg_spec.median()),"|",len(m),"%.3f %.3f"%(m.logg.median(),m.logg_spec.median()),"| %.2f"%((m.logg_spec.median()-s.logg_spec.median())/(m.logg.median()-s.logg.median())))
# --- faint stars
f=pd.read_csv("data/galah_faint_all.csv",dtype=dt)
co=np.array(json.load(open("data/ridge_co.json"))["co"])
def ridge(cl,mh): x=np.asarray(cl,float)-0.82; m=np.asarray(mh,float); return np.vstack([np.ones_like(x),x,x**2,x**3,x**4,x**5,m,m**2]).T@co
f["MG"]=f.phot_g_mean_mag+5*np.log10(f.parallax)-10; f["D_solar"]=f.MG-ridge(f.bp_rp,np.zeros(len(f)))
u=f[f.flag_sp.isin([0,64])&(f.snr_px_ccd2>=20)&f.logg_spec.notna()&(f.rv_comp_nr==1)&f.teff.between(5000,6399)].copy()
u=cells(u.sort_values("snr_px_ccd2",ascending=False).drop_duplicates("gaiadr3_source_id"))
u=u.merge(med,on=["tc","mc","sc"],how="left").merge(lmed,on=["tc","mc"],how="left"); u["r"]=u.dl-u.dmed; u["delta"]=u.logg-u.lmed
u["sig"]=u.sc.map(sig)
print("\nfaint GALAH stars with a usable spectrum:",len(u)," of which cell medians available:",u.r.notna().sum())
g=pd.read_csv("data/dr4.csv",dtype={"source_id":str}) if os.path.exists("data/dr4.csv") else None
if g is not None:
    g=g.rename(columns={"parallax":"plx4","ruwe":"ruwe4","radial_velocity":"rv4","phot_g_mean_mag":"g4"})
    u=u.merge(g[["source_id","plx4","parallax_error","ruwe4","rv4","astrometry_origin","unreliable_astrometry","rv_renormalised_gof","mh_gspspec_ann","logg_gspspec_ann"]],left_on="gaiadr3_source_id",right_on="source_id",how="left")
    nss=set()
    for t in ("nss_two_body_orbit","nss_acceleration_astro","nss_non_linear_spectro","nss_multiple_orbits","nss_vim_fl","nss_resolved_pair","nss_multiplicity"):
        p=f"data/{t}.csv"
        if os.path.exists(p):
            z=pd.read_csv(p,dtype=str); nss|=set(z.source_id); print(t,len(z))
    u["nss"]=u.gaiadr3_source_id.isin(nss); u["pr"]=u.plx4/u.parallax
    u["drv"]=(u.rv_comp_1-u.rv4).abs()
    u["grp"]=np.where(u.nss|(u.ruwe>1.4)|u.plx4.isna()|((u.pr-1).abs()>0.05),"wrong_distance",
              np.where((u.ruwe<1.25)&(u.ruwe4<1.25)&((u.pr-1).abs()<0.02)&~(u.drv>5),"clean","unclear"))
    u["pred_fake"]=np.where(u.plx4.notna(),-2*np.log10(u.parallax/u.plx4),np.nan)   # change in logg(L) if DR4 parallax is used
else:
    u["grp"]=np.where(u.ruwe>1.4,"wrong_distance",np.where(u.ruwe<1.25,"clean?","unclear"))
u["met"]=np.where(u.fe_h>=-0.4,"near-solar",np.where(u.fe_h<-0.8,"metal-poor","between"))
u.to_csv("data/faint_r.csv",index=False)
pd.set_option("display.width",250)
print("\ngroup x metal: n, mean D_solar, mean delta, mean r, s.e., slope of r on delta")
for (gr,me),x in u[u.r.notna()].groupby(["grp","met"]):
    se=np.sqrt((x.sig**2).sum())/len(x)
    sl=np.polyfit(x.delta,x.r,1)[0] if len(x)>=8 else np.nan
    print(f"{gr:15s} {me:11s} n={len(x):3d}  D_solar {x.D_solar.mean():.2f}  delta {x.delta.mean():+.3f}  r {x.r.mean():+.3f} ± {se:.3f}  median r {x.r.median():+.3f}  slope {sl:+.2f}")
cols=["gaiadr3_source_id","phot_g_mean_mag","bp_rp","D_solar","teff","fe_h","snr_px_ccd2","flag_sp","logg","logg_spec","delta","r","sig","ruwe"]+(["ruwe4","pr","nss","drv","mh_gspspec_ann"] if g is not None else [])
for gr in ("clean","clean?"):
    x=u[(u.grp==gr)&(u.met=="near-solar")&u.r.notna()].sort_values("D_solar",ascending=False)
    if len(x): print("\n",gr,"near-solar:\n",x[cols].round(3).to_string(index=False))
x=u[(u.grp=="wrong_distance")&(u.met=="near-solar")&u.r.notna()].sort_values("D_solar",ascending=False)
print("\nwrong-distance near-solar (first 25):\n",x[cols+(["pred_fake"] if g is not None else [])].head(25).round(3).to_string(index=False))
if g is not None and x.pred_fake.notna().sum()>=8:
    y=x[x.pred_fake.notna()&(x.pred_fake.abs()<1.5)]
    print("wrong-distance: regression of r on the logg(L) error implied by the DR4 distance: slope %.2f (n=%d), corr %.2f"%(np.polyfit(y.pred_fake,y.r,1)[0],len(y),np.corrcoef(y.pred_fake,y.r)[0,1]))
