"""POST HOC (09:49 UTC): as stage1_dr4.py, but for stars whose DR4 astrometry is an NSS solution the NSS parallax
(gravcensus la4n_nss_* files, read-only) replaces the gaia_source value (which is empty or a single-star fit).
Writes out/stage1_dr4b.json and out/FA_dr4b.csv."""
import json, numpy as np, pandas as pd
W = "."; G = "WORKDIR/gravcensus/data/gaia"
st = pd.read_csv(f"{W}/out/stars_s2.csv").set_index("sid")
d4 = pd.read_csv(f"{W}/data/dr4_rows.csv").drop_duplicates("source_id").set_index("source_id")
nss = pd.concat([pd.read_csv(f"{G}/la4n_nss_acceleration_astro_F00.csv"), pd.read_csv(f"{G}/la4n_nss_two_body_orbit_F00.csv")]).drop_duplicates("source_id").set_index("source_id")
st = st.join(d4[["astrometry_origin"]], how="left")
st["plx4b"] = nss.parallax.reindex(st.index).fillna(st.plx4)
st["D4"] = st.D_star + 5 * np.log10(st.plx4b / st.Plx)
def wilson(k, n, z=1.96):
    if n == 0: return (np.nan, np.nan)
    p = k / n; den = 1 + z * z / n; c = (p + z * z / (2 * n)) / den; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (max(0, c - h), min(1, c + h))
FA = st[st.set.isin(["F", "A"])]; h = FA[FA.decidable & FA.D4.notna()]; out = {}
for name, a, b in [("D4 < 0.65", -9, 0.65), ("D4 0.65-0.75", 0.65, 0.75), ("D4 >= 0.75", 0.75, 9)]:
    q = h[(h.D4 >= a) & (h.D4 < b)]; k = int(q.cn_strong.sum())
    out[name] = dict(n_decidable=len(q), n_cn_strong=k, frac=k / len(q) if len(q) else None, wilson=wilson(k, len(q)),
                     n_nss=int(q.astrometry_origin.fillna("").str.startswith("nss").sum()),
                     not_strong=q[~q.cn_strong].index.astype(str).tolist() if name == "D4 >= 0.75" else None)
m = FA[(FA.set == "F") & FA.cn_strong]
out["F_members"] = dict(n=len(m), n_with_D4=int(m.D4.notna().sum()), n_D4_ge_0p75=int((m.D4 >= 0.75).sum()), median_dD4=float((m.D4 - m.D_star).median()),
                        origin=m.astrometry_origin.fillna("no DR4 row").value_counts().to_dict())
nm = FA[(FA.set == "F") & ~FA.cn_strong & FA.decidable]
out["F_decidable_nonmembers"] = dict(n=len(nm), n_with_D4=int(nm.D4.notna().sum()), n_D4_ge_0p75=int((nm.D4 >= 0.75).sum()), median_dD4=float((nm.D4 - nm.D_star).median()),
                                     origin=nm.astrometry_origin.fillna("no DR4 row").value_counts().to_dict())
json.dump(out, open(f"{W}/out/stage1_dr4b.json", "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
FA[["set", "cn_strong", "decidable", "CN3883_d", "CN3883_s", "D_star", "D4", "Plx", "plx4b", "astrometry_origin", "teff", "feh", "logg"]].round(4).to_csv(f"{W}/out/FA_dr4b.csv")
