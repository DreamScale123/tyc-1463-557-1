"""S1 vs controls for The Payne and AstroNN on the same APOGEE spectrum (DR19 Astra 0.6.0)."""
import sys, json
sys.path.insert(0, "recheck/abundances/code")
import numpy as np, pandas as pd
from ctl import absmag, select, compare, trend_resid

B = "recheck/abundances"
SID = 817780125554614912
STAR = {"payne": dict(teff=6076.3843, logg=4.675756, fe_h=-0.11558782, snr=124.295, c_h=-0.008750575, e_c_h=0.11629494,
                      n_h=1.0100051, e_n_h=0.15199648, o_h=-0.5190279, e_o_h=0.20439254, na_h=0.27582946, e_na_h=0.5195011,
                      mg_h=-0.08984392),
        "astronn": dict(teff=5850.928, logg=4.3731956, fe_h=-0.07546904, snr=124.295, c_h=0.16528672, e_c_h=0.054146174,
                        n_h=0.38413003, e_n_h=0.1306932, o_h=-0.010742356, e_o_h=0.047231656, na_h=0.06394393, e_na_h=0.16074172,
                        mg_h=-0.019158222)}
res = {}
for name in ["payne", "astronn"]:
    pool = pd.read_csv(f"{B}/q/ctl_{name}_pool.csv", skiprows=1)
    pool = pool.replace(-9999, np.nan)
    pool["MG"] = absmag(pool.g_mag, pool.plx); pool["BPRP"] = pool.bp_mag - pool.rp_mag
    srow = pool[pool.gaia_dr3_source_id == SID]
    s = pd.Series(STAR[name])
    s["MG"] = 5.399; s["BPRP"] = 0.768
    ctl = pool[pool.gaia_dr3_source_id != SID].sort_values("snr", ascending=False).drop_duplicates("gaia_dr3_source_id")
    ctl = ctl[(ctl.flag_bad == 0) | (ctl.flag_bad == False)]
    sub, win = select(ctl, s, "teff", "fe_h", "snr")
    norm = sub[np.abs(sub.dMG) < 0.3]; subms = sub[sub.dMG > 0.5]
    print("==", name, "star in pool rows:", len(srow), "windows", win, "normal", len(norm), "subMS", len(subms))
    out = []
    for q, col in [("[C/Fe]", "c_h"), ("[N/Fe]", "n_h"), ("[O/Fe]", "o_h"), ("[Na/Fe]", "na_h"), ("[Mg/Fe]", "mg_h")]:
        x = s[col] - s.fe_h; ex = s.get("e_" + col, np.nan)
        c = (norm[col] - norm.fe_h).values
        r = compare(x, ex, c, qname=q)
        cs = (subms[col] - subms.fe_h).dropna()
        r["subms_n"] = int(len(cs)); r["subms_median"] = float(np.median(cs)) if len(cs) else None
        tmp = norm.copy(); tmp["q"] = norm[col] - norm.fe_h
        r["trend"] = trend_resid(tmp, "q", x, s, ["teff", "logg", "fe_h", "snr"])
        out.append(r)
    r = compare(s.logg, np.nan, norm.logg.values, qname="logg"); out.append(r)
    for t in out:
        tr = t.get("trend")
        print(f'{t["q"]:8s} star={t.get("star", np.nan):+.3f}±{t.get("err", 0):.3f} med={t.get("median", np.nan):+.3f} '
              f'[{t.get("p16", np.nan):+.3f},{t.get("p84", np.nan):+.3f}] pct={t.get("pct", np.nan):5.1f} '
              f'nb={t.get("n_beyond")}/{t["n"]} p={t.get("p_emp", np.nan):.4f} z={t.get("z", np.nan):+.2f} {t["verdict"]} '
              f'| subMS n={t.get("subms_n")} med={t.get("subms_median")}'
              + (f' | resid={tr["star_resid"]:+.3f} [{tr["resid_p16"]:+.3f},{tr["resid_p84"]:+.3f}] nb={tr["n_beyond"]}' if tr else ""))
    res[name] = dict(windows=win, n_norm=len(norm), n_subms=len(subms), tests=out)
json.dump(res, open(f"{B}/q/res_apogee_alt_S1.json", "w"), indent=1, default=float)
