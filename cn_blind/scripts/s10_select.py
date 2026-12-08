# Selection: base dwarf sample, ridge line, depth on DR3 and DR4, too-faint list and normal pool. (No spectra used.)
import pandas as pd, numpy as np
D="."
df=pd.read_pickle(f"{D}/work/stars.pkl")
df["MG3"]=df.G+5*np.log10(df.plx)-10
base=(df.teff.between(4400,6500))&(df.feh>-0.4)&(df.logg_spec>=3.8)&(df.bprp.between(0.55,1.40))&(df.plx/df.plx_err>=10)&(df.ruwe<1.4)&(df.ipd<=2)&(df.nss==0)
s=df[base].copy()
bins=np.arange(0.55,1.4001,0.02); cen=0.5*(bins[1:]+bins[:-1]); s["bin"]=np.digitize(s.bprp,bins)-1
r=np.full(len(cen),np.nan)
for it in range(8):
    for i in range(len(cen)):
        m=s.MG3[s.bin==i]
        if np.isfinite(r[i]): m=m[(m-r[i]).abs()<0.5]
        if len(m)>=50: r[i]=np.median(m)
rs=np.convolve(np.pad(r,2,mode="edge"),np.ones(5)/5,mode="valid")  # 5-bin running mean
np.savetxt(f"{D}/work/ridge.txt",np.c_[cen,r,rs],header="bprp MG_median MG_ridge_smoothed",fmt="%.4f")
s["depth3"]=s.MG3-np.interp(s.bprp,cen,rs)
g=pd.read_csv(f"{D}/work/dr4_main.csv")
g=g[g.probable_match].sort_values("angular_distance").drop_duplicates("sid")
nss=set()
for t in ["nss_two_body_orbit","nss_non_linear_spectro","nss_acceleration_astro"]:
    try: nss|=set(pd.read_csv(f"{D}/work/dr4_{t}.csv").sid4)
    except Exception: pass
g["in_nss4"]=g.sid4.isin(nss)
s=s.merge(g.add_suffix("_4").rename(columns={"sid_4":"sid"}),on="sid",how="left")
s["has4"]=s.parallax_4.notna()
s["MG4"]=s.G+5*np.log10(s.parallax_4.where(s.parallax_4>0))-10
s["depth4"]=s.MG4-np.interp(s.bprp,cen,rs)
s["q4"]=s.has4&(s.parallax_4/s.parallax_error_4>=10)&(s.ruwe_4<1.4)&(s.ipd_frac_multi_peak_4<=2)&(s.astrometry_origin_4=="all_source_astrometry")&(~s.in_nss4_4.fillna(False).astype(bool))&(s.unreliable_astrometry_4!=True)&(s.rv_assumed_sb2_4!=True)
s["toofaint"]=(s.depth3>=0.75)&(s.depth4>=0.75)&s.q4
s["normal"]=s.depth3.abs()<0.25
print("base",len(s),"normals",s.normal.sum(),"depth3>=0.75",(s.depth3>=0.75).sum(),"with DR4",(s.has4&(s.depth3>=0.75)).sum(),"DR4 q ok",(s.q4&(s.depth3>=0.75)).sum(),"toofaint",s.toofaint.sum())
rn=s[s.has4&s.normal]; print("random normals with DR4:",len(rn),"median depth4-depth3",np.nanmedian(rn.depth4-rn.depth3),"robust sd",1.4826*np.nanmedian(np.abs(rn.depth4-rn.depth3-np.nanmedian(rn.depth4-rn.depth3))))
tf=s[s.depth3>=0.75]; print("depth3>=0.75: DR4 depth4 quantiles",np.nanpercentile(tf.depth4,[5,25,50,75,95]))
print("why fail q4 among depth3>=0.75:", {"no4":(~tf.has4).sum(),"poe":(tf.parallax_4/tf.parallax_error_4<10).sum(),"ruwe":(tf.ruwe_4>=1.4).sum(),"ipd":(tf.ipd_frac_multi_peak_4>2).sum(),"origin":(tf.astrometry_origin_4!="all_source_astrometry").sum(),"nss":tf.in_nss4_4.fillna(False).astype(bool).sum(),"d4<0.75":(tf.depth4<0.75).sum()})
s.to_pickle(f"{D}/work/sel.pkl")
print(s[s.toofaint][["teff","feh","logg_spec","snr","bprp","depth3","depth4"]].describe().T.to_string())
