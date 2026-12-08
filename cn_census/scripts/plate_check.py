"""Stage 3(f) plate control: same-plate/spectrograph/night pool stars of every F spectrum, measured against the N model."""
import sys, os, json, subprocess, numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zmodel as Z
W = "."
pc = pd.read_csv(f"{W}/data/plate_ctrl.csv")
subprocess.run(["python3", "-I", f"{W}/scripts/measure_list.py", f"{W}/data/obsids_plate.txt", f"{W}/out/meas_plate.jsonl"], check=True)
m = pd.DataFrame([json.loads(l) for l in open(f"{W}/out/meas_plate.jsonl")]).drop_duplicates("spec")
d = pc.merge(m, on="spec"); d["snr_m"] = d.snrg.fillna(d.snr)
cal = json.load(open(f"{W}/out/calib.json"))["CN3883"]; cf = np.array(cal["coef"])
d["res"] = d.CN3883 - Z.predict(cf, d.teff, d.feh, d.snr_m); d["sig"] = np.hypot(cal["s0"], cal["k"] * d.CN3883_e)
d["strong"] = (d.res >= 0.15) & (d.res / d.sig >= 3)
st = pd.read_csv(f"{W}/out/stars.csv").set_index("sid")
sp = pd.read_csv(f"{W}/out/spectra_resid.csv").set_index("spec")
g = d.groupby("target_spec").agg(n_ctrl=("res", "size"), ctrl_median=("res", "median"), ctrl_n_strong=("strong", "sum"))
g["target_res"] = sp.reindex(g.index).CN3883_r.values
g["target_sid"] = sp.reindex(g.index).sid.values
g["target_member"] = st.reindex(g.target_sid).cn_strong.values
g["planid"] = sp.reindex(g.index).planid_x.values
mem = g[g.target_member == True]; non = g[g.target_member == False]
rho = stats.spearmanr(mem.target_res, mem.ctrl_median)
out = dict(n_ctrl_spectra=len(d), member_spectra=len(mem), member_plates=int(mem.planid.nunique()),
           ctrl_of_members=dict(n=int(mem.n_ctrl.sum()), median_res=float(d[d.target_spec.isin(mem.index)].res.median()),
                                frac_strong=float(d[d.target_spec.isin(mem.index)].strong.mean()), n_strong=int(d[d.target_spec.isin(mem.index)].strong.sum())),
           ctrl_of_nonmembers=dict(n=int(non.n_ctrl.sum()), median_res=float(d[d.target_spec.isin(non.index)].res.median()),
                                   frac_strong=float(d[d.target_spec.isin(non.index)].strong.mean())),
           spearman_member_vs_plate=dict(rho=float(rho.statistic), p=float(rho.pvalue)),
           members_per_plate_max=int(mem.groupby("planid").size().max()))
json.dump(out, open(f"{W}/out/plate_check.json", "w"), indent=1); print(json.dumps(out, indent=1))
g.to_csv(f"{W}/out/plate_check.csv"); print(g.round(3).to_string())
