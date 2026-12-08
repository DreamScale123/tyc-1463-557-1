# Preliminary sample + ridge on DR3, to choose which stars need Gaia DR4 values.
import pandas as pd, numpy as np
D="."
df=pd.read_pickle(f"{D}/work/stars.pkl")
df["MG3"]=df.G+5*np.log10(df.plx)-10
base=(df.teff.between(4400,6500))&(df.feh>-0.4)&(df.logg_spec>=3.8)&(df.plx/df.plx_err>=10)&(df.ruwe<1.4)&(df.ipd<=2)&(df.nss==0)
s=df[base].copy(); print("base",len(s))
# ridge: iterative clipped median of MG3 in bprp bins of 0.02
bins=np.arange(0.40,1.80,0.02); cen=0.5*(bins[1:]+bins[:-1])
s["bin"]=np.digitize(s.bprp,bins)-1
r=np.full(len(cen),np.nan)
for it in range(8):
    for i in range(len(cen)):
        m=s.MG3[s.bin==i]
        if np.isfinite(r[i]): m=m[(m-r[i]).abs()<0.5]
        if len(m)>=50: r[i]=np.median(m)
print(np.c_[cen,r][::5])
s["depth3"]=s.MG3-np.interp(s.bprp,cen,r)
for lo,hi in [(-1,-.5),(-.5,-.25),(-.25,.25),(.25,.5),(.5,.75),(.75,9)]:
    print(lo,hi,((s.depth3>=lo)&(s.depth3<hi)).sum())
s.to_pickle(f"{D}/work/presel.pkl")
