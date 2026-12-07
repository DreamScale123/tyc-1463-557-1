import pandas as pd, numpy as np, sys
d=pd.read_csv(sys.argv[1], dtype={"gaiadr3_source_id":str,"sobject_id":str})
print(len(d), d.logg_spec.notna().sum())
d=d[d.logg_spec.notna() & (d.parallax/d.e_parallax>50)].sort_values("snr_px_ccd2",ascending=False).drop_duplicates("gaiadr3_source_id")
print("unique stars",len(d))
d["dl"]=d.logg_spec-d.logg
print("check logg formula: ", np.nanmedian(d.logg-(4.438+np.log10(d.mass)+4*np.log10(d.teff/5772)-np.log10(d.lbol))), np.nanstd(d.logg-(4.438+np.log10(d.mass)+4*np.log10(d.teff/5772)-np.log10(d.lbol))))
dw=d[d.logg>=4.2]; sg=d[(d.logg>=3.8)&(d.logg<4.2)]
print("dwarfs",len(dw),"subgiants",len(sg))
print("overall dwarfs: median d %.3f, robust scatter %.3f"%(dw.dl.median(), 1.4826*(dw.dl-dw.dl.median()).abs().median()))
print("Teff cell | dwarfs: n, med logg, med logg_spec | subgiants: n, med logg, med logg_spec | slope")
for a in range(5000,6200,100):
    x=dw[(dw.teff>=a)&(dw.teff<a+100)&(dw.fe_h.between(-0.3,0.3))]; y=sg[(sg.teff>=a)&(sg.teff<a+100)&(sg.fe_h.between(-0.3,0.3))]
    if len(y)<20: print(a, len(x), "few subgiants", len(y)); continue
    sl=(x.logg_spec.median()-y.logg_spec.median())/(x.logg.median()-y.logg.median())
    print(a, len(x), "%.3f %.3f"%(x.logg.median(), x.logg_spec.median()), "|", len(y), "%.3f %.3f"%(y.logg.median(), y.logg_spec.median()), "| %.2f"%sl)
# within-dwarf slope: regress logg_spec on logg at fixed Teff/[Fe/H]
print("within-cell regression slope of logg_spec on logg (all logg>=3.8), by Teff:")
for a in range(5000,6200,200):
    x=d[(d.teff>=a)&(d.teff<a+200)&(d.fe_h.between(-0.2,0.2))&(d.snr_px_ccd2>=50)]
    b=np.polyfit(x.logg, x.logg_spec, 1); res=x.logg_spec-np.polyval(b,x.logg)
    print(a, len(x), "slope %.2f"%b[0], "scatter %.3f"%(1.4826*np.abs(res-res.median()).median()))
print("scatter of d by S/N band (dwarfs, |[Fe/H]|<0.3):")
for lo,hi in ((30,50),(50,80),(80,1e9)):
    x=dw[(dw.snr_px_ccd2>=lo)&(dw.snr_px_ccd2<hi)]
    print(lo,hi,len(x),"median %.3f scatter %.3f"%(x.dl.median(),1.4826*(x.dl-x.dl.median()).abs().median()))
d.to_csv("data/galah_unique.csv",index=False)
