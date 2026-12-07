import numpy as np, pandas as pd, json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm, LinearSegmentedColormap
C="./census"
d=pd.read_csv(f"{C}/sample_clean_mh.csv",usecols=["bp_rp","MG","clean"])
d=d[d.clean&d.bp_rp.between(0.64,0.92)&d.MG.between(2.4,6.6)]
co=np.array(json.load(open("./galah/data/ridge_co.json"))["co"])
def ridge(c): x=np.asarray(c,float)-0.82; m=np.zeros_like(x); return np.vstack([np.ones_like(x),x,x**2,x**3,x**4,x**5,m,m**2]).T@co
stars=[("TYC 1463-557-1",0.812,5.62,(-2,-17),"center"),("S1",0.768,5.38,(-7,0),"right"),("S2",0.838,5.70,(7,-7),"left"),("S3",0.827,5.53,(6,7),"left"),("S4",0.782,5.50,(0,-10),"center")]
ink="#1f2933"; mute="#6b7785"
cmap=LinearSegmentedColormap.from_list("g",["#eef2f6","#c3ccd6","#8794a3","#4a5665"])
fig,ax=plt.subplots(figsize=(3.35,3.05),dpi=300)
hb=ax.hexbin(d.bp_rp,d.MG,gridsize=(70,60),cmap=cmap,norm=LogNorm(vmin=1,vmax=400),mincnt=1,linewidths=0)
cx=np.linspace(0.65,0.91,100)
ax.plot(cx,ridge(cx),color=ink,lw=1.0); ax.plot(cx,ridge(cx)+1.0,color=ink,lw=0.8,ls=(0,(3,3)))
ax.annotate("typical star",(0.668,float(ridge([0.668])[0])),xytext=(0.652,2.72),fontsize=6.3,color=mute,ha="left",arrowprops=dict(arrowstyle="-",color=mute,lw=0.5))
ax.annotate("1 mag fainter",(0.70,float(ridge([0.70])[0])+1.0),xytext=(0.652,5.65),fontsize=6.3,color=mute,ha="left",arrowprops=dict(arrowstyle="-",color=mute,lw=0.5))
for n,c,m,off,ha in stars:
    ax.plot([c],[m],marker="o",ms=5.2,mfc="#c2410c",mec="white",mew=0.9,ls="none",zorder=5)
    ax.annotate(n,(c,m),xytext=off,textcoords="offset points",fontsize=6.6,color=ink,ha=ha,va="center",zorder=6)
ax.set_xlim(0.645,0.915); ax.set_ylim(6.5,2.5)
ax.set_xlabel("Gaia colour BP − RP (mag)",fontsize=7,color=ink); ax.set_ylabel("Absolute magnitude $M_G$",fontsize=7,color=ink)
ax.tick_params(labelsize=6.5,colors=mute,length=2.5,width=0.5)
for s in ax.spines.values(): s.set_color("#b8c1cc"); s.set_linewidth(0.6)
ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
fig.tight_layout(pad=0.4); fig.savefig("cmd.png"); print(len(d))
