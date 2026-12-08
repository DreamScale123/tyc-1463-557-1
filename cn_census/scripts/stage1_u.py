"""Stage 1, unclean set U: CN-strong fraction split by the rule that failed (CRITERIA.md)."""
import json, numpy as np, pandas as pd
W = "."
st = pd.read_csv(f"{W}/out/stars.csv").set_index("sid")
s = pd.read_csv(f"{W}/data/sample.csv"); pr = pd.read_csv(f"{W}/data/proc_rows.csv")
U = s[s.set == "U"].set_index("spec")
x = pr.set_index("spec").loc[U.index.intersection(pr.spec)]
U = U.join(x[["ipd", "cs"]], how="left")
rules = {"plx_over_err<20": U.plx / U.plx_err < 20, "|b|<10": U.b.abs() < 10, "duplicated": U.dup.astype(bool),
         "|C*|>=3sig": U.cs.abs() >= 3, "ruwe>=1.2": U.ruwe >= 1.2, "ipd>2": U.ipd > 2, "nss!=0": U.nss != 0, "|dT_colour|>=150": U.dT_colour.abs() >= 150}
R = pd.DataFrame(rules); R["sid"] = U.sid.values; R = R.set_index("sid")
R["n_fail"] = R.sum(1); R["other"] = R.n_fail == 0
J = R.join(st[["decidable", "cn_strong", "cn_normal", "CN3883_d", "CN3883_s", "D_star", "teff", "feh", "in_support"]], how="inner")
def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0, c - h), min(1, c + h))
out = {}
Jd = J[J.decidable]
out["all"] = dict(n=len(J), n_decidable=len(Jd), n_cn_strong=int(Jd.cn_strong.sum()), frac=float(Jd.cn_strong.mean()), wilson=wilson(int(Jd.cn_strong.sum()), len(Jd)),
                  median_D=float(J.D_star.median()))
for r in list(rules) + ["other"]:
    q = Jd[Jd[r]]; q1 = q[q.n_fail == 1] if r != "other" else q
    out[r] = dict(n_decidable_failing=len(q), n_cn_strong=int(q.cn_strong.sum()), frac=float(q.cn_strong.mean()) if len(q) else None, wilson=wilson(int(q.cn_strong.sum()), len(q)),
                  n_only_this_rule=len(q1), n_cn_strong_only_this_rule=int(q1.cn_strong.sum()), median_D=float(q.D_star.median()) if len(q) else None)
# D dependence inside U
for a, b in [(0.75, 1.0), (1.0, 1.5), (1.5, 99)]:
    q = Jd[(Jd.D_star >= a) & (Jd.D_star < b)]
    out[f"D_{a}_{b}"] = dict(n=len(q), n_cn_strong=int(q.cn_strong.sum()), frac=float(q.cn_strong.mean()) if len(q) else None)
json.dump(out, open(f"{W}/out/stage1_u.json", "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
J.to_csv(f"{W}/out/u_rules.csv")
