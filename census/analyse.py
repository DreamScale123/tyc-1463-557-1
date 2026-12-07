# All-Gaia census of TYC 1463-557-1-like stars (rules in CRITERIA.md, written before the data were opened).
import glob, json, math, sys
import numpy as np, pandas as pd
from scipy import stats
D = "./census"
fs = sorted(glob.glob(f"{D}/chunk_*.csv")) + sorted(glob.glob(f"{D}/part_*.csv"))
d = pd.concat([pd.read_csv(f, dtype={"source_id": str, "flags_gspspec": str}, low_memory=False) for f in fs], ignore_index=True).drop_duplicates("source_id")
print("chunks", len(fs), "rows", len(d))
T, S1, S2 = "1247688175582546688", "817780125554614912", "369906845803082880"
d["MG"] = d.phot_g_mean_mag + 5 * np.log10(d.parallax / 100.0)
d["cstar"] = d.phot_bp_rp_excess_factor - (1.154360 + 0.033772 * d.bp_rp + 0.032277 * d.bp_rp**2)
d["dist"] = 1000.0 / d.parallax
d["vtan"] = 4.74047 * np.hypot(d.pmra, d.pmdec) / d.parallax
dup = d.duplicated_source.astype(str).str.lower().isin(["true", "1", "t"])
d["clean"] = (d.ruwe < 1.2) & (d.non_single_star == 0) & (d.ipd_frac_multi_peak <= 2) & (d.ipd_gof_harmonic_amplitude < 0.1) & (d.cstar.abs() < 0.03) & (~dup) & (d.b.abs() > 20)
fl = d.flags_gspspec.fillna("")
import re as _re
STRICT = "--strict" in sys.argv
ok13 = fl.str.slice(0, 13).eq("0" * 13) if STRICT else (fl.str.slice(0, 13).str.fullmatch("[01]{13}") & fl.str.slice(7, 8).eq("0"))
d["mh_ok"] = d.mh_gspspec.notna() & ok13 & (((d.mh_gspspec_upper - d.mh_gspspec_lower) / 2) < 0.2)
if not STRICT:   # A2: spectroscopic temperature must agree with colour
    g = d[d.mh_ok & d.teff_gspspec.notna()]
    bins = np.arange(0.64, 1.02, 0.02); idx = np.digitize(g.bp_rp, bins); med = g.groupby(idx).teff_gspspec.median()
    cen = np.array([bins[i - 1] + 0.01 for i in med.index]); tcol = np.interp(d.bp_rp, cen, med.values)
    d["dteff"] = d.teff_gspspec - tcol
    d["mh_ok"] = d.mh_ok & (d.dteff.abs() < 250)
else:
    d["dteff"] = np.nan
print("clean", int(d.clean.sum()), "| with good GSP-Spec metal content", int(d.mh_ok.sum()), "| both", int((d.clean & d.mh_ok).sum()))
for nm, i in (("T", T), ("S1", S1), ("S2", S2)):
    r = d[d.source_id == i]
    if len(r) == 0: print(nm, "not in sample"); continue
    r = r.iloc[0]; print(f"   dteff {r.dteff:.0f}"); print(f"{nm}: clean {bool(r.clean)} mh_ok {bool(r.mh_ok)} mh_gspspec {r.mh_gspspec} flags {r.flags_gspspec} mh_gspphot {r.mh_gspphot} teff_spec {r.teff_gspspec} logg_spec {r.logg_gspspec} G {r.phot_g_mean_mag:.2f} MG {r.MG:.2f} bp_rp {r.bp_rp:.3f} ecl_lat {r.ecl_lat:.2f}")
# ---- ridge on clean stars with good metal content
s = d[d.clean & d.mh_ok].copy()
x = s.bp_rp.values - 0.82; m = s.mh_gspspec.values
def design(x, m): return np.vstack([np.ones_like(x), x, x**2, x**3, x**4, x**5, m, m**2]).T
A = design(x, m); y = s.MG.values; keep = np.ones(len(s), bool)
for it in range(5):
    co, *_ = np.linalg.lstsq(A[keep], y[keep], rcond=None); res = y - A @ co
    sig = 1.4826 * np.median(np.abs(res[keep] - np.median(res[keep])))
    keep = (np.abs(res) < 3 * sig) if STRICT else ((res > -0.5) & (res < 3 * sig))
print(f"ridge: metal slope {co[6]:+.2f} mag/dex (quadratic {co[7]:+.2f}); robust scatter {sig:.3f} mag; kept {keep.sum()} of {len(s)}")
s["D"] = res
d["D_solar"] = d.MG - design(d.bp_rp.values - 0.82, np.zeros(len(d))) @ co     # deficit if metal content were solar (for stars with no spectrum)
near = s[s.mh_gspspec > -0.5]
print("clean, good metal content, [M/H] > -0.5:", len(near))
pc = np.percentile(near.D, [50, 84, 95, 99, 99.9]); print("D percentiles 50/84/95/99/99.9:", np.round(pc, 2))
print("tail counts (clean, [M/H] > -0.5): ", {f"{lo}-{hi}": int(((near.D >= lo) & (near.D < hi)).sum()) for lo, hi in [(0.4, 0.5), (0.5, 0.6), (0.6, 0.7), (0.7, 0.8), (0.8, 0.9), (0.9, 1.0), (1.0, 1.2), (1.2, 9)]})
print("bright side for comparison:        ", {f"{lo}-{hi}": int(((-near.D >= lo) & (-near.D < hi)).sum()) for lo, hi in [(0.4, 0.5), (0.5, 0.6), (0.6, 0.7), (0.7, 0.8), (0.8, 0.9), (0.9, 1.0), (1.0, 1.2), (1.2, 9)]})
rec = float((near.D + 0.87 >= 0.70).mean()); print(f"recovery of a 0.87 mag dimming: {rec:.3f}")
near = near.assign(flags13=near.flags_gspspec.str.slice(0, 13)); fl_ = near[near.D >= 0.70].sort_values("D", ascending=False).copy()
print("FLAGGED (D >= 0.70):", len(fl_))
for nm, i in (("T", T), ("S1", S1), ("S2", S2)):
    r = s[s.source_id == i]
    if len(r): print(f"   {nm}: D = {r.D.iloc[0]:.3f}; rank from the faint end {int((near.D > r.D.iloc[0]).sum()) + 1} of {len(near)}")
    else:
        r = d[d.source_id == i]
        if len(r): print(f"   {nm}: not in the good-metal sample; D if solar metal content = {r.D_solar.iloc[0]:.3f}")
cols = ["source_id", "ra", "dec", "ecl_lat", "b", "phot_g_mean_mag", "bp_rp", "dist", "D", "mh_gspspec", "mh_gspphot", "teff_gspspec", "dteff", "logg_gspspec", "flags13", "alphafe_gspspec", "vtan", "ruwe", "radial_velocity", "rv_nb_transits", "visibility_periods_used"]
pd.set_option("display.width", 320); pd.set_option("display.max_rows", 300)
print(fl_[cols].round(3).to_string(index=False))
tag = "_strict" if STRICT else ""; fl_.to_csv(f"{D}/flagged{tag}.csv", index=False); s.to_csv(f"{D}/sample_clean_mh{tag}.csv", index=False)
# ---- ecliptic test (T excluded)
band = lambda v, lo, hi: (np.abs(v) >= lo) & (np.abs(v) < hi)
for lo, hi in ((25, 30), (26, 28)):
    p0 = float(band(near.ecl_lat, lo, hi).mean()); ff = fl_[(fl_.source_id != T) & (fl_.vtan < 150)]
    k = int(band(ff.ecl_lat, lo, hi).sum()); n = len(ff)
    pv = float(stats.binom.sf(k - 1, n, p0)) if n else float("nan")
    print(f"ecliptic |beta| {lo}-{hi}: parent share {p0:.4f}; flagged (no T, vtan<150) {k} of {n}; one-sided binomial p = {pv:.3f}")
print("flagged |ecl_lat| sorted:", np.round(np.sort(np.abs(fl_.ecl_lat.values)), 1))
# ---- stars with no good GSP-Spec: how many sit >= 0.9 below the solar ridge (cannot be vetted for metal content)
nos = d[d.clean & ~d.mh_ok]
print("clean without good metal content:", len(nos), "| of those D_solar >= 0.9:", int((nos.D_solar >= 0.9).sum()), "| with vtan < 60:", int(((nos.D_solar >= 0.9) & (nos.vtan < 60)).sum()))
json.dump({"n_rows": len(d), "n_clean": int(d.clean.sum()), "n_clean_mh": len(s), "n_near": len(near), "slope": float(co[6]), "scatter": float(sig), "recovery": rec,
           "n_flag": len(fl_), "pct": pc.tolist()}, open(f"{D}/census_results{tag}.json", "w"), indent=1)
