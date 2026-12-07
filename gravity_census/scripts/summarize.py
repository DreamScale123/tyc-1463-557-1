"""Print the stage 3/4 numbers needed for RESULTS.md. usage: python3 -I summarize.py <survey>"""
import sys, json, numpy as np, pandas as pd
W = "gravity_census"
S = sys.argv[1]
R3 = json.load(open(f"{W}/out/{S}_stage3.json")); R4 = json.load(open(f"{W}/out/{S}_stage4.json"))
for k in ("powered_ranges", "gateB_slope", "rv_offset", "n_star_level", "n_selected_any_astrometry", "n_sel_without_dr4", "multiple_testing", "noise_selection"):
    print(k, json.dumps(R3.get(k), default=float))
for k, v in R3["groups"].items():
    print(k, {a: (round(b, 4) if isinstance(b, float) else b) for a, b in v.items() if a != "label"})
st = pd.read_csv(f"{W}/out/{S}_stars.csv", low_memory=False)
sel = st[st.sel.astype(bool)]
print("selected", len(sel), "pre_clean", int(sel.pre_clean.sum()), "clean", int(sel.clean.sum()), "nb_unchecked", int(sel.nb_unchecked.sum()) if "nb_unchecked" in sel else None)
for tier, fmin in (("primary", -0.30), ("looser", -0.40)):
    b = sel[(sel.feh >= fmin) & sel.powered.astype(bool)]
    for lab, m in (("clean", b.clean.astype(bool)), ("pre_clean", b.pre_clean.astype(bool))):
        x = b[m]
        print(tier, lab, len(x), x.cls.value_counts().to_dict(), "literal", x.cls_literal.value_counts().to_dict())
    print(tier, "unpowered clean", int((sel[(sel.feh >= fmin) & ~sel.powered.astype(bool)].clean.astype(bool)).sum()))
print("fail reasons among selected (powered, feh>=-0.4):")
b = sel[(sel.feh >= -0.40) & sel.powered.astype(bool)]
print(" astro3 fail", int((~b.astro3_ok.astype(bool)).sum()), " DR4 fail (given astro3 ok)", int((b.astro3_ok.astype(bool) & ~b.astro4_ok.astype(bool)).sum()),
      " RV fail (given astro ok)", int((b.astro3_ok.astype(bool) & b.astro4_ok.astype(bool) & ~b.rv_ok.astype(bool)).sum()),
      " neighbour fail", int((b.nb_ok.astype(str) == "False").sum()))
for r in R4["rows"]:
    print("inj", r["f_light"], r["kind"], round(r["selected"], 3), "LM", round(r["LM_like"], 3), "C", round(r["compact"], 3),
          "snr", [round(r.get(f"LM_like_snr{i}", np.nan), 3) for i in range(4)])
for l in R4["limits"]:
    print("lim", l)
