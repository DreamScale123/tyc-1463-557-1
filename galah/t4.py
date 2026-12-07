# GALAH stars too faint for colour, measured against the all-Gaia census ridge (same yardstick as TYC 1463-557-1).
import numpy as np, pandas as pd, json, sys, io, contextlib
C = "./census"
sys.argv = ["analyse.py"]
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(open(f"{C}/analyse.py").read().split("# ---- ecliptic test")[0].replace('print(fl_[cols]', '#print(fl_[cols]'))
print([l for l in buf.getvalue().split("\n") if l.startswith("ridge")])
json.dump({"co": list(map(float, co))}, open("data/ridge_co.json", "w"))
def ridge(bp_rp, mh): return design(np.asarray(bp_rp) - 0.82, np.asarray(mh, float)) @ co
g = pd.read_csv("data/dwarfs_cells.csv", dtype={"gaiadr3_source_id": str, "sobject_id": str})
g = g[g.bp_rp.notna() & g.phot_g_mean_mag.notna() & g.bp_rp.between(0.66, 1.00)].copy()
g["MG"] = g.phot_g_mean_mag - 5 * np.log10(1000 / g.parallax) + 5
g["D_solar"] = g.MG - ridge(g.bp_rp, np.zeros(len(g)))
g["D_met"] = g.MG - ridge(g.bp_rp, np.clip(g.fe_h + 0.25, -1.5, 0.75))   # +0.25: ridge was calibrated on raw Gaia metal content, which runs high
cc = np.floor(g.bp_rp / 0.02).astype(int); g["tcol"] = g.groupby([cc, "mc"]).teff.transform("median"); g["dT"] = g.teff - g.tcol
print("GALAH dwarfs in colour range:", len(g), " D_met median %.3f, robust scatter %.3f" % (g.D_met.median(), 1.4826 * (g.D_met - g.D_met.median()).abs().median()))
print("D_met percentiles 50/84/95/99/99.9:", np.round(np.percentile(g.D_met, [50, 84, 95, 99, 99.9]), 2))
for thr in (0.4, 0.5, 0.6, 0.7, 0.8):
    k = g[(g.D_met >= thr) & (g.fe_h >= -0.4) & (g.ebv < 0.10)]
    print(f"D_met >= {thr}: {len(k)}  sane Teff: {(k.dT.abs() < 150).sum()}  mean r {k.r.mean():+.3f}  mean delta {k.delta.mean():+.3f}")
pd.set_option("display.width", 260)
cols = ["gaiadr3_source_id", "ra", "dec", "phot_g_mean_mag", "bp_rp", "ebv", "teff", "dT", "fe_h", "snr_px_ccd2", "MG", "D_solar", "D_met", "logg", "logg_spec", "delta", "r", "ruwe", "parallax", "rv_comp_1", "rv_gaia_dr3", "vsini"]
t = g[(g.D_met >= 0.5) & (g.fe_h >= -0.4) & (g.ebv < 0.10)].sort_values("D_met", ascending=False)
print(t[cols].round(3).to_string())
t.to_csv("data/t4_targets.csv", index=False); g.to_csv("data/dwarfs_D.csv", index=False)
