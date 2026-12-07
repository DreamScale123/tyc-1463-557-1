# Vetting of the census-flagged stars: recompute D with other metal contents; metal-free low-velocity count (exploratory, post hoc).
import glob, json, sys
import numpy as np, pandas as pd
from scipy import stats
D = "./census"
exec(open(f"{D}/analyse.py").read().split("# ---- ecliptic test")[0].replace('print(fl_[cols]', '#print(fl_[cols]'))
def Dat(bp_rp, MG, mh): return float((MG - design(np.array([bp_rp - 0.82]), np.array([float(mh)])) @ co)[0])
v = pd.read_csv(f"{D}/dr4/flag_dr4.csv", dtype={"source_id": str, "flags_gspspec": str})
ext = {"6531548395584818048": ("RAVE", 0.23, 0.30), "6675061905986979328": ("RAVE", 0.03, 0.16), "4680412027810359424": ("RAVE", -0.44, -0.20), "577246456440688256": ("APOGEE", -0.11, -0.11)}
nss = {"2860377030053811200": "orbit", "2854156302502042112": "orbit", "4781200307358664320": "accel", "577246456440688256": "resolved pair", "6606181664329014784": "multiplicity"}
rows = []
for sid in list(fl_.source_id) + [S1, S2]:
    r = d[d.source_id == sid].iloc[0]; q = v[v.source_id == sid].iloc[0]
    alts = {"dr3": r.mh_gspspec, "dr4": q.mh_gspspec, "dr4cal": q.mh_gspspec_calib, "ann": q.mh_gspspec_ann, "xp": q.mh_gspphot}
    if sid in ext: alts[ext[sid][0]] = ext[sid][1]; alts[ext[sid][0] + "c"] = ext[sid][2]
    row = {"source_id": sid, "MG": round(r.MG, 2), "bp_rp": round(r.bp_rp, 3), "vtan": round(r.vtan, 1), "ecl_lat": round(r.ecl_lat, 1), "nss": nss.get(sid, "")}
    for k, m in alts.items(): row["mh_" + k] = round(m, 2); row["D_" + k] = round(Dat(r.bp_rp, r.MG, m), 2)
    row["D_solar"] = round(Dat(r.bp_rp, r.MG, 0.0), 2)
    rows.append(row)
t = pd.DataFrame(rows); pd.set_option("display.width", 330); pd.set_option("display.max_columns", 60)
print(t[["source_id", "MG", "bp_rp", "vtan", "ecl_lat", "nss", "D_solar"] + [c for c in t.columns if c.startswith("mh_")]].to_string(index=False))
print(t[["source_id"] + [c for c in t.columns if c.startswith("D_")]].to_string(index=False))
t.to_csv(f"{D}/vet_table.csv", index=False)
# ---- metal-free count
c = d[d.clean].copy()
print("\nclean stars:", len(c), "| D_solar percentiles 50/84/95/99/99.9:", np.round(np.percentile(c.D_solar, [50, 84, 95, 99, 99.9]), 2))
for thr in (0.8, 0.9, 1.0):
    for vt in (30, 40, 60, 1e9):
        k = c[(c.D_solar >= thr) & (c.vtan < vt)]
        print(f"D_solar >= {thr}: vtan < {vt:g}: {len(k)}", "| of which with usable Gaia metal content:", int(k.mh_ok.sum()))
k = c[(c.D_solar >= 0.9) & (c.vtan < 40)].sort_values("D_solar", ascending=False)
print(k[["source_id", "ra", "dec", "ecl_lat", "b", "phot_g_mean_mag", "bp_rp", "dist", "MG", "D_solar", "vtan", "radial_velocity", "mh_gspspec", "teff_gspspec", "logg_gspspec", "mh_ok", "mh_gspphot", "ruwe"]].round(3).to_string(index=False))
k.to_csv(f"{D}/lowv_faint.csv", index=False)
print("vtan distribution of clean stars: share < 40:", round(float((c.vtan < 40).mean()), 3), " share <60:", round(float((c.vtan < 60).mean()), 3))
