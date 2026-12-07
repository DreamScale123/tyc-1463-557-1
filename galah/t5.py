import numpy as np, pandas as pd, json
co=np.array(json.load(open("data/ridge_co.json"))["co"])
def design(x, m): return np.vstack([np.ones_like(x), x, x**2, x**3, x**4, x**5, m, m**2]).T
def ridge(c, mh): return design(np.asarray(c,float)-0.82, np.asarray(mh,float)) @ co
f=pd.read_csv("data/galah_faint_all.csv", dtype={"gaiadr3_source_id":str,"sobject_id":str})
f["MG"]=f.phot_g_mean_mag+5*np.log10(f.parallax)-10
f["D_solar"]=f.MG-ridge(f.bp_rp, np.zeros(len(f)))
f["D_met"]=f.MG-ridge(f.bp_rp, np.clip(f.fe_h.fillna(0)+0.25,-1.5,0.75))
print("spectra",len(f),"stars",f.gaiadr3_source_id.nunique())
print("D_solar>=0.8:",(f.D_solar>=0.8).sum(), " with fe_h>=-0.4:",((f.D_solar>=0.8)&(f.fe_h>=-0.4)).sum(), " fe_h null:",((f.D_solar>=0.8)&f.fe_h.isna()).sum())
print("fe_h distribution for D_solar>=0.8:", np.round(np.nanpercentile(f[f.D_solar>=0.8].fe_h,[10,25,50,75,90]),2))
t=f[(f.D_solar>=0.7)&((f.fe_h>=-0.45)|f.fe_h.isna())].sort_values("D_solar",ascending=False)
pd.set_option("display.width",280)
cols=["gaiadr3_source_id","ra","dec","phot_g_mean_mag","bp_rp","ebv","parallax","ruwe","MG","D_solar","D_met","teff","fe_h","flag_fe_h","logg","logg_spec","snr_px_ccd2","flag_sp","flag_red","rv_comp_nr","rv_comp_1","rv_gaia_dr3","vsini"]
print(t[cols].round(3).to_string())
t.to_csv("data/t5_faint_nearsolar.csv",index=False)
