# figs/cnstrong_normals.png: CN-strong comparison (normal-luminosity) stars vs median of similar normals; figs/depth_z.png.
import pandas as pd, numpy as np, sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0,"./scripts")
D="."
exec(open(f"{D}/scripts/s23_figure.py").read().split("top=tf.sort_values")[0])
cs=comp[comp.z_CN3883>4].sort_values("z_CN3883",ascending=False).head(8)
if len(cs):
    fig,axs=plt.subplots(int(np.ceil(len(cs)/2)),2,figsize=(13,2.8*np.ceil(len(cs)/2)),sharex=True,squeeze=False)
    for ax,(_,r) in zip(axs.flat,cs.iterrows()):
        ref=comp[(abs(comp.teff_L-r.teff_L)<100)&(abs(comp.feh_L-r.feh_L)<0.1)&(comp.z_CN3883.abs()<2)].head(30)
        stack=[load(o,v) for o,v in zip(ref.obsid,ref.rv_L)]
        ax.plot(grid,np.nanmedian(stack,axis=0),color="0.3",lw=1); ax.plot(grid,load(r.obsid,r.rv_L),color="C1",lw=0.9)
        ax.axvspan(3861,3884,color="C0",alpha=0.12); ax.axvspan(3894,3910,color="C2",alpha=0.12); ax.set_ylim(0,2.2)
        ax.set_title(f"normal {r.sid} T{r.teff_L:.0f} logg{r.logg_L:.2f} [Fe/H]{r.feh_L:+.2f} snru{r.snru:.0f} {r.subclass} z={r.z_CN3883:.1f}",fontsize=8)
    fig.tight_layout(); fig.savefig(f"{D}/figs/cnstrong_normals.png",dpi=100)
A=pd.read_pickle(f"{D}/work/analysis.pkl"); m=A["tabs"]["teff"]["m"]
dose=pd.read_csv(f"{D}/work/dose_sample.csv"); dd=m[m.sid.isin(dose.sid)&m.usable]
fig,ax=plt.subplots(figsize=(7,4.5))
ax.scatter(dd.depth3,dd.z_CN3883,s=4,color="0.5",label="dose-bin stars")
ax.scatter(tf.depth3,tf.z_CN3883,s=10,color="C3",label="too-faint (DR3+DR4)")
ax.axhline(4,color="k",ls=":"); ax.set_xlabel("depth below ridge, DR3 (mag; + = fainter)"); ax.set_ylabel("z(CN3883), teff model"); ax.legend(fontsize=8)
fig.tight_layout(); fig.savefig(f"{D}/figs/depth_z.png",dpi=100); print("ok")
