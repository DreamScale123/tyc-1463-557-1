"""Combine APOGEE slices into one CSV (data/apogee/apogee_all.csv)."""
import sys, glob, numpy as np, pandas as pd
sys.path.insert(0, "gravity_census/scripts")
from viz import read_tsv
W = "gravity_census/data/apogee"
num = ["RAJ2000","DEJ2000","GLON","GLAT","Jmag","e_Jmag","Hmag","e_Hmag","Ksmag","e_Ksmag","Ak","E(B-V)","Nvis","SNR","SNREV","SFlag","HRV","s_HRV","e_HRV",
       "TeffRV","loggRV","Ncomp","plx","e_plx","Gmag","BPmag","RPmag","RV","e_RV","Chi2","AFlag","EFlag","Teff","e_Teff","logg","e_logg","[M/H]","e_[M/H]","[a/M]",
       "Vmicro","Vsini","TeffSp","loggSp","[Fe/H]","e_[Fe/H]","[Mg/Fe]"]
d = pd.concat([read_tsv(f, num) for f in sorted(glob.glob(f"{W}/ap_*.tsv"))], ignore_index=True)
d = d[d.GaiaEDR3.str.isdigit()].copy(); d["source_id"] = d.GaiaEDR3.astype("int64")
d.to_csv(f"{W}/apogee_all.csv", index=False)
print(len(d), d.source_id.nunique())
print(d[["TeffSp","loggSp","logg","Teff","[M/H]","SNR","plx","e_plx","EFlag","AFlag"]].describe().T)
