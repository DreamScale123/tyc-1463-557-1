"""S1 vs APOGEE DR19 (Astra 0.6.0) ASPCAP controls."""
import sys, json, io
sys.path.insert(0, "recheck/abundances/code")
import numpy as np, pandas as pd
from ctl import absmag, select, compare, trend_resid, ridge_fit2, add_dmg, select2

B = "recheck/abundances"
pool = pd.read_csv(f"{B}/q/ctl_aspcap_pool.csv", skiprows=1)
for c in pool.columns:
    if pool[c].dtype == object and c not in ("telescope", "release", "short_grid_name"):
        pool[c] = pd.to_numeric(pool[c], errors="coerce")
pool = pool.replace(-9999, np.nan)
pool["MG"] = absmag(pool.g_mag, pool.plx)
pool["BPRP"] = pool.bp_mag - pool.rp_mag
# star S1 row
star = pool[pool.gaia_dr3_source_id == 817780125554614912]
print("star rows in pool:", len(star))
s = star.iloc[0].copy()
ctl_all = pool[pool.gaia_dr3_source_id != 817780125554614912]
# one row per star: keep highest S/N row per gaia id
ctl_all = ctl_all.sort_values("snr", ascending=False).drop_duplicates("gaia_dr3_source_id")
OLD = len(sys.argv) > 1 and sys.argv[1] == "old"
if OLD:
    sub, win = select(ctl_all, s, "teff", "fe_h", "snr")
else:
    q0 = ctl_all.dropna(subset=["MG", "BPRP", "fe_h"])
    coef = ridge_fit2(q0.BPRP.values, q0.fe_h.values, q0.MG.values)
    ctl_all = add_dmg(ctl_all, coef, fcol="fe_h")
    sub, win = select2(ctl_all, s, "teff", "fe_h", "snr")
    win["ridge"] = [float(c) for c in coef]
    print("ridge coef", coef)
print("windows", win, "matched pool", len(sub))
good = sub[(sub.flag_bad == 0) | (sub.flag_bad == False)]
norm = good[np.abs(good.dMG) < 0.3]
subms = good[good.dMG > 0.5]
print("normal-luminosity controls", len(norm), "sub-MS (dMG>0.5)", len(subms))
# star's own dMG relative to the same locus
s_dMG = (s.MG - np.polyval(win["locus"], s.BPRP)) if OLD else (s.MG - (coef[0] + coef[1]*s.BPRP + coef[2]*s.fe_h))
print("S1 MG %.3f BPRP %.3f dMG %.3f" % (s.MG, s.BPRP, s_dMG))
out = {"pipeline": "SDSS DR19 Astra 0.6.0 ASPCAP (aspcap_apogee_star)", "star": "S1",
       "star_params": {k: (float(s[k]) if pd.notna(s[k]) else None) for k in ["teff", "logg", "fe_h", "snr", "v_sini", "c_m_atm", "n_m_atm", "result_flags", "MG", "BPRP"]},
       "star_dMG": float(s_dMG), "windows": win, "n_norm": len(norm), "n_subms": len(subms), "tests": []}
qs = {"[C/Fe]": ("c_h", "e_c_h", "c_h_flags"), "[N/Fe]": ("n_h", "e_n_h", "n_h_flags"),
      "[O/Fe]": ("o_h", "e_o_h", "o_h_flags"), "[Na/Fe]": ("na_h", "e_na_h", "na_h_flags"),
      "[Ce/Fe]": ("ce_h", "e_ce_h", "ce_h_flags"), "[Nd/Fe]": ("nd_h", "e_nd_h", "nd_h_flags"),
      "[Mg/Fe]": ("mg_h", "e_mg_h", None)}
for q, (col, ecol, fcol) in qs.items():
    def xfe(df):
        return df[col] - df["fe_h"]
    x = s[col] - s["fe_h"]; ex = s[ecol]
    m = norm[fcol] == 0 if fcol else np.ones(len(norm), bool)
    c = xfe(norm[m])
    r = compare(x, ex, c.values, qname=q)
    ms = subms[fcol] == 0 if fcol else np.ones(len(subms), bool)
    cs = xfe(subms[ms]).dropna()
    r["subms_n"] = int(len(cs)); r["subms_median"] = float(np.median(cs)) if len(cs) else None
    tmp = norm[m].copy(); tmp["q"] = c
    tr = trend_resid(tmp, "q", x, s, ["teff", "logg", "fe_h", "snr"])
    r["trend"] = tr
    out["tests"].append(r)
for q, col in [("[C/M]atm", "c_m_atm"), ("[N/M]atm", "n_m_atm"), ("logg", "logg"), ("vsini", "v_sini"), ("[alpha/M]", "alpha_m_atm"), ("[Fe/H]", "fe_h")]:
    c = norm[col].values
    r = compare(s[col], np.nan, c, qname=q)
    cs = subms[col].dropna()
    r["subms_n"] = int(len(cs)); r["subms_median"] = float(np.median(cs)) if len(cs) else None
    out["tests"].append(r)
# how logg of controls depends on dMG (does ASPCAP see sub-luminosity?)
g = good.dropna(subset=["logg", "dMG"])
coef = np.polyfit(g.dMG, g.logg, 1)
out["logg_vs_dMG_slope"] = float(coef[0])
for t in out["tests"]:
    tr = t.get("trend")
    print(f'{t["q"]:10s} star={t.get("star", np.nan):+.3f}±{t.get("err", 0):.3f} med={t.get("median", np.nan):+.3f} '
          f'[{t.get("p16", np.nan):+.3f},{t.get("p84", np.nan):+.3f}] pct={t.get("pct", np.nan):5.1f} '
          f'n_beyond={t.get("n_beyond")}/{t["n"]} p={t.get("p_emp", np.nan):.4f} z={t.get("z", np.nan):+.2f} {t["verdict"]} '
          f'| subMS n={t.get("subms_n")} med={t.get("subms_median")}'
          + (f' | resid={tr["star_resid"]:+.3f} [{tr["resid_p16"]:+.3f},{tr["resid_p84"]:+.3f}] nb={tr["n_beyond"]} rho={ {k: round(v,2) for k,v in tr["spearman"].items()} }' if tr else ""))
print("logg vs dMG slope in matched pool:", coef)
json.dump(out, open(f"{B}/q/res_aspcap_S1{'_oldlocus' if OLD else ''}.json", "w"), indent=1, default=float)
