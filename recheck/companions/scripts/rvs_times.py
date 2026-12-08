"""RVS transit times: OBMT (from transit_id bits, per data model) -> barycentric TCB via a linear
fit calibrated on the epoch-astrometry transits (which carry both transit_id and obs_time_tcb)."""
import sys, json, numpy as np, pandas as pd
sys.path.insert(0, "recheck/companions/scripts")
from astro import _arr, NS_PER_YR, REF
NM = {1247688175582546688:'T',817780125554614912:'S1',369906845803082880:'S2',4991372058087030144:'S3',5040370900425205760:'S4'}
def obmt(tid): return 204800 * ((np.asarray(tid, dtype=np.int64) >> 17) & 0x000003FFFFFFFFFF)
X, Y = [], []
bary = {}
for sid in NM:
    d = pd.read_csv(f"census/epoch/data/ea_{sid}.csv")
    for _, r in d.iterrows():
        t = _arr(r.obs_time_tcb)
        X.append(obmt(r.transit_id)); Y.append(t[4] if np.isfinite(t[4]) else np.nanmean(t))
    bary[sid] = d[["transit_id", "obs_time_bary_corr"]]
X = np.array(X, float); Y = np.array(Y, float)
p = np.polyfit(X, Y, 1); res = Y - np.polyval(p, X)
p2 = np.polyfit(X, Y, 3); res2 = Y - np.polyval(p2, X)
print("linear fit OBMT->TCB: slope", p[0], "rms resid [s]", res.std()/1e9, "max", np.abs(res).max()/1e9)
print("cubic rms [s]", res2.std()/1e9, "max", np.abs(res2).max()/1e9)
# Barycentric correction for RVS transits: interpolate the star's own astrometric bary corrections
# in time (smooth, annual); error < few s, irrelevant for P >= 0.05 d.
rv = pd.read_csv("dl/gaia/dr4_rvs_transit_description.csv")
out = {}
for sid, nm in NM.items():
    r = rv[rv.source_id == sid].copy()
    valid = np.array([any(_arr(v, bool)) for v in r.is_ccd_valid])
    t_obmt = np.array([np.nanmean(_arr(v)) if np.isfinite(_arr(v)).any() else np.nan for v in r.ccd_obs_times])
    bad = ~np.isfinite(t_obmt)
    t_obmt[bad] = obmt(r.transit_id.values[bad]) + 75.47e9   # transit_id OBMT + median RVS delay
    tcb = np.polyval(p2, t_obmt)
    b = bary[sid]; tb_obmt = obmt(b.transit_id.values).astype(float)
    bcv = b.obs_time_bary_corr.values.astype(float); ok = np.isfinite(bcv)
    o = np.argsort(tb_obmt[ok])
    bc = np.interp(t_obmt, tb_obmt[ok][o], bcv[ok][o])
    tau = (tcb + bc) / NS_PER_YR + 2010.0 - REF
    out[nm] = dict(tau_all=sorted(tau.tolist()), tau_valid=sorted(tau[valid].tolist()), n_all=len(r), n_valid=int(valid.sum()),
                   obmt_vs_ccdtimes_check=float(np.median(np.abs(obmt(r.transit_id.values) - t_obmt))/1e9))
    print(nm, "RVS transits", len(r), "with >=1 valid CCD", int(valid.sum()), "span yr", round(tau.max()-tau.min(),3),
          "| median |OBMT(transit_id) - mean ccd_obs_time| [s]", out[nm]["obmt_vs_ccdtimes_check"])
json.dump(out, open("out/rvs_times.json", "w"))
