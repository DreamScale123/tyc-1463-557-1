"""Stage 1 extension N2 (rules in CRITERIA.md, 09:56 UTC). Frozen N model (out/calib.json), one spectrum per star.
Inputs: data/sample_n2.csv, out/meas_n2.jsonl. Outputs: out/stage1_n2.json, out/n2_stars.csv."""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zmodel as Z, cnmeas
W = "."
s = pd.read_csv(f"{W}/data/sample_n2.csv")
m = pd.DataFrame([json.loads(l) for l in open(f"{W}/out/meas_n2.jsonl")]).drop_duplicates("spec")
if "error" in m: m = m[m.error.isna()]
d = s.merge(m, on="spec", how="inner"); d["snr_m"] = d.snrg.fillna(d.snr)
calib = json.load(open(f"{W}/out/calib.json"))
sp = pd.read_csv(f"{W}/out/spectra_resid.csv"); Nsp = sp[sp.set == "N"]
lo = Nsp[["teff", "feh", "snr_m"]].quantile(0.01); hi = Nsp[["teff", "feh", "snr_m"]].quantile(0.99)
d["in_support"] = d.teff.between(lo.teff, hi.teff) & d.feh.between(lo.feh, hi.feh) & d.snr_m.between(lo.snr_m, hi.snr_m)
for ix in cnmeas.IDX:
    cb = calib[ix]; r = d[ix] - Z.predict(np.array(cb["coef"]), d.teff, d.feh, d.snr_m); sg = np.hypot(cb["s0"], cb["k"] * d[ix + "_e"])
    d[ix + "_d"] = r; d[ix + "_s"] = sg; d[ix + "_z"] = r / sg
d["decidable"] = d.CN3883_s <= 0.05
d["cn_strong"] = (d.CN3883_d >= 0.15) & (d.CN3883_z >= 3)
d["cn_ge025"] = (d.CN3883_d >= 0.25) & (d.CN3883_z >= 3)
def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0.0, c - h), min(1.0, c + h))
q = d[d.decidable & d.in_support]
st = pd.read_csv(f"{W}/out/stars.csv"); N = st[(st.set == "N") & st.decidable & st.in_support]
N_ge025 = int(((N.CN3883_d >= 0.25) & (N.CN3883_z >= 3)).sum())
POOL = 167231   # clean normal-luminosity stars inside the N Teff/[Fe/H] support in bluecheck's pool (counted 09:50 UTC)
out = dict(n_selected=len(s), n_measured=len(d), n_in_support=int(d.in_support.sum()), n_decidable=len(q),
           N2=dict(cn_strong=int(q.cn_strong.sum()), rate=float(q.cn_strong.mean()), wilson=wilson(int(q.cn_strong.sum()), len(q)),
                   ge025=int(q.cn_ge025.sum()), wilson_ge025=wilson(int(q.cn_ge025.sum()), len(q)), n_z3=int((q.CN3883_z >= 3).sum())))
kc = int(q.cn_strong.sum()) + int(N.cn_strong.sum()); nc = len(q) + len(N); k25 = int(q.cn_ge025.sum()) + N_ge025
out["N_plus_N2"] = dict(n=nc, cn_strong=kc, rate=kc / nc, wilson=wilson(kc, nc), ge025=k25, wilson_ge025=wilson(k25, nc),
                        pool_scaled_cn_strong=[POOL * x for x in (kc / nc,) + wilson(kc, nc)],
                        pool_scaled_ge025=[POOL * x for x in (k25 / nc,) + wilson(k25, nc)])
cols = ["sid", "spec", "teff", "feh", "snr_m", "D_star", "G", "CN3883_d", "CN3883_z", "CN3883head_z", "CN4216_z", "CH4300_z", "BaII4554_z", "SrII4077_z",
        "C2_4668_z", "C2_5165_z", "NaD_z", "Mgb_z", "Fe5270_z", "ruwe"]
out["N2_cn_strong_list"] = q[q.cn_strong][cols].round(3).to_dict("records")
json.dump(out, open(f"{W}/out/stage1_n2.json", "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
d.to_csv(f"{W}/out/n2_stars.csv", index=False)
# append the N + N2 row to twoway.csv (idempotent); the pre-registered rows are untouched
tw = pd.read_csv(f"{W}/twoway.csv"); tw = tw[~tw.bin.astype(str).str.startswith("normal N+N2")]
wl = wilson(kc, nc)
row = dict(bin="normal N+N2 |D|<0.3 (extension; N2 random, S/N>=40)", D_lo=-0.3, D_hi=0.3, n_stars=int(len(N) + len(d)), n_decidable=nc, n_cn_strong=kc,
           frac=kc / nc, wilson_lo=wl[0], wilson_hi=wl[1], n_z3_all=np.nan, median_dCN_decidable=float(pd.concat([N.CN3883_d, q.CN3883_d]).median()),
           p90_dCN_decidable=float(pd.concat([N.CN3883_d, q.CN3883_d]).quantile(0.9)), n_cn_normal=int(N.cn_normal.sum() + ((q.CN3883_d < 0.05) & (q.CN3883_s < 0.05)).sum()))
pd.concat([tw, pd.DataFrame([row])], ignore_index=True).to_csv(f"{W}/twoway.csv", index=False)
