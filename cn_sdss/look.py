import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from astropy.io import fits
D="WORKDIR/dl_cnsdss"; C=299792.458
m=pd.read_csv("meas.csv"); MEM=2684259515376887808
def vac2air(w):
    s2=(1e4/w)**2; return w/(1+0.0000834254+0.02406147/(130-s2)+0.00015998/(38.9-s2))
grid=np.arange(3830,4330,1.0)
def spec(r):
    with fits.open(f"{D}/spec-{int(r.plate):04d}-{int(r.mjd)}-{int(r.fiber):04d}.fits") as h:
        t=h[1].data; w=vac2air(10**t["loglam"].astype(float))/(1+r.rv/C); f=t["flux"].astype(float); iv=t["ivar"].astype(float)
    ok=iv>0; g=np.interp(grid,w[ok],f[ok]); c=np.median(g[(grid>4040)&(grid<4080)]); return g/c
mem=m[m.specObjID==MEM].iloc[0]
cmp_=m[(m.specObjID!=MEM)&m.teff.between(mem.teff-100,mem.teff+100)&m.feh.between(mem.feh-0.2,mem.feh+0.2)&(m.snr>30)]
S=np.array([spec(r) for r in cmp_.itertuples()]); med=np.median(S,0); lo,hi=np.percentile(S,[5,95],0)
fm=spec(mem)
fig,ax=plt.subplots(2,1,figsize=(11,7))
for a,(x0,x1) in zip(ax,((3830,3960),(4050,4330))):
    k=(grid>=x0)&(grid<=x1)
    a.fill_between(grid[k],lo[k],hi[k],color="#cccccc",label=f"5-95% of {len(S)} similar SEGUE dwarfs")
    a.plot(grid[k],med[k],color="#555555",lw=1.2,label="their median")
    a.plot(grid[k],fm[k],color="#c0392b",lw=1.4,label="member (SDSS plate 2384 fibre 415)")
    a.set_xlim(x0,x1); a.legend(fontsize=8,loc="lower right")
for lo_,hi_ in ((3861,3884),): ax[0].axvspan(lo_,hi_,color="#f5d76e",alpha=0.3)
ax[1].axvspan(4120,4216,color="#f5d76e",alpha=0.3); ax[1].axvspan(4285,4315,color="#aed6f1",alpha=0.3)
ax[0].set_title("normalised at 4040-4080 A; yellow = CN bands, blue = CH")
fig.tight_layout(); fig.savefig("look.png",dpi=90); print(len(S))
