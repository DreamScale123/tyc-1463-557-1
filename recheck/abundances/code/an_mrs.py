"""T, S1, S2 vs LAMOST DR11 MRS CNN (label transfer from APOGEE) controls."""
import sys, json
sys.path.insert(0, "recheck/abundances/code")
import numpy as np, pandas as pd
from ctl import absmag, select, compare, trend_resid, ridge_fit2, add_dmg, select2

B = "recheck/abundances"
pool = pd.concat([pd.read_csv(f"{B}/q/mrs_pool_cool.csv"), pd.read_csv(f"{B}/q/mrs_pool_warm.csv")], ignore_index=True)
g = pd.read_csv(f"{B}/q/mrs_pool_gaia.csv")
pool = pool[pool.Band == "B"].dropna(subset=["GaiaDR3"])
pool["GaiaDR3"] = pool.GaiaDR3.astype(np.int64)
pool = pool.merge(g, left_on="GaiaDR3", right_on="source_id", how="inner")
pool = pool[(pool.parallax > 2) & (pool.parallax / pool.parallax_error > 10) & (pool.ruwe < 1.4)]
pool["MG"] = absmag(pool.phot_g_mean_mag, pool.parallax); pool["BPRP"] = pool.bp_rp
pool = pool.rename(columns={"[Fe/H]cnn": "feh", "[C/Fe]": "cfe", "[N/Fe]": "nfe", "[Mg/Fe]": "mgfe", "[Si/Fe]": "sife",
                            "[Ca/Fe]": "cafe", "[Ni/Fe]": "nife", "Teffcnn": "teff", "loggcnn": "logg"})
q0 = pool.drop_duplicates("GaiaDR3").dropna(subset=["MG", "BPRP", "feh"])
COEF = ridge_fit2(q0.BPRP.values, q0.feh.values, q0.MG.values)
print("ridge coef", COEF)
pool = add_dmg(pool, COEF, fcol="feh")
IDS = {"T": 1247688175582546688, "S1": 817780125554614912, "S2": 369906845803082880}
res = {}
allrows = []
for name, sid in IDS.items():
    srows = pool[pool.GaiaDR3 == sid].drop_duplicates(subset=["Obs.Date", "snr"])
    ctl_all = pool[~pool.GaiaDR3.isin(IDS.values())]
    print(f"===== {name}: {len(srows)} epochs in pool")
    res[name] = []
    for _, s in srows.iterrows():
        # one spectrum per control star: the one closest in S/N to the star's
        c1 = ctl_all.assign(ds=np.abs(np.log(ctl_all.snr / s.snr))).sort_values("ds").drop_duplicates("GaiaDR3")
        sub, win = select2(c1, s, "teff", "feh", "snr"); win["ridge"] = [float(c) for c in COEF]
        norm = sub[np.abs(sub.dMG) < 0.3]; subms = sub[sub.dMG > 0.5]
        sdmg = s.dMG
        print(f'-- epoch {s["Obs.Date"]} snr={s.snr:.0f} teff={s.teff:.0f} logg={s.logg:.2f} feh={s.feh:+.3f} dMG={sdmg:+.2f}; windows {win}; normal={len(norm)} subMS={len(subms)}')
        ep = dict(epoch=s["Obs.Date"], snr=float(s.snr), teff=float(s.teff), logg=float(s.logg), feh=float(s.feh), dMG=float(sdmg),
                  windows=win, n_norm=len(norm), n_subms=len(subms), tests=[])
        for q, col in [("[C/Fe]", "cfe"), ("[N/Fe]", "nfe"), ("[Mg/Fe]", "mgfe"), ("[Si/Fe]", "sife"), ("[Ca/Fe]", "cafe"),
                       ("[Ni/Fe]", "nife"), ("logg_cnn", "logg"), ("logg_lasp", "logglasp"), ("alpha_cnn", "alphacnn")]:
            r = compare(s[col], np.nan, norm[col].values, qname=q)
            cs = subms[col].dropna()
            r["subms_n"] = int(len(cs)); r["subms_median"] = float(np.median(cs)) if len(cs) else None
            if q.startswith("["):
                r["trend"] = trend_resid(norm, col, s[col], s, ["teff", "logg", "feh", "snr"])
            ep["tests"].append(r)
            tr = r.get("trend")
            print(f'  {q:9s} star={r.get("star", np.nan):+.3f} med={r.get("median", np.nan):+.3f} [{r.get("p16", np.nan):+.3f},{r.get("p84", np.nan):+.3f}] '
                  f'pct={r.get("pct", np.nan):5.1f} nb={r.get("n_beyond")}/{r["n"]} p={r.get("p_emp", np.nan):.4f} z={r.get("z", np.nan):+.2f} {r["verdict"]} '
                  f'| subMS med={r["subms_median"] if r["subms_median"] is None else round(r["subms_median"],3)}'
                  + (f' | resid={tr["star_resid"]:+.3f} [{tr["resid_p16"]:+.3f},{tr["resid_p84"]:+.3f}] nb={tr["n_beyond"]}' if tr else ""))
            allrows.append(dict(target=name, survey="LAMOST DR11 MRS CNN", epoch=s["Obs.Date"], **{k: v for k, v in r.items() if k != "trend"}))
        res[name].append(ep)
json.dump(res, open(f"{B}/q/res_mrs.json", "w"), indent=1, default=float)
pd.DataFrame(allrows).to_csv(f"{B}/q/res_mrs_tests.csv", index=False)
