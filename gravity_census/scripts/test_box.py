import sys, time
sys.path.insert(0, "gravity_census/scripts")
from viz import viz_query, read_tsv
t=time.time()
p={"-source":"I/355/gaiadr3","-out":"Source,Plx,e_Plx,RUWE,Gmag,BPmag,RPmag","-out.max":"unlimited","-c":"150.0 +30.0","-c.bd":"5x5","Gmag":"<15.5","Plx":">0.6"}
n=viz_query(p,"cache/box_test.tsv",timeout=600); print(n, time.time()-t)
