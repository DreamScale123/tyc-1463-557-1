"""POST HOC (decided after seeing that CN-normal too-faint stars have large DR3->DR4 parallax changes):
recompute the luminosity offset with Gaia DR4 parallaxes (gravcensus gaiadr4.gaia_source rows) for every measured star that has one,
D4 = D_star + 5 log10(plx_DR4 / plx_DR3), and redo the CN-strong fraction for F and A stars. DR4 astrometry_origin is reported."""
import json, numpy as np, pandas as pd
W = "."
st = pd.read_csv(f"{W}/out/stars_s2.csv").set_index("sid")
d4 = pd.read_csv(f"{W}/data/dr4_rows.csv").drop_duplicates("source_id").set_index("source_id")
st = st.join(d4[["astrometry_origin"]], how="left")
st["dD4"] = 5 * np.log10(st.plx4 / st.Plx); st["D4"] = st.D_star + st.dD4
def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0, c - h), min(1, c + h))
FA = st[st.set.isin(["F", "A"]) & st.decidable]
out = {}
out["F_by_origin"] = FA[FA.set == "F"].groupby(["cn_strong", FA[FA.set == "F"].astrometry_origin.fillna("no DR4 row")]).size().rename("n").reset_index().to_dict("records")
out["A_by_origin"] = FA[FA.set == "A"].groupby(["cn_strong", FA[FA.set == "A"].astrometry_origin.fillna("no DR4 row")]).size().rename("n").reset_index().to_dict("records")
h = FA[FA.plx4.notna()]
for name, a, b in [("D4 0.65-0.75", 0.65, 0.75), ("D4 >= 0.75", 0.75, 9), ("D4 < 0.65", -9, 0.65)]:
    q = h[(h.D4 >= a) & (h.D4 < b)]; k = int(q.cn_strong.sum())
    out[name] = dict(n_decidable=len(q), n_cn_strong=k, frac=k / len(q) if len(q) else None, wilson=wilson(k, len(q)),
                     n_nss=int((q.astrometry_origin.str.startswith("nss")).sum()))
# among F stars with DR4 all_source astrometry only
q = FA[(FA.set == "F") & (FA.astrometry_origin == "all_source_astrometry")]; k = int(q.cn_strong.sum())
out["F_all_source_only"] = dict(n=len(q), n_cn_strong=k, wilson=wilson(k, len(q)))
q2 = q[q.D4 >= 0.75]; k2 = int(q2.cn_strong.sum()); out["F_all_source_D4ge0.75"] = dict(n=len(q2), n_cn_strong=k2, wilson=wilson(k2, len(q2)))
# DR4 NSS rate among N controls for reference (gravcensus fetched DR4 for few N stars, so this is indicative only)
nn = st[(st.set == "N") & st.plx4.notna()]; out["N_with_DR4"] = dict(n=len(nn), n_nss=int(nn.astrometry_origin.str.startswith("nss").sum()))
json.dump(out, open(f"{W}/out/stage1_dr4.json", "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
cols = ["set", "cn_strong", "CN3883_d", "CN3883_s", "D_star", "D4", "dD4", "Plx", "plx4", "dplx_sig", "astrometry_origin", "ruwe", "ruwe4", "G", "logg", "feh"]
st[st.set.isin(["F", "A"])][cols].round(4).to_csv(f"{W}/out/FA_dr4.csv")
