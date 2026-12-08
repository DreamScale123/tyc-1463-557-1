"""Assemble results.json from the per-part outputs (recheck_comp)."""
import json, numpy as np
D = "recheck/companions/"
L = lambda f: json.load(open(D + "out/" + f))
fr = L("fractions_epoch.json")          # PRIMARY: exact G1 on DR4 epoch RVs
frs = L("fractions_summary.json")       # secondary: summary-statistics RV emulation (fallback path)
out = {"stars": {"T": 1247688175582546688, "S1": 817780125554614912, "S2": 369906845803082880,
                 "S3": 4991372058087030144, "S4": 5040370900425205760},
       "astrometry_real_fit": L("real_fit.json"), "null_control_A2": L("null_control.json"),
       "rv_inputs_summary_mode": L("rv_inputs.json"), "rv_second_epoch": L("rv_second_epoch.json"),
       "galex_wd": L("galex_wd.json"), "xray": L("xray.json")}
ms = L("ms_companion.json")
out["ms_companion"] = {k: {kk: vv for kk, vv in v.items() if kk != "scan"} for k, v in ms.items()}
ranges = {}
for key, v in fr.items():
    ranges[key] = {k: v[k] for k in v if k.startswith("range")}
out["exclusion_ranges_days"] = ranges
out["exclusion_ranges_days_summary_rv_mode"] = {key: {k: v[k] for k in v if k.startswith("range")} for key, v in frs.items()}
out["summary_epoch"] = L("summary_epoch.json")
out["rv_epoch_real_G1"] = {nm: L(f"rvep_real_{nm}.json") for nm in ("T", "S1", "S2", "S3", "S4")}
out["grid"] = {"P_days": fr["T|e0.0|M10.9"]["P_days"], "M2": fr["T|e0.0|M10.9"]["M2"], "orientations_per_cell": 2000}
out["fractions_note"] = "full detected-fraction maps (A1, A2, astro, rv, rv2, any) per star/e/M1: out/fractions_epoch.json (primary) and out/fractions_summary.json"
json.dump(out, open(D + "results.json", "w"), indent=1, default=float)
print("results.json written")
