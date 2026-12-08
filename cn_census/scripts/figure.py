"""Figure: CN 3883 excess against D_colour (star level), and the CN-strong fraction per bin.
POST HOC additions (09:58 UTC): ring on stars whose Gaia DR4 astrometry is an NSS (binary) solution; hollow markers in the
lower panel for F+A stars re-binned by the DR4 parallax (out/stage1_dr4b.json)."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
W = "."
st = pd.read_csv(f"{W}/out/stars.csv"); tw = pd.read_csv(f"{W}/twoway.csv"); tw = tw[~tw.bin.astype(str).str.startswith("normal N+N2")]
st = st[st.set.isin(["N", "Cc", "B", "A", "F"]) & st.in_support]
import json
d4 = pd.read_csv(f"{W}/out/FA_dr4b.csv").set_index("sid"); st = st.join(d4[["astrometry_origin"]], on="sid")
d4j = json.load(open(f"{W}/out/stage1_dr4b.json"))
BLUE, ORANGE, GREY, INK, INK2 = "#257de0", "#f47230", "#9c9c9c", "#191919", "#666666"
fig, ax = plt.subplots(2, 1, figsize=(8.5, 8.2), gridspec_kw=dict(height_ratios=[2.2, 1]), sharex=True)
a = ax[0]
und = st[~st.decidable]; dec = st[st.decidable]
a.errorbar(und.D_star, und.CN3883_d, yerr=und.CN3883_s, fmt="o", ms=3, color=GREY, alpha=0.35, lw=0.6, label="sigma > 0.05 mag (not decidable)")
nrm = dec[~dec.cn_strong]; strong = dec[dec.cn_strong]
a.errorbar(nrm.D_star, nrm.CN3883_d, yerr=nrm.CN3883_s, fmt="o", ms=3.2, color=BLUE, alpha=0.55, lw=0.6, label="decidable, not CN-strong")
a.errorbar(strong.D_star, strong.CN3883_d, yerr=strong.CN3883_s, fmt="o", ms=5, color=ORANGE, mec="white", mew=0.8, lw=0.8, label="CN-strong (>= +0.15 mag and >= 3 sigma)")
ns = st[st.decidable & st.astrometry_origin.fillna("").str.startswith("nss")]
a.plot(ns.D_star, ns.CN3883_d, "o", ms=10, mfc="none", mec=INK, mew=1.0, label="Gaia DR4: binary (NSS) astrometry")
a.legend(loc="upper left", fontsize=8, frameon=False)
a.axhline(0.15, color=INK2, lw=0.8, ls="--"); a.axhline(0, color=INK2, lw=0.6)
a.text(-0.28, 0.16, "CN-strong threshold +0.15 mag", color=INK2, fontsize=8, va="bottom")
a.set_ylabel("CN 3883 excess over matched normal stars (mag)", color=INK)
a.set_ylim(-0.3, 0.8); a.grid(alpha=0.15)
a.legend(loc="upper left", fontsize=8, frameon=False)
a.set_title("CN 3883 band against offset below the near-solar main sequence (LAMOST LRS, clean near-solar dwarfs)", fontsize=10, color=INK)
b = ax[1]
x = 0.5 * (tw.D_lo.clip(lower=-0.3) + tw.D_hi.clip(upper=1.6))
for i, r in tw.iterrows():
    xm = 0.0 if r.D_lo < 0 else 0.5 * (r.D_lo + min(r.D_hi, 1.6))
    b.plot([xm, xm], [r.wilson_lo, r.wilson_hi], color=INK2, lw=1.2)
    b.plot(xm, r.frac, "o", color=ORANGE if r.frac > 0.2 else BLUE, ms=7, mec="white", mew=1)
    b.text(xm, r.wilson_hi + 0.04, f"{int(r.n_cn_strong)}/{int(r.n_decidable)}", ha="center", fontsize=7.5, color=INK2)
for key, xm in [("D4 0.65-0.75", 0.70), ("D4 >= 0.75", 1.0)]:
    r = d4j[key]; b.plot([xm, xm], r["wilson"], color=INK, lw=1.0, ls=":")
    b.plot(xm, r["frac"], "D", mfc="white", mec=INK, ms=6.5, mew=1.2, label="F+A re-binned by DR4 parallax (post hoc)" if key == "D4 >= 0.75" else None)
    b.text(xm + 0.03, r["frac"] - 0.02, f'{r["n_cn_strong"]}/{r["n_decidable"]} (DR4 bin {key[3:]})', fontsize=7.5, color=INK, va="top")
import os
if os.path.exists(f"{W}/out/stage1_n2.json"):
    r2 = json.load(open(f"{W}/out/stage1_n2.json"))["N_plus_N2"]
    b.plot([0.06, 0.06], r2["wilson"], color=INK, lw=1.0, ls=":")
    b.plot(0.06, r2["rate"], "s", mfc="white", mec=INK, ms=6, mew=1.2, label="normal stars N + N2 extension (post hoc)")
    b.text(0.09, 0.07, f'{r2["cn_strong"]}/{r2["n"]}', fontsize=7.5, color=INK)
b.legend(loc="upper left", fontsize=8, frameon=False)
b.set_ylabel("CN-strong fraction\n(decidable stars, 95% Wilson)", color=INK); b.set_ylim(-0.03, 1.1); b.grid(alpha=0.15)
b.set_xlabel("D_colour: magnitudes below the ridge at the star's colour and [Fe/H] (star median, Gaia DR3 parallax)", color=INK)
b.set_xlim(-0.35, 1.65)
plt.tight_layout(); plt.savefig(f"{W}/figs/cn_vs_D.png", dpi=140); print("saved")
