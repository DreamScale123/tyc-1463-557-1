"""POST HOC (10:30 UTC): are the CN-strong stars at normal luminosity (N + N2) the same chemistry as the too-faint members?
Compare index z-values (Mann-Whitney) of normal-luminosity CN-strong stars with the 34 members (F + A). Writes out/normal_strong.json."""
import json, numpy as np, pandas as pd
from scipy import stats
W = "."
st = pd.read_csv(f"{W}/out/stars.csv").set_index("sid")
n2 = pd.read_csv(f"{W}/out/n2_stars.csv").set_index("sid")
cols = ["CN3883_d", "CN3883_z", "CN3883head_z", "CN4216_z", "CH4300_z", "BaII4554_z", "SrII4077_z", "C2_4668_z", "C2_5165_z", "NaD_z", "Mgb_z", "Mg2_z",
        "Fe5270_z", "Fe5335_z", "CaK_z", "HK_z", "Hbeta_z", "teff", "feh"]
Ns = st[(st.set == "N") & st.decidable & st.in_support & st.cn_strong][cols]
N2s = n2[n2.decidable & n2.in_support & n2.cn_strong][cols]
ns = pd.concat([Ns.assign(src="N"), N2s.assign(src="N2")])
mem = st[st.set.isin(["F", "A"]) & st.cn_strong][cols]
# members restricted to the same CN-excess range as the normal-luminosity CN-strong stars (to compare like with like)
lo, hi = ns.CN3883_d.min(), ns.CN3883_d.max(); mem_m = mem[mem.CN3883_d.between(lo, hi)]
out = dict(n_normal_strong=len(ns), n_members=len(mem), n_members_same_CN_range=len(mem_m), CN_range=[float(lo), float(hi)], rows={})
for c in cols:
    a, b, bm = ns[c].dropna(), mem[c].dropna(), mem_m[c].dropna()
    out["rows"][c] = dict(normal_strong_median=float(a.median()), members_median=float(b.median()), members_sameCN_median=float(bm.median()) if len(bm) else None,
                          p_all=float(stats.mannwhitneyu(a, b).pvalue) if len(a) > 2 else None,
                          p_sameCN=float(stats.mannwhitneyu(a, bm).pvalue) if len(a) > 2 and len(bm) > 2 else None)
out["normal_strong_NaD_ge3"] = int((ns.NaD_z >= 3).sum()); out["members_NaD_ge3"] = int((mem.NaD_z >= 3).sum())
out["normal_strong_list"] = ns.reset_index().round(3).to_dict("records")
json.dump(out, open(f"{W}/out/normal_strong.json", "w"), indent=1, default=float)
r = pd.DataFrame(out["rows"]).T; print({k: v for k, v in out.items() if k not in ("rows", "normal_strong_list")}); print(r.round(4).to_string())
