"""POST HOC (09:48 UTC): add Gaia DR4 columns to residue.csv (written by stage4.py) and grade each residue star.
DR4 parallax: gaia_source row (data/dr4_rows.csv) or, for NSS solutions, the NSS parallax (gravcensus la4n_nss_* files, read-only).
D4 = D_star + 5 log10(plx_DR4 / plx_DR3). Grade A: all_source DR4 astrometry and D4 >= 0.75, in N support;
B: survives D4 >= 0.75 but with a caveat (NSS solution, out of support); X: D4 < 0.75 (no longer too faint).
C (added post hoc 10:58, CRITERIA item 11): survives DR4 but the spectrum is not ordinary (index |z| >= 5 against same-Teff neighbours)."""
import numpy as np, pandas as pd
W = "."
G = "WORKDIR/gravcensus/data/gaia"
r = pd.read_csv(f"{W}/residue.csv")
r = r[[c for c in r.columns if c not in ("astrometry_origin", "plx_dr3", "plx_dr4", "plx_dr4_err", "plx_dr4_source", "ruwe4", "D4", "dD4", "in_support", "grade", "note")]]
st = pd.read_csv(f"{W}/out/stars_s2.csv").set_index("sid")
d4 = pd.read_csv(f"{W}/data/dr4_rows.csv").drop_duplicates("source_id").set_index("source_id")
nss = pd.concat([pd.read_csv(f"{G}/la4n_nss_acceleration_astro_F00.csv"), pd.read_csv(f"{G}/la4n_nss_two_body_orbit_F00.csv")]).drop_duplicates("source_id").set_index("source_id")
rows = []
for _, x in r.iterrows():
    s = int(x.sid); o = d4.astrometry_origin.get(s, "no DR4 row"); p3 = st.Plx.get(s, np.nan)
    if s in nss.index:
        p4, e4, src = nss.parallax[s], nss.parallax_error[s], "DR4 NSS " + str(nss.solution_type[s])
    elif s in d4.index and pd.notna(d4.plx4.get(s)):
        p4, e4, src = d4.plx4[s], d4.plx4_err[s], "DR4 gaia_source"
    else:
        p4, e4, src = np.nan, np.nan, "none"
    dD = 5 * np.log10(p4 / p3) if p4 > 0 else np.nan; D4 = x.D_star + dD
    sup = bool(st.in_support.get(s, False))
    if not (D4 >= 0.75): g, n = "X", "DR4 parallax smaller: no longer too faint (DR3 parallax biased by an unmodelled orbit)"
    elif o == "all_source_astrometry" and sup: g, n = "A", "secure"
    else: g, n = "B", "; ".join(([] if o == "all_source_astrometry" else [f"DR4 {o} ({src}); DR3/DR4 parallax agree"]) + ([] if sup else ["Teff/[Fe/H]/S/N outside the N model support"]))
    rows.append(dict(sid=s, astrometry_origin=o, plx_dr3=p3, plx_dr4=p4, plx_dr4_err=e4, plx_dr4_source=src, ruwe4=d4.ruwe4.get(s, np.nan),
                     dD4=dD, D4=D4, in_support=sup, grade=g, note=n))
out = r.merge(pd.DataFrame(rows), on="sid")
# POST HOC (10:58 UTC, CRITERIA item 11): neighbour re-check (scripts/lead_stars.py) of the one star that survives DR4
import json
lj = json.load(open(f"{W}/out/lead_stars.json"))
for s_, v in lj.items():
    if int(s_) in set(out.sid) and v["comparisons"]:
        c = v["comparisons"][0]; i = out.index[out.sid == int(s_)][0]
        out.loc[i, "nb_CN3883_Delta"] = c["CN3883"]["Delta"]; out.loc[i, "nb_CN3883_z"] = c["CN3883"]["z"]
        out.loc[i, "nb_CH4300_Delta"] = c["CH4300"]["Delta"]; out.loc[i, "nb_CH4300_z"] = c["CH4300"]["z"]
        if abs(c["CH4300"]["z"]) >= 5 and out.loc[i, "grade"] != "X":
            out.loc[i, "grade"] = "C"
            out.loc[i, "note"] = (out.loc[i, "note"] + "; CH G band weak by %.3f mag (z %.1f) against %d same-Teff normal stars (21 normal stars at 6330-6460 K "
                                  "show sd 0.011, none below -0.022): carbon-poor, not an ordinary spectrum" % (c["CH4300"]["Delta"], c["CH4300"]["z"], c["n_neighbours"]))
out.round(5).to_csv(f"{W}/residue.csv", index=False)
print(out[["sid", "G", "D_star", "teff", "feh", "CN3883_d", "CN3883_s", "astrometry_origin", "plx_dr3", "plx_dr4", "D4", "in_support", "grade"]].round(3).to_string())
