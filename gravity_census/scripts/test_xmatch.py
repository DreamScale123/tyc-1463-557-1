import sys, time
sys.path.insert(0, "gravity_census/scripts")
from viz import viz_query, read_tsv
pos=open("cache/pos2000.txt").read()
body="-source=I/355/gaiadr3\n-out.add=_q\n-out=Source,Plx,e_Plx,RUWE,Gmag,BPmag,RPmag\n-c.rs=2\n-out.max=unlimited\n-c=<<====L\n"+pos+"====L\n"
t=time.time(); n=viz_query(None,"cache/xm_test.tsv",body=body,timeout=600); print(n, time.time()-t)
d=read_tsv("cache/xm_test.tsv"); print(d.head()); print(len(d))
