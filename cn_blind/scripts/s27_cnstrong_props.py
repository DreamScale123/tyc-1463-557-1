# Who are the CN-strong too-faint stars? Compare with CN-normal too-faint (exploratory, after the main count).
import pandas as pd, numpy as np, json
from scipy.stats import mannwhitneyu, fisher_exact
D="."
mem=pd.read_csv(f"{D}/members.csv"); mem=mem[mem.usable==True]
g=pd.read_csv(f"{D}/work/galex.csv").drop_duplicates("sid")
sb={r["sid"]:(r["objs"][0]["otype"] if r.get("objs") else "none") for r in json.load(open(f"{D}/work/simbad_toofaint.json"))}
mem["simbad"]=mem.sid.map(sb)
gx=json.load(open(f"{D}/work/galex_result.json"))
dr4=pd.read_csv(f"{D}/work/dr4_main.csv"); dr4=dr4[dr4.probable_match].sort_values("angular_distance").drop_duplicates("sid")
mem=mem.merge(dr4[["sid","blended","rv_renormalised_gof","fraction_double_lined","phot_variable_flag","astrometric_primary_flag"]],on="sid",how="left")
mem["dT4"]=mem.teff_4-mem.teff_L
cs=mem[mem.CN_strong_teff]; cn=mem[~mem.CN_strong_teff]
out={}
for c in ["feh_L","mh_4","teff_L","logg_L","snru","depth3","depth4c","dT4","ebpminrp_4","dT_colour","b","fib_sep","dRV","rv_renormalised_gof","z_CN1","z_G4300","z_FALSE","z_CAK","z_Mgb"]:
    a=cs[c].dropna(); b=cn[c].dropna()
    out[c]=dict(med_strong=float(a.median()),med_normal_tf=float(b.median()),mw_p=float(mannwhitneyu(a,b).pvalue) if len(a)>2 and len(b)>2 else None)
    print(f"{c:22s} strong {a.median():9.3f}  other-too-faint {b.median():9.3f}  p={out[c]['mw_p']}")
k1=int((cs.feh_L>-0.2).sum()); n1=len(cs); k2=int((cn.feh_L>-0.2).sum()); n2=len(cn)
out["feh_gt_m0.2"]=dict(strong=f"{k1}/{n1}",other=f"{k2}/{n2}",p=float(fisher_exact([[k1,n1-k1],[k2,n2-k2]])[1]))
print("feh>-0.2:",out["feh_gt_m0.2"])
# CN-strong fraction among too-faint split by LAMOST [Fe/H]
for lo,hi in [(-0.4,-0.3),(-0.3,-0.2),(-0.2,0.6)]:
    s=mem[(mem.feh_L>lo)&(mem.feh_L<=hi)]; print("feh",lo,hi,"CN-strong",int(s.CN_strong_teff.sum()),"of",len(s))
out["simbad_strong"]=cs.simbad.value_counts().to_dict(); out["simbad_other"]=cn.simbad.value_counts().to_dict()
print("simbad strong",out["simbad_strong"],"other",out["simbad_other"])
print(cs[["sid","obsid","teff_L","logg_L","feh_L","mh_4","snru","depth3","depth4c","z_CN3883","z_CN3883_colourmodel","z_CN1","z_G4300","dz_plate","z_rep","dT4","ebpminrp_4","dRV","rv_renormalised_gof","simbad","b"]].round(2).to_string())
json.dump(out,open(f"{D}/work/cnstrong_props.json","w"),indent=1,default=str)
