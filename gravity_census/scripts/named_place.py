"""Place a named star on the calibrated scale of one survey: r, sigma, delta, P_C, P_LM, and the share of ordinary stars (clean single control dwarfs,
one spectrum per star) whose r is as low or lower / as high or higher, in (a) the same S/N band x Teff range and (b) the same Teff x [Fe/H] cell.
usage: python3 -I named_place.py <survey> <gaia id> [<name>]  -> prints JSON and writes out/<survey>_named_<name>.json"""
import sys, json, numpy as np, pandas as pd
W = "gravity_census"
S, sid = sys.argv[1], int(sys.argv[2]); name = sys.argv[3] if len(sys.argv) > 3 else str(sid)
R1 = json.load(open(f"{W}/out/{S}_stage1.json")); R2 = json.load(open(f"{W}/out/{S}_stage2.json"))
sA = {g["tr"]: g["s"] for g in R1["gate_a"]}; bB = R2["gateB_slope"]["slope"]; bBe = R2["gateB_slope"]["err"]
sig = {(int(r["sc"]), int(r["tr"])): r["sig"] for r in R1["sigma_r"]}
rs = {(int(r["sc"]), int(r["tr"])): r for r in R1.get("repeat_split", [])}
d = pd.read_csv(f"{W}/data/{S}/{S}_proc.csv", low_memory=False)
x = d[d.sid == sid]
c = d[d.qual & d.single & (d.loggL >= 4.10) & d.r.notna()].sort_values("snr", ascending=False).drop_duplicates("sid")
c = c[c.sid != sid]
out = dict(survey=S, name=name, gaia_dr3=sid, b_B=bB, b_B_err=bBe, spectra=[])
for row in x.itertuples():
    tr, sc = int(row.tr), int(row.sc)
    s_tot = sig.get((sc, tr), np.nan)
    sa = sA.get(tr, np.nan); sac = min(max(sa, 0), 1) if np.isfinite(sa) else np.nan
    rec = dict(spec=str(row.spec), snr=float(row.snr), teff=float(row.teff), logg_spec=float(row.logg_spec), feh=float(row.feh), loggL=float(row.loggL),
               qual=bool(row.qual), single_DR3=bool(row.single), r=float(row.r), sigma_r=float(s_tot), delta=float(row.delta),
               s_A=float(sa) if np.isfinite(sa) else None, P_C=float(-(1 - sac) * row.delta) if np.isfinite(sac) else None, P_LM=float(bB * row.delta),
               D_colour=float(row.D_colour), dT_colour=float(row.dT_colour), plx=float(row.plx), plx_err=float(row.plx_err), ruwe=float(row.ruwe))
    if (sc, tr) in rs: rec["sigma_rand"] = rs[(sc, tr)]["sig_rand"]; rec["sigma_sys"] = rs[(sc, tr)]["sig_sys"]
    for lab, m in (("same S/N band x Teff range", (c.sc == sc) & (c.tr == tr)), ("same Teff x [Fe/H] cell", (c.tc == row.tc) & (c.mc == row.mc))):
        z = c[m].r.values
        if len(z):
            rec[f"controls_{lab}"] = dict(n=int(len(z)), frac_r_le=float(np.mean(z <= row.r)), frac_r_ge=float(np.mean(z >= row.r)),
                                          frac_delta_ge=float(np.mean(c[m].delta.values >= row.delta)), median_r=float(np.median(z)))
    rec["z_vs_P_C"] = (rec["r"] - rec["P_C"]) / s_tot if rec["P_C"] is not None else None
    rec["z_vs_P_LM"] = (rec["r"] - rec["P_LM"]) / s_tot
    out["spectra"].append(rec)
json.dump(out, open(f"{W}/out/{S}_named_{name}.json", "w"), indent=1, default=float)
print(json.dumps(out, indent=1, default=float))
