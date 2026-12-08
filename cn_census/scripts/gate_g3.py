"""G3 pipeline check on spectra already on disk (bluecheck's comparison stars + S1 + the 7 E1 stars).
Reference = near-solar normal-luminosity spectra from bluecheck samples (|D_colour| < 0.3, [Fe/H] > -0.4, qual, single).
Pass: S1 z >= 3, >= 6 of 7 E1 stars z >= 3 (star level), and < 2% of 500 random reference stars (out-of-fold) z >= 3."""
import sys, os, json, subprocess, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zmodel as Z
B = "WORKDIR/agents"; W = f"{B}/cnclass"
fr = []
for fn in ("samples.csv", "e1_samples.csv", "e2_samples.csv"):
    d = pd.read_csv(f"{B}/bluecheck/data/{fn}"); fr.append(d)
s = pd.concat(fr).drop_duplicates("obsid")
ref = s[(s.D_colour.abs() < 0.3) & (s.feh > -0.4) & (s.qual == True) & (s.single == True)].copy()
e1 = pd.read_csv(f"{B}/bluecheck/out/e1_results.csv")
tg = pd.concat([pd.DataFrame(dict(gaia=[817780125554614912], obsid=[627414139])), e1[["gaia", "obsid"]]])
ids = sorted(set(ref.obsid.astype(int)) | set(tg.obsid.astype(int)))
open(f"{W}/data/gate_obsids.txt", "w").write("\n".join(map(str, ids)) + "\n")
subprocess.run(["python3", "-I", f"{W}/scripts/measure_list.py", f"{W}/data/gate_obsids.txt", f"{W}/out/gate_meas.jsonl"], check=True)
m = pd.DataFrame([json.loads(l) for l in open(f"{W}/out/gate_meas.jsonl")]).drop_duplicates("spec").set_index("spec")
p = pd.read_pickle(f"{B}/bluecheck/data/pool.pkl").set_index("spec")
def attach(df):
    df = df.join(m, on="obsid", how="inner", rsuffix="_m"); return df
ref = attach(ref); ref = ref[np.isfinite(ref.CN3883) & ref.snrg.notna()]
tg = tg.join(p[["teff", "feh", "logg_spec", "D_colour"]], on="obsid").join(m, on="obsid")
print("reference spectra", len(ref), "targets", len(tg))
res_cv = Z.cv_residuals(ref.teff, ref.feh, ref.snrg, ref.CN3883)
s0, k = Z.calib_scatter(res_cv, ref.CN3883_e, ref.snrg)
c = Z.fit(ref.teff, ref.feh, ref.snrg, ref.CN3883)
ref["res"] = res_cv; ref["z"] = res_cv / np.sqrt(s0 ** 2 + (k * ref.CN3883_e) ** 2)
tg["res"] = tg.CN3883 - Z.predict(c, tg.teff, tg.feh, tg.snrg); tg["sig"] = np.sqrt(s0 ** 2 + (k * tg.CN3883_e) ** 2); tg["z"] = tg.res / tg.sig
print(f"scatter model s0={s0:.3f} k={k:.2f}")
print(tg[["gaia", "obsid", "teff", "feh", "snrg", "D_colour", "CN3883", "res", "sig", "z"]].round(3).to_string())
# star level for E1 (inverse-variance mean over epochs)
g = tg.groupby("gaia").apply(lambda d: pd.Series(dict(res=np.average(d.res, weights=d.sig ** -2), sig=(d.sig ** -2).sum() ** -0.5)))
g["z"] = g.res / g.sig
rng = np.random.default_rng(500)
ref1 = ref.sort_values("snrg", ascending=False).drop_duplicates("sid")
r500 = ref1.sample(min(500, len(ref1)), random_state=7)
out = dict(n_ref_spectra=len(ref), n_ref_stars=int(ref.sid.nunique()), s0=float(s0), k=float(k),
           S1_z=float(g.loc[817780125554614912, "z"]), S1_res=float(g.loc[817780125554614912, "res"]),
           E1_z={str(i): float(g.loc[i, "z"]) for i in g.index if i != 817780125554614912},
           E1_res={str(i): float(g.loc[i, "res"]) for i in g.index if i != 817780125554614912},
           n_E1_ge3=int((g.drop(817780125554614912).z >= 3).sum()),
           n_500=len(r500), n_500_ge3=int((r500.z >= 3).sum()), rate_500_ge3=float((r500.z >= 3).mean()),
           rate_all_ref_ge3=float((ref.z >= 3).mean()), max_ref_z=float(ref.z.max()),
           rsd_z_ref=float(Z.rsd(ref.z)))
out["pass"] = bool(out["S1_z"] >= 3 and out["n_E1_ge3"] >= 6 and out["rate_500_ge3"] < 0.02)
json.dump(out, open(f"{W}/out/gate_g3.json", "w"), indent=1); print(json.dumps(out, indent=1))
ref[["sid", "obsid", "teff", "feh", "snrg", "D_colour", "CN3883", "CN3883_e", "res", "z"]].to_csv(f"{W}/out/gate_ref.csv", index=False)
