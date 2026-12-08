"""Compile all control-test results into abundance_tests.csv and results.json."""
import json, os
import pandas as pd, numpy as np

B = "recheck/abundances"
rows = []
a = json.load(open(f"{B}/q/res_aspcap_S1.json"))
for t in a["tests"]:
    rows.append(dict(target="S1", survey="SDSS-V DR19 APOGEE", pipeline="ASPCAP (Astra 0.6.0)", spectrum="apo25m 1 visit MJD 60013", **{k: v for k, v in t.items() if k != "trend"},
                     trend_resid=(t.get("trend") or {}).get("star_resid"), trend_nb=(t.get("trend") or {}).get("n_beyond")))
alt = json.load(open(f"{B}/q/res_apogee_alt_S1.json"))
for name, lab in [("payne", "The Payne (Astra 0.6.0)"), ("astronn", "AstroNN (Astra 0.6.0)")]:
    for t in alt[name]["tests"]:
        rows.append(dict(target="S1", survey="SDSS-V DR19 APOGEE", pipeline=lab, spectrum="apo25m 1 visit MJD 60013 (same as ASPCAP)",
                         **{k: v for k, v in t.items() if k != "trend"}, trend_resid=(t.get("trend") or {}).get("star_resid"), trend_nb=(t.get("trend") or {}).get("n_beyond")))
m = json.load(open(f"{B}/q/res_mrs.json"))
for star, eps in m.items():
    for ep in eps:
        for t in ep["tests"]:
            rows.append(dict(target=star, survey="LAMOST DR11 v1 MRS", pipeline="CNN label transfer (APOGEE labels)", spectrum=f"MRS coadd {ep['epoch']} S/N {ep['snr']:.0f}",
                             **{k: v for k, v in t.items() if k != "trend"}, trend_resid=(t.get("trend") or {}).get("star_resid"), trend_nb=(t.get("trend") or {}).get("n_beyond")))
for fn, lab, surv in [("res_small_S1.json", None, None), ("res_small_S1_SPCANet.json", None, None)]:
    p = f"{B}/q/{fn}"
    if not os.path.exists(p):
        continue
    d = json.load(open(p))
    for name, res in d.items():
        if isinstance(res, dict):
            continue
        for t in res:
            rows.append(dict(target="S1", survey=name.split("(")[0].strip(), pipeline=name, spectrum=f"S/N {t.get('star_snr')}",
                             **{k: v for k, v in t.items() if k not in ("windows",)}))
df = pd.DataFrame(rows)
# BUG FIX (logged 00:22 UTC 2026-12-08, after Part A): S1's A(Li) is an upper limit (Lim=1) and the controls are
# detections only, so the comparison is not a valid test. Mark it not testable instead of OUTLIER.
df.loc[df.q == "A(Li)", "verdict"] = "not-testable (star value is a limit)"
cols =["target", "survey", "pipeline", "spectrum", "q", "star", "err", "median", "p16", "p84", "pct", "n", "n_beyond", "p_emp", "z", "verdict",
        "subms_n", "subms_median", "trend_resid", "trend_nb", "star_flag", "p_min_possible"]
df = df[[c for c in cols if c in df.columns]]
df.to_csv(f"{B}/abundance_tests.csv", index=False, float_format="%.4f")
usable = df[df.verdict.isin(["normal", "marginal", "OUTLIER"])]
N = len(usable)
summary = dict(N_tests=int(N), expected_strict=round(0.01 * N, 2), expected_marginal=round(0.05 * N, 2),
               n_strict=int((usable.verdict == "OUTLIER").sum()), n_marginal=int((usable.verdict == "marginal").sum()),
               bonferroni_p=0.05 / N)
print(summary)
print(usable.groupby(["target", "pipeline", "verdict"]).size().unstack(fill_value=0))
print(usable[usable.verdict != "normal"][["target", "pipeline", "spectrum", "q", "star", "median", "pct", "n_beyond", "n", "p_emp", "z", "verdict"]].to_string())
res = dict(summary=summary,
           radii=json.load(open(f"{B}/q/radii.json")),
           helium=json.load(open(f"{B}/q/helium.json")),
           aspcap=a, mrs_windows={s: [dict(epoch=e["epoch"], windows=e["windows"], n_norm=e["n_norm"], dMG=e["dMG"]) for e in v] for s, v in m.items()})
json.dump(res, open(f"{B}/results.json", "w"), indent=1, default=float)
