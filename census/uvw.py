# Do the TYC-like stars share a space motion? UVW for the nine candidates, and how often random census stars are as close in velocity.
import numpy as np, pandas as pd, glob
c9=pd.read_csv("candidates9.csv",dtype={"source_id":str})
parts=[pd.read_csv(f,dtype={"source_id":str},usecols=["source_id","ra","dec","parallax","pmra","pmdec","radial_velocity","bp_rp","phot_g_mean_mag"]) for f in glob.glob("part_*.csv")+glob.glob("chunk_*.csv")]
d=pd.concat(parts,ignore_index=True).drop_duplicates("source_id")
d=d[d.radial_velocity.notna()&(d.parallax>3)]
def uvw(ra,dec,plx,pmra,pmdec,rv):
    ra=np.radians(ra); dec=np.radians(dec); k=4.74047
    # equatorial -> galactic rotation matrix (J2000)
    T=np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]])
    ca,sa,cd,sd=np.cos(ra),np.sin(ra),np.cos(dec),np.sin(dec)
    vra=k*pmra/plx; vde=k*pmdec/plx
    vx=rv*cd*ca - vra*sa - vde*sd*ca; vy=rv*cd*sa + vra*ca - vde*sd*sa; vz=rv*sd + vde*cd
    v=np.vstack([vx,vy,vz]); g=T@v
    return g[0],g[1],g[2]
d["U"],d["V"],d["W"]=uvw(d.ra.values,d.dec.values,d.parallax.values,d.pmra.values,d.pmdec.values,d.radial_velocity.values)
t=d[d.source_id.isin(c9.source_id)].merge(c9[["source_id"]],on="source_id")
print(len(d),"census stars with RV;",len(t),"of 9 candidates found")
order=list(c9.source_id); t=t.set_index("source_id").loc[[i for i in order if i in set(t.source_id)]]
print(t[["ra","dec","parallax","radial_velocity","U","V","W"]].round(1).to_string())
X=t[["U","V","W"]].values; n=len(X)
dd=np.array([np.linalg.norm(X[i]-X[j]) for i in range(n) for j in range(i+1,n)])
pairs=[(order_i,order_j) for order_i in range(n) for order_j in range(order_i+1,n)]
print("pairwise velocity differences (km/s): min %.1f, median %.1f"%(dd.min(),np.median(dd)))
k=np.argsort(dd)[:4]
for q in k: print("  closest:",t.index[pairs[q][0]][-6:],t.index[pairs[q][1]][-6:],"%.1f km/s"%dd[q])
# null: random sets of n census stars with similar tangential speed selection (vtan<60) 
vt=4.74047*np.hypot(d.pmra,d.pmdec)/d.parallax; pool=d[vt<60][["U","V","W"]].values
rng=np.random.default_rng(1); mins=[]; meds=[]; disp=[]
for _ in range(20000):
    Y=pool[rng.choice(len(pool),n,replace=False)]
    q=np.linalg.norm(Y[:,None,:]-Y[None,:,:],axis=2)[np.triu_indices(n,1)]
    mins.append(q.min()); meds.append(np.median(q))
mins=np.array(mins); meds=np.array(meds)
print("random sets of %d slow census stars: P(min pair <= observed) = %.3f ; P(median pair <= observed) = %.3f"%(n,(mins<=dd.min()).mean(),(meds<=np.median(dd)).mean()))
print("candidate mean UVW:",np.round(X.mean(0),1),"dispersion:",np.round(X.std(0,ddof=1),1)," pool mean:",np.round(pool.mean(0),1),"dispersion:",np.round(pool.std(0),1))
# five solid only
solid=["1247688175582546688","817780125554614912","369906845803082880","4991372058087030144","5040370900425205760"]
S=t.loc[[i for i in solid if i in t.index]][["U","V","W"]].values; m=len(S)
qs=np.linalg.norm(S[:,None,:]-S[None,:,:],axis=2)[np.triu_indices(m,1)]
mins=[]; 
for _ in range(20000):
    Y=pool[rng.choice(len(pool),m,replace=False)]; mins.append(np.linalg.norm(Y[:,None,:]-Y[None,:,:],axis=2)[np.triu_indices(m,1)].min())
print("five solid (%d found): min pair %.1f, median %.1f km/s; P(min <= observed | random) = %.3f"%(m,qs.min(),np.median(qs),(np.array(mins)<=qs.min()).mean()))
