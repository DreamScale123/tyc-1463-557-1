"""Add Part B verdicts, supplementary results and Part C to results.json (run after code/compile.py)."""
import json, os, re
B = "recheck/abundances"
res = json.load(open(f"{B}/results.json"))
V = {
 "A1_S1_CNN_C": ["REPRODUCED", "+0.268, 100th, ctl median +0.026", "+0.268 (2019-01-12; epochs 0.238-0.312), 100th in 4/4, ctl medians -0.003..+0.009"],
 "A1_S1_CNN_N": ["REPRODUCED", "+0.428, 99.5th", "+0.428 (epochs 0.34-0.49), 99.7-99.98th"],
 "A1_S2_CNN_CN": ["REPRODUCED", "C +0.219 100th; N +0.513 100th", "C +0.219 99.95th (1/2110 above); N +0.513 100th"],
 "A1_T_CNN_CN": ["values REPRODUCED, percentiles NOT REPRODUCED (verdict normal agrees)", "C 58th, N 87th", "C 73rd, N 97.6th (p=0.051); first pass widened T's windows"],
 "A2_values": ["REPRODUCED exactly", "C_H +0.256, N_H +0.651, Fe_H -0.183, O_H -0.216, Ce_H -0.350, Na_H +0.518", "identical"],
 "A2_percentiles": ["REPRODUCED", "C 100.0, N 99.2, Ce 35.7, O ~35, Na 97.0; AstroNN C 99.9 N 99.3", "first-pass definition: C 100.0, N 99.17, Ce 35.6, O 34.9, Na 98.8; own criteria C 100, N 99.6; AstroNN C 100, N 99.2"],
 "A2_wording_two_independent_spectra": ["NOT REPRODUCED as worded", "S1 high in C and N in two independent survey spectra, O and Ce normal", "spectra independent but labels share ASPCAP/APOGEE scale; The Payne (APOGEE) and SPCANet (LAMOST) give normal C; data-driven spectral test 92-95th pct"],
 "A2_wording_S2_T": ["REPRODUCED with qualification", "S2 same in LAMOST; T normal", "S2 one spectrum/one pipeline; T N at 97.6th pct"],
 "A3_trials": ["REPRODUCED in substance", "90 tests, 21 outliers, 1.8 expected", "119 tests, 28 strict + 17 marginal, 1.2/6.0 expected"],
 "A4_subluminous_lower_CN": ["PARTLY REPRODUCED", "lower C (-0.02..-0.07) and N (-0.05..-0.07)", "metal-poor-ish sub-luminous: C same (+0.004 vs +0.006), N lower by 0.06; near-solar truly sub-luminous: n=5, C +0.01, N +0.15"],
 "A5_vbroad": ["REPRODUCED", "9.3 km/s, 37th pct", "DR4 9.30+-1.58, 38.7th pct (DR3 9.59+-4.47, 66th)"],
 "A6_radii": ["REPRODUCED", "0.68/0.72/0.65/0.71/0.74", "0.675/0.720/0.666/0.689/0.721 (spec Teff); 0.660/0.715/0.648/0.687/0.662 (colour Teff)"],
 "A7_logg": ["REPRODUCED", "4.73/4.47-4.52/4.25/4.03/4.35-4.45", "4.73-4.75/4.47-4.54/4.25-4.28/4.03-4.06/4.35-4.44"],
 "A8_helium": ["PARTLY REPRODUCED", "Y 0.43-0.52, M 0.46-0.63", "Y 0.40-0.48 (a+0.2, -0.25), 0.38-0.50 all files; M 0.49-0.70; scaling 0.43-0.49"],
 "A8_wording_above_any_known": ["NOT REPRODUCED as worded", "above any known population (Y~0.40)", "overlaps most He-rich known (Y~0.38-0.44); say 'as high as or higher than'"],
 "A9_excluded_classes_tested": ["REPRODUCED", "excluded", "excluded"],
 "A9_MSWD_SNIa": ["PARTLY CHECKED", "excluded", "Gaia NSS=0, RUWE<1.14, RV constant (4 stars), v_tan 17-52 km/s"],
 "A9_merger": ["COULD NOT CHECK", "disfavoured; no merger channel leaves a star below the MS", "literature not searched"],
 "A9_pipeline_artefact_allowed": ["REPRODUCED and strengthened", "allowed", "Payne/SPCANet normal C; gravity-carbon degeneracy in spectral test"],
 "A10_pattern": ["REPRODUCED", "neither carbon-star nor CN-cycled", "C,N up; O, Ce, Nd normal; Ba marginally low"],
}
res["partB_verdicts"] = {k: dict(verdict=v[0], first_pass=v[1], mine=v[2]) for k, v in V.items()}
res["partB_supplementary"] = {}
for f in ["partB_aspcap_firstpassdef", "partB_mrs_subms", "partB_vbroad", "partB_vbroad_dr4", "partB_helium_Z", "partB_apogee_spec", "partB_apogee_spec_nuis"]:
    p = f"{B}/q/{f}.json"
    if os.path.exists(p):
        d = json.load(open(p))
        if f.startswith("partB_apogee_spec"):
            for k in ("TgFeC", "TgFeCN"):
                for kk in list(d[k]):
                    if kk.startswith("top"): d[k].pop(kk)
        res["partB_supplementary"][f] = d
txt = open(f"{B}/RESULTS.md").read()
m = re.search(r"# PART C.*?(?=\n-{20,})", txt, re.S)
res["partC_text"] = m.group(0) if m else None
json.dump(res, open(f"{B}/results.json", "w"), indent=1, default=float)
print("ok", list(res.keys()))
