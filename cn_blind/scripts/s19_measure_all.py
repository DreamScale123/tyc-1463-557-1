# Build obsid+rv list for everything downloaded and measure (resumable).
import pandas as pd, numpy as np, os, subprocess, sys
D="."
lam=pd.read_pickle(f"{D}/work/lam_all.pkl")[["obsid","rv"]]
parts=[lam]
if os.path.exists(f"{D}/work/sameplate.csv"):
    sp=pd.read_csv(f"{D}/work/sameplate.csv").dropna(subset=["obsid"]); parts.append(sp[["obsid","rv"]])
L=pd.concat(parts).drop_duplicates("obsid"); L["obsid"]=L.obsid.astype(np.int64)
have={int(f[:-5]) for f in os.listdir(f"{D}/raw/spec") if f.endswith(".fits")}
L=L[L.obsid.isin(have)]
L.to_csv(f"{D}/work/meas_list.csv",index=False)
subprocess.run([sys.executable,"-I",f"{D}/scripts/s20_measure.py",f"{D}/work/meas_list.csv",f"{D}/work/meas.csv"],check=True)
