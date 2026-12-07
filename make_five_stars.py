# Builds five_stars.csv from census/candidates9.csv and the two refit result files. Run from the repository root.
import json, csv
names = {"1247688175582546688": "TYC 1463-557-1", "817780125554614912": "S1", "369906845803082880": "S2",
         "4991372058087030144": "S3", "5040370900425205760": "S4"}
# magnitudes below the single-star main sequence (mode of M_G at that colour), from census/deficit_reference.py
single = {"1247688175582546688": 0.91, "817780125554614912": 0.92, "369906845803082880": 0.84,
          "4991372058087030144": 0.72, "5040370900425205760": 0.98}
fit = {}
for f in ("census/epoch/refit_results_8.json", "census/epoch/refit_results.json"):
    fit.update(json.load(open(f)))
rows = {r["source_id"]: r for r in csv.DictReader(open("census/candidates9.csv"))}
out = csv.writer(open("five_stars.csv", "w", newline=""))
out.writerow(["name", "gaia_dr3_source_id", "ra_deg", "dec_deg", "G", "bp_rp", "dist_pc", "M_G", "mag_below_median_line", "mag_below_single_star_seq",
              "mh_gaia_ann", "vtan_kms", "rv_kms", "ruwe_dr4", "ecl_lat_deg", "refit_plx_mas", "refit_plx_err_mas",
              "refit_n_transits", "refit_largest_subset_dev_pct"])
for sid, nm in names.items():
    r, f = rows[sid], fit[sid]
    dev = max(((v[0] - f["plx"]) / f["plx"] * 100 for v in f["subsets"].values()), key=abs)
    out.writerow([nm, sid, r["ra"], r["dec"], r["G"], r["bp_rp"], r["dist"], r["MG4"], r["D_solar"], single[sid], r["mh_ann"],
                  r["vtan"], r["rv"], r["ruwe4"], r["ecl_lat"], f"{f['plx']:.3f}", f"{f['err']:.3f}", f["n_transits"], f"{dev:+.2f}"])
