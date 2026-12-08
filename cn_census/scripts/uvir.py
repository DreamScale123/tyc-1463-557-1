"""POST HOC model choice (Stage 2 'GALEX/WISE if time permits'). Residuals of NUV-G, G-W1, W1-W2 at fixed Gaia BP-RP and
LAMOST [Fe/H] (cubic in BP-RP, linear [Fe/H], product), fitted on CN-normal N stars with good photometry; robust sd.
Good photometry: GALEX e_NUV < 0.1 and Nafl == 0 and match < 3"; WISE qph A/B in W1, W2 and ccf '00..' in W1/W2, match < 1.5".
Members (F+A CN-strong) vs CN-normal N vs CN-normal F/A non-members, Mann-Whitney; values for the five lead stars.
A hot (white-dwarf) companion predicts NUV excess (negative NUV-G residual); a cool companion or dust predicts IR excess."""
import json, numpy as np, pandas as pd
from scipy import stats
W = "."
st = pd.read_csv(f"{W}/out/stars_s2.csv").set_index("sid")
gz = pd.read_csv(f"{W}/data/viz_gaia.csv").rename(columns={"Source": "sid"}).drop_duplicates("sid").set_index("sid")
ga = pd.read_csv(f"{W}/data/viz_galex.csv").drop_duplicates("sid").set_index("sid")
wi = pd.read_csv(f"{W}/data/viz_wise.csv").drop_duplicates("sid").set_index("sid")
five = {"T": (1247688175582546688, -0.20), "S1": (817780125554614912, -0.18), "S2": (369906845803082880, -0.25),
        "S3": (4991372058087030144, -0.16), "S4": (5040370900425205760, -0.14)}
d = pd.DataFrame(index=sorted(set(st.index) | {v[0] for v in five.values()}))
d = d.join(st[["set", "cn_strong", "cn_normal", "decidable", "feh", "teff", "CN3883_d"]]).join(gz[["Gmag", "BP-RP"]])
for k, (s, f) in five.items():
    if pd.isna(d.loc[s, "feh"]): d.loc[s, "feh"] = f
num = lambda x: pd.to_numeric(x, errors="coerce")
g_ok = (num(ga.e_NUVmag) < 0.1) & (num(ga.Nafl) == 0) & (num(ga._r) < 3)
d["NUV"] = num(ga.NUVmag).where(g_ok)
q = wi.qph.astype(str); c = wi.ccf.astype(str)
w_ok = q.str[:2].isin(["AA", "AB", "BA", "BB"]) & c.str[:2].eq("00") & (num(wi._r) < 1.5)
d["W1"] = num(wi.W1mag).where(w_ok); d["W2"] = num(wi.W2mag).where(w_ok)
d["NUV_G"] = d.NUV - d.Gmag; d["G_W1"] = d.Gmag - d.W1; d["W1_W2"] = d.W1 - d.W2
def X(df):
    x = df["BP-RP"].values - 0.8; m = df.feh.values
    return np.column_stack([np.ones(len(df)), x, x ** 2, x ** 3, m, x * m])
out = {}
mem = d[d.cn_strong.eq(True) & d.set.isin(["F", "A"])]
for col in ["NUV_G", "G_W1", "W1_W2"]:
    ref = d[(d.set == "N") & d.cn_normal.eq(True)].dropna(subset=[col, "BP-RP", "feh"])
    keep = np.ones(len(ref), bool)
    for _ in range(5):
        cf, *_ = np.linalg.lstsq(X(ref[keep]), ref[col].values[keep], rcond=None)
        r = ref[col].values - X(ref) @ cf; s = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep]))); keep = np.abs(r) < 4 * s
    d[col + "_res"] = np.nan; ok = d[[col, "BP-RP", "feh"]].notna().all(1)
    d.loc[ok, col + "_res"] = d.loc[ok, col].values - X(d[ok]) @ cf
    a = mem[col].dropna().index; mres = d.loc[a, col + "_res"]
    nres = d.loc[ref.index, col + "_res"]
    non = d[d.set.isin(["F", "A"]) & d.cn_normal.eq(True)][col + "_res"].dropna()
    out[col] = dict(n_ref=len(ref), sd_ref=float(s), n_members=len(mres), member_median=float(mres.median()), member_mean=float(mres.mean()),
                    member_se=float(mres.std() / np.sqrt(len(mres))) if len(mres) > 1 else None,
                    p_members_vs_N=float(stats.mannwhitneyu(mres, nres).pvalue) if len(mres) > 2 else None,
                    n_members_beyond_3sd_blue=int((mres < -3 * s).sum()), n_members_beyond_3sd_red=int((mres > 3 * s).sum()),
                    frac_N_beyond_3sd_blue=float((nres < -3 * s).mean()), frac_N_beyond_3sd_red=float((nres > 3 * s).mean()),
                    n_FA_cn_normal=len(non), FA_cn_normal_median=float(non.median()) if len(non) else None,
                    five={k: (None if pd.isna(d.loc[v[0], col + "_res"]) else round(float(d.loc[v[0], col + "_res"]), 3)) for k, v in five.items()})
json.dump(out, open(f"{W}/out/uvir.json", "w"), indent=1); print(json.dumps(out, indent=1))
d.to_csv(f"{W}/out/uvir.csv")
