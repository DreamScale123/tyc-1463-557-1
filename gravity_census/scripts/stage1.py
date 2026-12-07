"""Stage 1 (per survey): quality cuts, logg_L, cell medians, r, delta, sigma_r, gate A, colour ridge and Teff-colour relation.
usage: python3 -I stage1.py apogee|lamost [--gcol logg_cal]
Writes out/<survey>_stage1.json, data/<survey>/<survey>_proc.csv (all quality rows with r, delta, D_colour, dT_colour)."""
import sys, json, numpy as np, pandas as pd
W = "gravity_census"
sys.path.insert(0, f"{W}/scripts")
import census as C
S = sys.argv[1]; GCOL = sys.argv[sys.argv.index("--gcol") + 1] if "--gcol" in sys.argv else "logg_spec"
TAG = S + ("" if GCOL == "logg_spec" else "_" + GCOL)
d = pd.read_csv(f"{W}/data/{S}/{S}_std.csv", low_memory=False)
if GCOL != "logg_spec":
    d["logg_spec"] = d[GCOL]
use_ks = True
if S == "lamost":
    use_ks = d.ks.notna().mean() >= 0.90
    if not use_ks: print("LAMOST: Ks coverage < 90%, using G band")
    NAMED = [1247688175582546688, 817780125554614912, 369906845803082880, 4991372058087030144, 5040370900425205760]
    d = d[(d.teff >= 4000) | d.sid.isin(NAMED)]   # named stars kept whatever their Teff (they fail qual there; labelled)
d = C.prepare(d, S, use_ks=use_ks)
if S == "apogee":
    d["qual"] &= (d.ncomp.fillna(0) <= 1) & (d.vsini.isna() | (d.vsini < 15))
    d["single"] &= ~((d.nvis >= 2) & (d.s_rv > 1.0))
if use_ks:
    d["qual"] &= d.ks.notna()
R = dict(survey=S, gravity_column=GCOL, luminosity_band="Ks" if use_ks else "G", n_rows=int(len(d)), n_stars=int(d.sid.nunique()),
         n_qual_rows=int(d.qual.sum()), n_qual_stars=int(d[d.qual].sid.nunique()))
c, m3, m2 = C.control_medians(d)
R["n_control_dwarfs"] = int(len(c))
R["n_quality_dwarfs_any_astrometry"] = int(d[d.qual & (d.loggL >= 4.10)].sid.nunique())
d = C.apply_cells(d, m3, m2)
c = C.apply_cells(c, m3, m2)
st = C.sigma_table(c)
R["sigma_r"] = st.to_dict("records")
# pairs of repeat spectra (LAMOST) -> random vs systematic split
if S == "lamost":
    q = d[d.qual & d.single & (d.loggL >= 4.10) & d.r.notna()]
    q = q[q.sid.duplicated(keep=False)].sort_values(["sid", "snr"], ascending=[True, False])
    g = q.groupby("sid").head(2)
    a = g.groupby("sid").nth(0).set_index("sid"); b = g.groupby("sid").nth(1).set_index("sid")
    pr = a[["r", "sc", "tr"]].join(b[["r", "sc"]], rsuffix="2")
    pr = pr[pr.sc == pr.sc2]
    rows = []
    for (s_, t_), x in pr.groupby(["sc", "tr"]):
        if len(x) >= 50:
            srand = C.mad((x.r - x.r2).values) / np.sqrt(2)
            sig = st[(st.sc == s_) & (st.tr == t_)].sig
            stot = float(sig.iloc[0]) if len(sig) else np.nan
            rows.append(dict(sc=int(s_), tr=int(t_), n_pairs=len(x), sig_rand=srand, sig_tot=stot, sig_sys=float(np.sqrt(max(0, stot**2 - srand**2)))))
    R["repeat_split"] = rows
# gate A
ga = C.gate_a(d)
R["gate_a"] = ga.to_dict("records")
# within-cell slope of r on delta for controls (diagnostic only)
x = c[c.r.notna() & c.delta.notna() & c.delta.between(-0.3, 0.3)]
R["controls_r_vs_delta_slope"] = float(np.polyfit(x.delta, x.r, 1)[0]) if len(x) > 100 else None
# ridge and Teff-colour
co, srd, Xr = C.ridge_fit(c); d["D_colour"] = d.MG.values - Xr(d) @ co
ct, stc, Xt, nz = C.tcolour_fit(c); d["T_colour"] = Xt(d) @ ct; d["dT_colour"] = d.teff - d.T_colour
R["ridge_scatter_mag"] = float(srd); R["tcolour_scatter_K"] = float(stc); R["tcolour_n"] = int(nz)
R["ridge_coef"] = list(map(float, co)); R["tcolour_coef"] = list(map(float, ct))
# noise floor f3 (controls with |delta| < 0.05, r <= -3 sigma)
sigmap = {(int(r_["sc"]), int(r_["tr"])): r_["sig"] for r_ in R["sigma_r"]}
c["sig"] = [sigmap.get((int(a_), int(b_)), np.nan) for a_, b_ in zip(c.sc, c.tr)]
z = c[c.delta.abs() < 0.05 & c.r.notna() & c.sig.notna()] if False else c[(c.delta.abs() < 0.05) & c.r.notna() & c.sig.notna()]
R["f3_controls"] = float((z.r <= -3 * z.sig).mean()); R["f3_n"] = int(len(z))
R["fp3_controls"] = float((z.r >= 3 * z.sig).mean())
d["sig"] = [sigmap.get((int(a_), int(b_)), np.nan) for a_, b_ in zip(d.sc, d.tr)]
d.to_csv(f"{W}/data/{S}/{TAG}_proc.csv", index=False)
json.dump(R, open(f"{W}/out/{TAG}_stage1.json", "w"), indent=1, default=float)
print(json.dumps({k: v for k, v in R.items() if k not in ("ridge_coef", "tcolour_coef")}, indent=1, default=float))
