"""Part B (non-blind) check of first-pass claim A4: do ordinary sub-luminous stars read LOWER in C and N in the
LAMOST DR11 MRS CNN catalogue? Two definitions of sub-luminous: (i) below a solar-metallicity locus (no [Fe/H]
term; this selects mostly metal-poor stars), (ii) below the metallicity-dependent ridge (dMG>0.5) at near-solar
[Fe/H] (the relevant comparison for S1/S2/T). Same Gaia quality cuts as Part A. B band rows, one row per star."""
import sys, json
sys.path.insert(0, "recheck/abundances/code")
import numpy as np, pandas as pd
from ctl import absmag, ridge_fit2, add_dmg
B = "recheck/abundances"
IDS = [1247688175582546688, 817780125554614912, 369906845803082880, 4991372058087030144, 5040370900425205760]
pool = pd.concat([pd.read_csv(f"{B}/q/mrs_pool_cool.csv"), pd.read_csv(f"{B}/q/mrs_pool_warm.csv")], ignore_index=True)
g = pd.read_csv(f"{B}/q/mrs_pool_gaia.csv")
pool = pool[pool.Band == "B"].dropna(subset=["GaiaDR3"]); pool["GaiaDR3"] = pool.GaiaDR3.astype(np.int64)
pool = pool.merge(g, left_on="GaiaDR3", right_on="source_id", how="inner")
pool = pool[(pool.parallax > 2) & (pool.parallax / pool.parallax_error > 10) & (pool.ruwe < 1.4)]
pool["MG"] = absmag(pool.phot_g_mean_mag, pool.parallax); pool["BPRP"] = pool.bp_rp
pool = pool.rename(columns={"[Fe/H]cnn": "feh", "[C/Fe]": "cfe", "[N/Fe]": "nfe", "Teffcnn": "teff", "loggcnn": "logg"})
q0 = pool.drop_duplicates("GaiaDR3").dropna(subset=["MG", "BPRP", "feh"])
COEF = ridge_fit2(q0.BPRP.values, q0.feh.values, q0.MG.values)
pool = add_dmg(pool, COEF, fcol="feh")
# solar-metallicity locus: same ridge evaluated at [Fe/H]=0 (dMG0 = MG - ridge(BPRP, 0))
pool["dMG0"] = pool.MG - (COEF[0] + COEF[1] * pool.BPRP)
pool = pool[~pool.GaiaDR3.isin(IDS)].sort_values("snr", ascending=False).drop_duplicates("GaiaDR3")
pool = pool[(pool.teff.between(5500, 6000)) & (pool.snr > 30)].dropna(subset=["cfe", "nfe"])
print("ridge", COEF, "pool (5500-6000 K, S/N>30, one row/star, C,N present):", len(pool),
      "Teff range", pool.teff.min(), pool.teff.max(), "[Fe/H] range", pool.feh.min(), pool.feh.max())
out = {"ridge": [float(c) for c in COEF]}

def summ(lab, d):
    r = dict(n=int(len(d)), feh_med=float(d.feh.median()) if len(d) else None,
             cfe_med=float(d.cfe.median()) if len(d) else None, cfe_p16_84=[float(d.cfe.quantile(.16)), float(d.cfe.quantile(.84))] if len(d) else None,
             nfe_med=float(d.nfe.median()) if len(d) else None, nfe_p16_84=[float(d.nfe.quantile(.16)), float(d.nfe.quantile(.84))] if len(d) else None,
             n_cfe_gt_0p2=int((d.cfe > 0.2).sum()), n_nfe_gt_0p3=int((d.nfe > 0.3).sum()),
             n_both=int(((d.cfe > 0.2) & (d.nfe > 0.3)).sum()))
    out[lab] = r
    print(f"{lab:60s} n={r['n']:6d} [Fe/H]med={r['feh_med']} C med {r['cfe_med']} {r['cfe_p16_84']}  N med {r['nfe_med']} {r['nfe_p16_84']}  C>0.2:{r['n_cfe_gt_0p2']} N>0.3:{r['n_nfe_gt_0p3']} both:{r['n_both']}" if r['n'] else f"{lab} n=0")
    return r

# (i) below solar-metallicity locus
summ("(i) normal wrt solar locus |dMG0|<0.3", pool[np.abs(pool.dMG0) < 0.3])
summ("(i) sub-luminous wrt solar locus dMG0>0.5 (any [Fe/H])", pool[pool.dMG0 > 0.5])
summ("(i) dMG0>0.5 and [Fe/H]<-0.5", pool[(pool.dMG0 > 0.5) & (pool.feh < -0.5)])
# (ii) near-solar [Fe/H], metallicity-aware ridge
ns = pool[pool.feh.between(-0.5, 0.1)]
summ("(ii) [Fe/H] -0.5..0.1, normal |dMG|<0.3", ns[np.abs(ns.dMG) < 0.3])
summ("(ii) [Fe/H] -0.5..0.1, sub-luminous dMG>0.5", ns[ns.dMG > 0.5])
summ("(ii) [Fe/H] -0.5..0.1, sub-luminous dMG>0.7 (like S1/S2/T at +0.9)", ns[ns.dMG > 0.7])
sm = ns[ns.dMG > 0.7]
if len(sm):
    print(sm[["GaiaDR3", "teff", "logg", "feh", "cfe", "nfe", "snr", "dMG", "ruwe", "parallax"]].to_string())
    out["subms_list"] = sm[["GaiaDR3", "teff", "logg", "feh", "cfe", "nfe", "snr", "dMG", "ruwe", "parallax"]].to_dict("records")
json.dump(out, open(f"{B}/q/partB_mrs_subms.json", "w"), indent=1, default=float)
