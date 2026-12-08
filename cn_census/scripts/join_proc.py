"""Join extra columns (ipd, cs, l, rv_s, rv_err, rv_g, e_rv_g, rv_amp, rv_gof, loggL, ks) from gravcensus lamost_proc.csv for all
sample stars (every row of those stars, to get all LAMOST epochs)."""
import pandas as pd
P = "WORKDIR/gravcensus/data/lamost/lamost_proc.csv"
s = pd.read_csv("data/sample.csv"); sids = set(s.sid)
cols = ["sid", "spec", "mjd", "teff", "logg_spec", "feh", "snr", "ipd", "cs", "l", "rv_s", "rv_err", "rv_g", "e_rv_g", "rv_amp", "rv_gof", "loggL", "ks", "qual", "single", "D_colour", "dT_colour", "plx", "plx_err", "ruwe", "nss", "dup", "b"]
out = [ch[ch.sid.isin(sids)] for ch in pd.read_csv(P, usecols=cols, chunksize=500000)]
d = pd.concat(out); d.to_csv("data/proc_rows.csv", index=False); print(len(d), d.sid.nunique())
