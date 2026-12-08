"""Stage 1 analysis (rules in CRITERIA.md). Inputs: data/sample.csv, out/meas.jsonl (from measure_list.py), data/proc_rows.csv.
Outputs: out/spectra_resid.csv, out/stars.csv, twoway.csv, out/stage1.json"""
import sys, os, json, numpy as np, pandas as pd
from scipy import optimize, stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zmodel as Z, cnmeas
W = "."
s = pd.read_csv(f"{W}/data/sample.csv")
m = pd.DataFrame([json.loads(l) for l in open(f"{W}/out/meas.jsonl")]).drop_duplicates("spec")
m = m[m.get("error").isna()] if "error" in m else m
d = s.merge(m, on="spec", how="inner")
d["snr_m"] = d.snrg.fillna(d.snr)
print("spectra measured", len(d), "of", len(s), "; by set", d.groupby("set").size().to_dict())
IDXS = list(cnmeas.IDX)
N = d[d.set == "N"].copy()
calib = {}
for ix in IDXS:
    g = N[np.isfinite(N[ix]) & np.isfinite(N[ix + "_e"])]
    c = Z.fit(g.teff, g.feh, g.snr_m, g[ix])
    rcv = Z.cv_residuals(g.teff, g.feh, g.snr_m, g[ix])
    s0, k = Z.calib_scatter(rcv, g[ix + "_e"], g.snr_m)
    calib[ix] = dict(coef=list(map(float, c)), s0=float(s0), k=float(k), n=int(len(g)))
    pred = Z.predict(c, d.teff, d.feh, d.snr_m)
    d[ix + "_r"] = d[ix] - pred
    d.loc[g.index, ix + "_r"] = rcv          # out-of-fold for N
    d[ix + "_me"] = k * d[ix + "_e"]          # scaled measurement error
json.dump(calib, open(f"{W}/out/calib.json", "w"), indent=1)
print("CN3883 calibration on N:", {k: calib["CN3883"][k] for k in ("s0", "k", "n")})
# support of N
lo = N[["teff", "feh", "snr_m"]].quantile(0.01); hi = N[["teff", "feh", "snr_m"]].quantile(0.99)
d["in_support"] = ((d.teff >= lo.teff) & (d.teff <= hi.teff) & (d.feh >= lo.feh) & (d.feh <= hi.feh) & (d.snr_m >= lo.snr_m) & (d.snr_m <= hi.snr_m))
d.to_csv(f"{W}/out/spectra_resid.csv", index=False)
# star level
def star(g):
    out = dict(set=g.set.iloc[0], n_spec=len(g), D_star=g.D_star.iloc[0], teff=g.teff.mean(), feh=g.feh.mean(), logg=g.logg_spec.mean(),
               snr=g.snr_m.max(), G=g.G.iloc[0], plx=g.plx.iloc[0], plx_err=g.plx_err.iloc[0], ruwe=g.ruwe.iloc[0], b=g.b.iloc[0],
               ra=g.ra.iloc[0], dec=g.dec.iloc[0], dT=g.dT_colour.mean(), in_support=bool(g.in_support.any()),
               rv_mean=np.nanmean(g.rv) if g.rv.notna().any() else np.nan,
               rv_spread=(np.nanmax(g.rv) - np.nanmin(g.rv)) if g.rv.notna().sum() >= 2 else np.nan,
               specs=";".join(str(int(x)) for x in g.spec))
    for ix in IDXS:
        ok = np.isfinite(g[ix + "_r"]) & np.isfinite(g[ix + "_me"]) & (g[ix + "_me"] > 0)
        if ok.sum() == 0:
            out[ix + "_d"] = np.nan; out[ix + "_s"] = np.nan; out[ix + "_z"] = np.nan; continue
        w = 1 / g.loc[ok, ix + "_me"] ** 2
        dd = np.average(g.loc[ok, ix + "_r"], weights=w); me = w.sum() ** -0.5
        sg = np.hypot(calib[ix]["s0"], me)
        out[ix + "_d"] = dd; out[ix + "_s"] = sg; out[ix + "_z"] = dd / sg
    return pd.Series(out)
st = d.groupby("sid").apply(star)
# a star can be in N and also drawn elsewhere? (sets are disjoint by construction except F/A vs others) -> keep first set
s0cn = calib["CN3883"]["s0"]
thr = 0.05 if s0cn <= 0.045 else s0cn + 0.01
st["decidable"] = st.CN3883_s <= thr
st["cn_strong"] = (st.CN3883_d >= 0.15) & (st.CN3883_z >= 3)
st["cn_normal"] = (st.CN3883_d < 0.05) & (st.CN3883_s < 0.05)
st.to_csv(f"{W}/out/stars.csv")
print("decidable threshold", thr)
def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0, c - h), min(1, c + h))
bins = [("normal |D|<0.3", -0.3, 0.3), ("0.45-0.55", 0.45, 0.55), ("0.55-0.65", 0.55, 0.65), ("0.65-0.70", 0.65, 0.70),
        ("0.70-0.75", 0.70, 0.75), ("0.75-0.85", 0.75, 0.85), ("0.85-1.00", 0.85, 1.00), ("1.00-3.00", 1.00, 3.00)]
clean_sets = ["N", "Cc", "B", "A", "F"]
rows = []
for name, a, b in bins:
    q = st[st.set.isin(clean_sets) & (st.D_star >= a) & (st.D_star < b) & st.in_support]
    dq = q[q.decidable]; k = int(dq.cn_strong.sum()); n = len(dq); lo_, hi_ = wilson(k, n)
    cp = stats.beta.ppf([0.025, 0.975], [k, k + 1], [n - k + 1, n - k]) if n else [np.nan, np.nan]
    rows.append(dict(bin=name, D_lo=a, D_hi=b, n_stars=len(q), n_decidable=n, n_cn_strong=k, frac=k / n if n else np.nan,
                     wilson_lo=lo_, wilson_hi=hi_, cp_lo=float(np.nan_to_num(cp[0])) if k else 0.0, cp_hi=float(cp[1]) if n else np.nan,
                     n_z3_all=int((q.CN3883_z >= 3).sum()), median_dCN_decidable=float(dq.CN3883_d.median()) if n else np.nan,
                     p90_dCN_decidable=float(dq.CN3883_d.quantile(0.9)) if n else np.nan,
                     n_cn_normal=int(q.cn_normal.sum())))
tw = pd.DataFrame(rows); tw.to_csv(f"{W}/twoway.csv", index=False); print(tw.round(3).to_string())
# logistic onset fit on decidable clean stars
q = st[st.set.isin(clean_sets) & st.decidable & st.in_support & ((st.D_star >= 0.45) | (st.D_star.abs() < 0.3))]
x = q.D_star.values; y = q.cn_strong.values.astype(float)
def nll(p, x, y):
    f0, f1, D0, lw = p; f0 = 1 / (1 + np.exp(-f0)); f1 = 1 / (1 + np.exp(-f1)); w = np.exp(lw)
    P = f0 + (f1 - f0) / (1 + np.exp(-(x - D0) / w)); P = np.clip(P, 1e-6, 1 - 1e-6)
    return -np.sum(y * np.log(P) + (1 - y) * np.log(1 - P))
def fitlog(x, y):
    best = None
    for D0 in (0.6, 0.7, 0.75, 0.8, 0.9):
        for lw in (np.log(0.01), np.log(0.05), np.log(0.1)):
            r = optimize.minimize(nll, [-5, 0, D0, lw], args=(x, y), method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-4, fatol=1e-6))
            if best is None or r.fun < best.fun: best = r
    f0, f1, D0, lw = best.x
    return 1 / (1 + np.exp(-f0)), 1 / (1 + np.exp(-f1)), D0, np.exp(lw)
pf = fitlog(x, y); rng = np.random.default_rng(11); bs = []
for _ in range(200):
    i = rng.integers(0, len(x), len(x)); bs.append(fitlog(x[i], y[i]))
bs = np.array(bs)
res = dict(n_fit=int(len(x)), f0=pf[0], f1=pf[1], D0=pf[2], w=pf[3], D0_16_84=list(np.percentile(bs[:, 2], [16, 84])),
           w_16_84=list(np.percentile(bs[:, 3], [16, 84])), f1_16_84=list(np.percentile(bs[:, 1], [16, 84])), f0_16_84=list(np.percentile(bs[:, 0], [16, 84])))
# reverse direction
Nst = st[(st.set == "N") & st.in_support]; Nd = Nst[Nst.decidable]
kN = int(Nd.cn_strong.sum()); res["normal"] = dict(n_decidable=len(Nd), n_cn_strong=kN, rate=kN / len(Nd), wilson=wilson(kN, len(Nd)),
                                                    n_z3_all=int((Nst.CN3883_z >= 3).sum()), n_all=len(Nst))
cols = ["D_star", "teff", "feh", "snr", "G", "CN3883_d", "CN3883_z", "CN3883head_z", "CN4216_z", "CH4300_z", "BaII4554_z", "SrII4077_z", "C2_4668_z", "C2_5165_z", "NaD_z", "ruwe"]
res["normal_cn_strong_list"] = Nst[Nst.cn_strong | (Nst.CN3883_z >= 3)][cols].reset_index().to_dict("records")
json.dump(res, open(f"{W}/out/stage1.json", "w"), indent=1, default=float)
print(json.dumps({k: v for k, v in res.items() if k != "normal_cn_strong_list"}, indent=1, default=float))
print(pd.DataFrame(res["normal_cn_strong_list"]).round(2).to_string())
