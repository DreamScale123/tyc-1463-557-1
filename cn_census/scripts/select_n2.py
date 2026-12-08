"""Stage 1 extension N2 (CRITERIA.md, 09:56 UTC): 6,000 random clean normal-luminosity stars inside the N support, S/N_g >= 40."""
import pandas as pd, numpy as np
B = "WORKDIR/agents"; W = f"{B}/cnclass"
p = pd.read_pickle(f"{B}/bluecheck/data/pool.pkl")
p["clean_row"] = p.qual & p.single & (p.feh > -0.4) & (p.dT_colour.abs() < 150)
c = p[p.clean_row].copy(); c = c.join(c.groupby("sid").D_colour.median().rename("D_star"), on="sid")
best = c.sort_values("snr", ascending=False).drop_duplicates("sid")
used = set(pd.read_csv(f"{W}/data/sample.csv").sid)
cand = best[(best.D_star.abs() < 0.3) & best.teff.between(5363, 6330) & best.feh.between(-0.39, 0.33) & (best.snr >= 40) & ~best.sid.isin(used)]
n2 = cand.sample(6000, random_state=np.random.default_rng(20261209).integers(1e9)).copy(); n2["set"] = "N2"
print("candidates", len(cand), "chosen", len(n2), "S/N median", n2.snr.median())
n2.to_csv(f"{W}/data/sample_n2.csv", index=False)
open(f"{W}/data/obsids_n2.txt", "w").write("\n".join(map(str, n2.spec.astype(np.int64))) + "\n")
