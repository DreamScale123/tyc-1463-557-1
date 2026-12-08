# Dose, repeat, same-plate, temperature consistency, CN-strong normals, fibre offsets, RV (CRITERIA 8-9).
import pandas as pd, numpy as np, json, os
from scipy.stats import mannwhitneyu, fisher_exact, spearmanr
D="."
A=pd.read_pickle(f"{D}/work/analysis.pkl"); R=A["R"]; T=A["tabs"]["teff"]
m=T["m"]; tf=T["tf"]; comp=T["comp"]; normals=T["normals"]
meas=pd.read_csv(f"{D}/work/meas.csv").drop_duplicates("obsid")
lam=pd.read_pickle(f"{D}/work/lam_all.pkl")
c=np.array(R["teff"]["fits"]["CN3883"]["coef"])
def design(teff,feh,logg):
    x=(np.asarray(teff)-5500)/1000; f=np.asarray(feh); g=np.asarray(logg)-4.4
    return np.c_[np.ones(len(x)),x,x**2,x**3,f,f**2,g,x*f]
# sigma function rebuilt from normals
res=normals.res_CN3883.values; ls=np.log10(normals.snru.values); q=np.quantile(ls,[0,.2,.4,.6,.8,1]); cen=[];sg=[]
for a,b in zip(q[:-1],q[1:]):
    mm=(ls>=a)&(ls<=b); cen.append(np.median(ls[mm])); sg.append(1.4826*np.median(np.abs(res[mm]-np.median(res[mm]))))
sig=lambda s: np.interp(np.log10(s),cen,sg)
B={}
# 1. dose
dose=pd.read_csv(f"{D}/work/dose_sample.csv")
dd=dose.merge(m[["sid","usable","z_CN3883","res_CN3883","toofaint"]],on="sid")
rows=[]
for b,g in dd.groupby("bin",sort=False):
    g=g[g.usable]; rows.append(dict(bin=b,n=len(g),k=int((g.z_CN3883>4).sum()),frac=float((g.z_CN3883>4).mean()) if len(g) else np.nan,median_z=float(g.z_CN3883.median()) if len(g) else np.nan,frac_z_gt2=float((g.z_CN3883>2).mean()) if len(g) else np.nan))
g=dd[(dd.bin=="0.75,99")&dd.usable&dd.toofaint]; rows.append(dict(bin=">=0.75 DR3 and DR4 (in dose draw)",n=len(g),k=int((g.z_CN3883>4).sum()),frac=float((g.z_CN3883>4).mean()) if len(g) else np.nan,median_z=float(g.z_CN3883.median()) if len(g) else np.nan,frac_z_gt2=float((g.z_CN3883>2).mean()) if len(g) else np.nan))
B["dose"]=rows
for r in rows: print("dose",r)
# 2. repeat
rep=lam[lam.gaia_source_id.isin(tf.sid)&(lam.snru>=5)&~lam.obsid.isin(tf.obsid)].merge(meas,on="obsid")
rep=rep[(rep.CN3883_fgood>=0.9)&(rep.sn_cont>=5)]
rep=rep.merge(tf[["sid","teff_L","feh_L","logg_L","z_CN3883","res_CN3883"]].rename(columns={"sid":"gaia_source_id"}),on="gaia_source_id")
rep["res_rep"]=rep.CN3883-design(rep.teff_L,rep.feh_L,rep.logg_L)@c; rep["z_rep"]=rep.res_rep/sig(rep.snru.values)
rb=rep.sort_values("snru",ascending=False).drop_duplicates("gaia_source_id")
B["repeat"]=dict(n_stars=len(rb),spearman_res=float(spearmanr(rb.res_CN3883,rb.res_rep)[0]) if len(rb)>3 else None,
   median_diff_res=float((rb.res_rep-rb.res_CN3883).median()) if len(rb) else None,
   strong_first=int((rb.z_CN3883>4).sum()),strong_both=int(((rb.z_CN3883>4)&(rb.z_rep>4)).sum()),strong_first_rep_gt2=int(((rb.z_CN3883>4)&(rb.z_rep>2)).sum()),
   rows=rb[["gaia_source_id","obsid","snru","z_CN3883","z_rep"]].to_dict("records"))
print("repeat",{k:v for k,v in B["repeat"].items() if k!="rows"})
# 3. same plate
if os.path.exists(f"{D}/work/sameplate.csv"):
    sp=pd.read_csv(f"{D}/work/sameplate.csv").dropna(subset=["obsid"]); sp["obsid"]=sp.obsid.astype(np.int64)
    sp=sp.merge(meas,on="obsid"); sp=sp[(sp.CN3883_fgood>=0.9)&(sp.sn_cont>=5)]
    sp["res"]=sp.CN3883-design(sp.teff,sp.feh,sp.logg)@c
    g=sp.groupby("tf_sid").agg(n_sp=("res","size"),med_res_sp=("res","median"))
    t=tf.merge(g,left_on="sid",right_index=True,how="left")
    t["dz_plate"]=(t.res_CN3883-t.med_res_sp)/sig(t.snru.values)
    tt=t[t.n_sp>=3]
    B["sameplate"]=dict(n_tf_with_ge3=len(tt),median_platemed_res=float(tt.med_res_sp.median()),median_dz=float(tt.dz_plate.median()),
        strong_before=int((tt.z_CN3883>4).sum()),strong_after=int((tt.dz_plate>4).sum()),
        strong_before_all=int((tf.z_CN3883>4).sum()),
        median_z_plate_neighbours=float((sp.res/sig(sp.snru.values)).median()), n_neigh=len(sp))
    # null: leave-one-out for the neighbours themselves (groups with >=4)
    nul=[]
    for k,gg in sp.groupby("tf_sid"):
        if len(gg)<4: continue
        for i in range(len(gg)):
            others=gg.res.drop(gg.index[i]); nul.append((gg.res.iloc[i]-others.median())/sig(np.array([gg.snru.iloc[i]]))[0])
    nul=np.array(nul); B["sameplate"].update(null_n=len(nul),null_frac_dz_gt4=float((nul>4).mean()),null_k_dz_gt4=int((nul>4).sum()),null_median=float(np.median(nul)))
    tf=tf.merge(t[["sid","n_sp","med_res_sp","dz_plate"]],on="sid",how="left")
    print("sameplate",B["sameplate"])
# 4. temperature consistency
def tdesign(df): x=(df.bprp-0.85)/0.2; f=df.feh_L; return np.c_[np.ones(len(df)),x,x**2,x**3,f,x*f]
cc,*_=np.linalg.lstsq(tdesign(normals),normals.teff_L.values,rcond=None)
for df in (tf,comp): df["dT_colour"]=df.teff_L-tdesign(df)@cc
sel=pd.read_pickle(f"{D}/work/sel.pkl"); rn=sel[sel.has4&sel.normal]
B["teff"]=dict(median_dT_tf=float(tf.dT_colour.median()),median_dT_comp=float(comp.dT_colour.median()),mw_p=float(mannwhitneyu(tf.dT_colour,comp.dT_colour).pvalue),
   sd_dT_comp=float(1.4826*np.median(np.abs(comp.dT_colour-comp.dT_colour.median()))),n_tf_dT_lt_m200=int((tf.dT_colour<-200).sum()),
   dr4_gspphot_minus_lamost_tf=float((tf.teff_4-tf.teff).median()),dr4_gspphot_minus_lamost_randnorm=float((rn.teff_4-rn.teff).median()),
   dr4_ebprp_tf=float(tf.ebpminrp_4.median()),dr4_ebprp_randnorm=float(rn.ebpminrp_4.median()),
   dr4_mh_tf=float(tf.mh_4.median()),feh_lamost_tf=float(tf.feh_L.median()),dr4_logg_tf=float(tf.logg_4.median()),dr4_logg_randnorm=float(rn.logg_4.median()))
print("teff",B["teff"])
# 5. CN-strong normals
cs=comp[comp.z_CN3883>4]
B["cnstrong_normals"]=cs[["sid","obsid","teff_L","logg_L","feh_L","snru","snrg","subclass","depth3","CN3883","z_CN3883","sn_cont","z_CAK","z_FALSE","z_CN1","z_G4300"]].to_dict("records")
print("CN-strong normals",len(cs)); print(cs[["teff_L","logg_L","feh_L","snru","subclass","depth3","z_CN3883","z_CAK","z_FALSE","z_CN1","z_G4300"]].to_string())
# 6. fibre offsets and RV
def sep(df): return 3600*np.hypot((df.ra_obs-df.ra)*np.cos(np.radians(df.dec)),df.dec_obs-df.dec)
tf["fib_sep"]=sep(tf); comp["fib_sep"]=sep(comp)
B["fibre"]=dict(median_sep_tf=float(tf.fib_sep.median()),median_sep_comp=float(comp.fib_sep.median()),n_tf_gt3=int((tf.fib_sep>3).sum()),frac_comp_gt3=float((comp.fib_sep>3).mean()))
tf["dRV"]=tf.radial_velocity_4-tf.rv_L
B["rv"]=dict(n_with_dr4rv=int(tf.dRV.notna().sum()),n_absdRV_gt20=int((tf.dRV.abs()>20).sum()),median_absdRV=float(tf.dRV.abs().median()))
print("fibre",B["fibre"],"rv",B["rv"])
pd.to_pickle(dict(B=B,tf=tf,comp=comp,rep=rep),f"{D}/work/breaks.pkl")
json.dump(B,open(f"{D}/work/breaks.json","w"),default=lambda o: o.item() if hasattr(o,"item") else str(o),indent=1)
print("sameplate_full",B.get("sameplate"))
