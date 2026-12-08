# Final selection with LAMOST DR10 rows: chosen spectrum per star (max snru), cuts of CRITERIA section 2-3.
import pandas as pd, numpy as np, glob
D="."
C4=-0.031
s=pd.read_pickle(f"{D}/work/sel.pkl")
s["depth4c"]=s.MG4-(np.interp(s.bprp,*np.loadtxt(f"{D}/work/ridge.txt",usecols=(0,2)).T)+C4)
L=[]
for f in ["lam_below","lam_normal","lam_above"]:
    try: L.append(pd.read_csv(f"{D}/work/{f}.csv"))
    except Exception as e: print("missing",f)
lam=pd.concat(L).drop_duplicates("obsid")
lam=lam[lam["class"]=="STAR"]
lam=lam.sort_values("snru",ascending=False)
best=lam.drop_duplicates("gaia_source_id").rename(columns={"gaia_source_id":"sid","teff":"teff_L","logg":"logg_L","feh":"feh_L","rv":"rv_L","teff_err":"teff_err_L","logg_err":"logg_err_L","feh_err":"feh_err_L","rv_err":"rv_err_L"})
nsp=lam.groupby("gaia_source_id").size().rename("n_lam")
best=best.merge(nsp,left_on="sid",right_index=True)
m=s.merge(best,on="sid",how="inner",suffixes=("","_L"))
cut=(m.teff_L.between(4400,6500))&(m.feh_L>-0.4)&(m.logg_L>=3.8)&(m.snru>=10)&(m.snrg>=30)
m["cuts"]=cut
m["toofaint"]=(m.depth3>=0.75)&(m.depth4c>=0.75)&m.q4
m["toofaint_noc4"]=(m.depth3>=0.75)&(m.depth4>=0.75)&m.q4
print("stars with LAMOST rows",len(m))
print("too-faint (before spectral cuts)",m.toofaint.sum()," after cuts",(m.toofaint&cut).sum(),"| without c4:",(m.toofaint_noc4&cut).sum())
print("normals after cuts",(m.normal&cut).sum())
m.to_pickle(f"{D}/work/final.pkl")
# obsid list of too-faint chosen + repeats (snru>=5)
tf=m[m.toofaint&cut]
rep=lam[lam.gaia_source_id.isin(tf.sid)&(lam.snru>=5)]
print("too-faint spectra incl repeats",len(rep), "stars with >=2 spectra snru>=5", (rep.groupby('gaia_source_id').size()>=2).sum())
rep.obsid.to_csv(f"{D}/work/dl_toofaint.txt",index=False,header=False)
lam.to_pickle(f"{D}/work/lam_all.pkl")
