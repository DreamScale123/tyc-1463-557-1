import pandas as pd, numpy as np, sys
SRC="WORKDIR/gravcensus/out/lamost_stars.csv"
COLS=["sid","ra","dec","b","G","BP","RP","bprp","ks","plx","plx_err","ruwe","ipd","nss","feh","teff","logg_spec","snr","n_spec","plx4","plx4_err","ruwe4"]
df=pd.read_csv(SRC,usecols=COLS)
df=df[COLS]
df.to_pickle("./work/stars.pkl")
print(df.shape); print(df.describe().T.to_string())
print(df.isna().sum().to_string())
