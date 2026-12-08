# figs/look.png: six strongest too-faint spectra (by z, teff choice) vs median of their teff-matched normals, 3800-4400 A.
import pandas as pd, numpy as np, sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from astropy.io import fits
sys.path.insert(0,"./scripts")
from s20_measure import a2v
D="."; C=299792.458
A=pd.read_pickle(f"{D}/work/analysis.pkl"); T=A["tabs"]["teff"]; tf=T["tf"]; comp=T["comp"]
pt=pd.read_csv(f"{D}/work/match_teff.csv")
grid=np.arange(3800,4400,1.0)  # air rest
def load(obsid,rv):
    d=fits.open(f"{D}/raw/spec/{int(obsid)}.fits")[1].data
    w=d["WAVELENGTH"][0]/(1+(0 if not np.isfinite(rv) or rv<-9000 else rv)/C); f=d["FLUX"][0]; iv=d["IVAR"][0]
    wv=a2v(grid); ok=iv>0
    y=np.interp(wv,w[ok],f[ok])
    lo,hi=a2v([3894,3910]); norm=np.median(f[ok&(w>=lo)&(w<hi)])
    return y/norm
top=tf.sort_values("z_CN3883",ascending=False).head(6)
fig,axs=plt.subplots(3,2,figsize=(13,10),sharex=True)
for ax,(_,r) in zip(axs.flat,top.iterrows()):
    cs=comp[comp.sid.isin(pt[pt.tf_sid==r.sid].sid)]
    stack=[load(o,v) for o,v in zip(cs.obsid,cs.rv_L)]
    med=np.nanmedian(stack,axis=0); p16,p84=np.nanpercentile(stack,[16,84],axis=0)
    y=load(r.obsid,r.rv_L)
    ax.fill_between(grid,p16,p84,color="0.8",label=f"16-84% of {len(cs)} matched normals")
    ax.plot(grid,med,color="0.3",lw=1,label="median matched normal")
    ax.plot(grid,y,color="C3",lw=0.9,label="too-faint star")
    for a,b in [(3861,3884)]: ax.axvspan(a,b,color="C0",alpha=0.12)
    ax.axvspan(3894,3910,color="C2",alpha=0.12)
    ax.set_title(f"DR3 {r.sid}  obsid {r.obsid}\nTeff {r.teff_L:.0f} [Fe/H] {r.feh_L:+.2f} snru {r.snru:.0f} depth {r.depth3:.2f}/{r.depth4c:.2f}  z_CN={r.z_CN3883:.1f}",fontsize=8)
    ax.set_ylim(0,2.2)
axs.flat[0].legend(fontsize=7,loc="upper left")
for ax in axs[-1]: ax.set_xlabel("rest wavelength (air, A)")
for ax in axs[:,0]: ax.set_ylabel("flux / median(3894-3910 A)")
fig.suptitle("Six highest-z too-faint stars (CN 3883 band blue shade, continuum green) vs teff-matched normal stars",fontsize=10)
fig.tight_layout(); fig.savefig(f"{D}/figs/look.png",dpi=110)
print("saved")
