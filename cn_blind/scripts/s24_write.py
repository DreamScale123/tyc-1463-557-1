# Write members.csv, normals.csv, results.json.
import pandas as pd, numpy as np, json
D="."
A=pd.read_pickle(f"{D}/work/analysis.pkl"); R=A["R"]; tfall=A["tfall"]
Bk=pd.read_pickle(f"{D}/work/breaks.pkl"); B=Bk["B"]; tfb=Bk["tf"]
Tt=A["tabs"]["teff"]; Tc=A["tabs"]["colour"]
cols=["CN3883","FALSE","CAK","CN1","G4300","NaD","Mgb","Fe5270","Fe5335"]
mem=tfall[["sid","obsid","ra","dec","b","G","bprp","plx","plx_err","parallax_4","parallax_error_4","ruwe","ruwe_4","depth3","depth4","depth4c","teff_L","logg_L","feh_L","rv_L","snru","snrg","n_lam","planid","lmjd","spid","fiberid","subclass","usable","CN3883","CN3883_e","sn_cont","teff_4","logg_4","mh_4","ebpminrp_4","radial_velocity_4"]].copy()
t=Tt["tf"][["sid"]+[f"res_{c}" for c in cols]+[f"z_{c}" for c in cols]]
c=Tc["tf"][["sid","res_CN3883","z_CN3883"]].rename(columns={"res_CN3883":"res_CN3883_colourmodel","z_CN3883":"z_CN3883_colourmodel"})
mem=mem.merge(t,on="sid",how="left").merge(c,on="sid",how="left")
extra=[x for x in ["n_sp","med_res_sp","dz_plate","dT_colour","fib_sep","dRV"] if x in tfb.columns]
mem=mem.merge(tfb[["sid"]+extra],on="sid",how="left")
rep=Bk["rep"]
if len(rep):
    rb=rep.sort_values("snru",ascending=False).drop_duplicates("gaia_source_id")[["gaia_source_id","obsid","z_rep"]].rename(columns={"gaia_source_id":"sid","obsid":"repeat_obsid"})
    mem=mem.merge(rb,on="sid",how="left")
mem["CN_strong_teff"]=mem.z_CN3883>4; mem["CN_strong_colour"]=mem.z_CN3883_colourmodel>4
mem["CN_strong_p995_teff"]=mem.res_CN3883>R["teff"]["p995"]
mem.sort_values("z_CN3883",ascending=False).to_csv(f"{D}/members.csv",index=False)
nt=Tt["comp"]; nc=Tc["comp"]
pt=pd.read_csv(f"{D}/work/match_teff.csv"); pc=pd.read_csv(f"{D}/work/match_colour.csv")
nn=pd.concat([nt.assign(matching="teff"),nc.assign(matching="colour")])
nn=nn[["matching","sid","obsid","G","bprp","plx","depth3","teff_L","logg_L","feh_L","snru","snrg","subclass","planid","spid","CN3883","CN3883_e","sn_cont","res_CN3883","z_CN3883","z_FALSE","z_CAK","z_CN1","z_G4300"]]
nn=nn.merge(pd.concat([pt.assign(matching="teff"),pc.assign(matching="colour")]),on=["matching","sid"],how="left")
nn.to_csv(f"{D}/normals.csv",index=False)
def clean(o):
    if isinstance(o,dict): return {str(k):clean(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)): return [clean(v) for v in o]
    if isinstance(o,(np.floating,)): return float(o)
    if isinstance(o,(np.integer,)): return int(o)
    if isinstance(o,float) and not np.isfinite(o): return None
    return o
json.dump(clean(dict(main=R,breaks=B)),open(f"{D}/results.json","w"),indent=1,default=str)
print("written",len(mem),len(nn))
