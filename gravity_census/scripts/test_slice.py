import sys, time
sys.path.insert(0, "gravity_census/scripts")
from viz import viz_query, read_tsv
t=time.time()
p={"-source":"V/162/dr11sl","-out":"ObsID,uID,GaiaDR3,Gmag,RAJ2000,DEJ2000,MJD,snrg,snri,Teff,e_Teff,logg,e_logg,[Fe/H],e_[Fe/H],RV,e_RV,alpha","-out.max":"unlimited","Teff":"5700..5710","snrg":">20"}
n=viz_query(p,"data/test_slice.tsv")
print(n, time.time()-t)
d=read_tsv("data/test_slice.tsv",["logg","snrg","Gmag"]); print(d.head()); print(d.logg.describe()); print((d.logg>3.8).mean(), (d.GaiaDR3!="").mean())
