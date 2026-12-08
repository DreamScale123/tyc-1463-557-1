"""Collect the stage outputs into results.json (no new measurements)."""
import json, pandas as pd, numpy as np
W = "."
L = lambda f: json.load(open(f"{W}/out/{f}"))
tw = pd.read_csv(f"{W}/twoway.csv")
s1, s1u, s2, s4, pc, g3, d4b, uv = (L(f) for f in ["stage1.json", "stage1_u.json", "stage2.json", "stage4.json", "plate_check.json", "gate_g3.json", "stage1_dr4b.json", "uvir.json"])
n2 = L("stage1_n2.json"); ns = L("normal_strong.json"); lead = L("lead_stars.json")
res = pd.read_csv(f"{W}/residue.csv"); mem = pd.read_csv(f"{W}/members.csv")
out = {
 "agent": "cnclass", "date": "2026-12-08",
 "verdict": {
  "Q1_distinct_natural_CN_class": "yes",
  "Q2_known_class": "none published; chemistry resembles H-burning (CN + NeNa) processed material, luminosity deficit unexplained; hypothesis (g)",
  "Q3_residue_grade_A": int((res.grade == "A").sum()), "Q3_residue_grade_B": res[res.grade == "B"].sid.astype(str).tolist(),
  "Q3_residue_grade_C_peculiar": res[res.grade == "C"].sid.astype(str).tolist(),
  "Q3_residue_rejected_by_DR4": res[res.grade == "X"].sid.astype(str).tolist(),
  "five": {"S1": "member", "S2": "probable member (MRS [N/Fe] +0.51)", "S3": "suggestive (XP only, below rule)",
           "S4": "suggestive (XP only, below rule)", "T": "undetermined (XP member-like LR 8, MRS [N/Fe] +0.17 in between, GSP-Spec logg normal)"}},
 "gate": {"pass": g3["pass"], "S1_z": g3["S1_z"], "E1_ge3": g3["n_E1_ge3"], "ref500_ge3": g3["n_500_ge3"]},
 "calibration_CN3883": {k: json.load(open(f"{W}/out/calib.json"))["CN3883"][k] for k in ("s0", "k", "n")},
 "twoway_DR3": tw[["bin", "n_decidable", "n_cn_strong", "frac", "wilson_lo", "wilson_hi", "median_dCN_decidable", "n_cn_normal"]].to_dict("records"),
 "onset_logistic": {k: s1[k] for k in ("D0", "D0_16_84", "w", "w_16_84", "f0", "f1", "f1_16_84", "n_fit")},
 "onset_rule_met": False, "onset_rule_note": "0.70-0.75 bin has 8 stars; non-adjacent bins 0.65-0.70 (4.6%) vs 0.75-0.85 (69%) satisfy it",
 "reverse_direction_N": s1["normal"], "reverse_N2_extension": n2,
 "DR4_rebinned_post_hoc": d4b,
 "unclean_U": s1u,
 "members": {"n_F_members": s2["n_members"], "n_edge_A": s2["n_edge"], "n_F_nonmembers_decidable": s2["n_nonmembers_decidable"],
             "n_F_undecided": s2["n_F_undecided"], "populations": s2["populations"], "misread_test": s2["misread"],
             "rv_spread_flags": s2["rv_spread_flag"], "dr3_nss_members": s2["nss_nonzero"],
             "median_CN3883_delta_F": float(mem[mem.kind == "member"].CN3883_d.median())},
 "plate_control": pc, "uv_ir_post_hoc": uv,
 "helium_homology": {"mag_per_dY_0.1": 0.24, "Y_needed": {"0.75": 0.55, "1.0": 0.62, "1.1": 0.65}, "max_known_Y": 0.40},
 "stage3_scores": {"a": "fails", "b": "fails", "c": "fails (Y unphysical; chemistry partly fits)", "d": "fails (no binary signs, CH not weak; chemistry partly fits)",
                   "e": "fails", "f": "fails", "g": "adopted"},
 "stage4": {"P1_XP": {k: v for k, v in s4["P1"]["UB_at_BPRP"].items() if k != "coef"}, "P1_Q": {k: v for k, v in s4["P1"]["Q_at_Teff"].items() if k != "coef"},
            "P1_post_hoc_LR_member_over_N": {"T": 7.9, "S1": 132, "S2": 173, "S3": 38, "S4": 76},
            "P2_GSPSpec": {k: v for k, v in s4["P2"].items() if k != "members_rows"},
            "P3_MRS": {k: ({kk: vv for kk, vv in v.items() if kk != "rows"} if isinstance(v, dict) else v) for k, v in s4["P3"].items()},
            "P3_separation_pooled_sd": 2.34, "P3_five": {"T": 0.170, "S1": 0.429, "S2": 0.513}, "APOGEE_S1_NFe": 0.83},
 "residue": res.to_dict("records"),
 "normal_luminosity_cn_strong_vs_members_post_hoc": {k: v for k, v in ns.items() if k != "normal_strong_list"},
 "lead_request_widefaint_post_hoc": lead,
}
def clean(o):
    if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [clean(v) for v in o]
    if hasattr(o, "item"): o = o.item()
    if isinstance(o, float) and (o != o or o in (float("inf"), float("-inf"))): return None
    return o
out = clean(out)
json.dump(out, open(f"{W}/results.json", "w"), indent=1, allow_nan=False, default=lambda o: None if (isinstance(o, float) and o != o) else (o.item() if hasattr(o, "item") else str(o)))
print("results.json written", len(json.dumps(out, default=str)))
