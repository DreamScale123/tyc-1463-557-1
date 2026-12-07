"""Stage 4 (per survey): injection-recovery and rate limits (rules in CRITERIA.md). usage: python3 -I stage4.py apogee|lamost [--gcol logg_cal]"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import chi2
W = "gravity_census"
sys.path.insert(0, f"{W}/scripts")
import census as C
S = sys.argv[1]; GCOL = sys.argv[sys.argv.index("--gcol") + 1] if "--gcol" in sys.argv else "logg_spec"
TAG = S + ("" if GCOL == "logg_spec" else "_" + GCOL)
R1 = json.load(open(f"{W}/out/{TAG}_stage1.json")); R2 = json.load(open(f"{W}/out/{TAG}_stage2.json")); R3 = json.load(open(f"{W}/out/{TAG}_stage3.json"))
bB = R2["gateB_slope"]["slope"]; powered = set(R3["powered_ranges"])
st = pd.read_csv(f"{W}/out/{TAG}_stars.csv", low_memory=False)
base = st[st.qual & st.astro3_ok & (st.feh >= -0.30) & st.tr.isin(powered) & st.r.notna() & st.sig_star.notna()]
pool = base[(base.delta.abs() < 0.10) & (base.dT_colour.abs() <= 150)]
inj = pool.sample(min(20000, len(pool)), random_state=7)
def classify(r, s, dl, sa):
    pc = -(1 - sa) * dl; plm = bB * dl; mid = (pc + plm) / 2
    lm = (r <= mid) & (r <= pc - 3 * s)
    cp = (np.abs(r - pc) <= 2 * s) & (r >= plm + 2 * s)
    return lm, cp
R = dict(survey=S, gravity_column=GCOL, n_injected=int(len(inj)), rows=[])
sa = inj.sAc.values
for f in (0.7, 0.5, 0.3):
    D = -np.log10(f)
    dl = inj.delta.values + D; Dc = inj.D_colour.values + 2.5 * D
    sel = (dl >= 0.20) & (Dc >= 0.40) & (np.abs(inj.dT_colour.values) <= 150)
    for kind, r in (("light-missing", inj.r.values - D), ("compact s=s_A", inj.r.values - (1 - sa) * D), ("compact s=1", inj.r.values)):
        lm, cp = classify(r, inj.sig_star.values, dl, sa)
        row = dict(f_light=f, kind=kind, selected=float(sel.mean()), LM_like=float((sel & lm).mean()), compact=float((sel & cp).mean()))
        for s_ in range(4):
            m = inj.sc.values == s_
            if m.sum() >= 50: row[f"LM_like_snr{s_}"] = float((sel & lm)[m].mean()); row[f"compact_snr{s_}"] = float((sel & cp)[m].mean()); row[f"n_snr{s_}"] = int(m.sum())
        for k in sorted(powered):
            m = inj.tr.values == k
            if m.sum() >= 50: row[f"LM_like_tr{k}"] = float((sel & lm)[m].mean())
        R["rows"].append(row)
# limits
dr4pass = R2["dr4_random_controls"]["pass_frac"]
k_lm = sum(1 for t in R3["clean_targets"] if t.get("cls") == "LM-like" and t.get("feh", -9) >= -0.30 and t.get("powered"))
def ul95(k): return 0.5 * chi2.ppf(0.95, 2 * k + 2)
lims = []
groups = {"all powered": base, "Sun-like 5300-6000 K": base[base.teff.between(5300, 6000)], "K dwarfs 4000-5300 K": base[base.teff.between(4000, 5300, inclusive="left")]}
for name, g in groups.items():
    g = g[g.dT_colour.abs() <= 150]
    N = len(g) * dr4pass
    for f in (0.5, 0.3):
        row = next(r for r in R["rows"] if r["f_light"] == f and r["kind"] == "light-missing")
        # recovery for this subgroup
        m = inj.teff.between(g.teff.min(), g.teff.max()).values if len(g) else np.zeros(len(inj), bool)
        D = -np.log10(f); dl = inj.delta.values + D; Dc = inj.D_colour.values + 2.5 * D
        sel = (dl >= 0.20) & (Dc >= 0.40) & (np.abs(inj.dT_colour.values) <= 150)
        lm, _ = classify(inj.r.values - D, inj.sig_star.values, dl, sa)
        rec = float((sel & lm)[m].mean()) if m.sum() else np.nan
        kk = sum(1 for t in R3["clean_targets"] if t.get("cls") == "LM-like" and t.get("feh", -9) >= -0.30 and t.get("powered")
                 and (len(g) and g.teff.min() <= t.get("teff", 0) <= g.teff.max()))
        lims.append(dict(group=name, teff_span=f"{g.teff.min():.0f}-{g.teff.max():.0f}" if len(g) else "", N_searched=float(N), missing_frac=1 - f, recovery=rec, k_LM_like=int(kk),
                         ul95_per_1e5=float(1e5 * ul95(kk) / (N * rec)) if rec and rec > 0 and N > 0 else None))
R["limits"] = lims; R["dr4_pass_frac"] = dr4pass
json.dump(R, open(f"{W}/out/{TAG}_stage4.json", "w"), indent=1, default=float)
print(json.dumps(R, indent=1, default=float))
