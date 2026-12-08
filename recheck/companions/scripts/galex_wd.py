"""Hidden white dwarf from GALEX (CRITERIA sec 3).
Photosphere prediction: NUV-G vs BP-RP from Gaia DR3 control stars in the same GALEX fields (AIS rows, own
cross-match within 3", reddening differences removed with A_NUV - A_G = 4.9 E(B-V) [SFD values from GALEX table]).
Tile limits: empirical, from the same tile's catalogue (magnitude where the median error reaches 0.217 mag = 5 sigma).
WD fluxes (0.6 Msun, R = 0.0128 Rsun): faintest (most conservative) of (a) empirical median of 49 real nearby
0.55-0.65 Msun WDs (Gentile Fusillo+2021 Teff, GUVcat AIS), (b) Tlusty DA models (>=16 kK), (c) blackbody.
"""
import json, sys, numpy as np, pandas as pd
sys.path.insert(0, "recheck/companions/scripts")
from wd import wd_mags
D = "recheck/companions/"
rob = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))
F = lambda m: 10 ** (-0.4 * m)
STARS = {"T": (206.446744, 18.25126, 1247688175582546688), "S1": (139.604269, 43.503156, 817780125554614912),
         "S3": (2.840665, -44.628932, 4991372058087030144), "S4": (21.87013, -24.063348, 5040370900425205760)}
dr4 = pd.read_csv(D + "dl/gaia/dr4_gaia_source.csv").set_index("source_id")
cal = np.load(D + "out/wd_calib_table.npy")   # Teff, mass, M_NUV_obs, model, BB, M_FUV_obs, model, BB, M_G...
# empirical M_NUV(Teff), M_FUV(Teff): linear in log Teff, robust (iterative 3-sigma clip)
def robfit(x, y):
    m = np.isfinite(y)
    for _ in range(5):
        p = np.polyfit(x[m], y[m], 1); r = y - np.polyval(p, x)
        s = rob(r[m]); m = np.isfinite(y) & (np.abs(r) < 3 * s)
    return p, s, int(m.sum())
lt = np.log10(cal[:, 0])
pN, sN, nN = robfit(lt, cal[:, 2]); pF, sF, nF = robfit(lt, cal[:, 5])
def wd_abs(T):
    m = wd_mags(T, 10.0, True); b = wd_mags(T, 10.0, False)
    emp_ok = 9000 <= T <= 24000
    nuv = [m["NUV"], b["NUV"]] + ([np.polyval(pN, np.log10(T))] if emp_ok else [])
    fuv = [m["FUV"], b["FUV"]] + ([np.polyval(pF, np.log10(T))] if emp_ok else [])
    return max(nuv), max(fuv), dict(model_nuv=m["NUV"], bb_nuv=b["NUV"], emp_nuv=np.polyval(pN, np.log10(T)) if emp_ok else None,
                                    model_fuv=m["FUV"], bb_fuv=b["FUV"], emp_fuv=np.polyval(pF, np.log10(T)) if emp_ok else None)
res = {"empirical_fit": dict(nuv=pN.tolist(), nuv_scatter=sN, n_nuv=nN, fuv=pF.tolist(), fuv_scatter=sF, n_fuv=nF)}
for nm, (ra, dec, sid) in STARS.items():
    a = json.load(open(D + f"dl/galex/cone_{nm}.json"))["data"]
    g = pd.read_csv(D + f"dl/galex/gaia_{nm}.csv")
    G = pd.DataFrame(a)
    G = G[G.survey == "AIS"]
    # own cross-match (3"), Gaia positions moved back to 2007.0
    dt = 2007.0 - 2016.0
    gra = g.ra + g.pmra * dt / 3.6e6 / np.cos(np.radians(g.dec)); gde = g.dec + g.pmdec * dt / 3.6e6
    rows = []
    for i in range(len(g)):
        d = np.hypot((G.ra - gra.iloc[i]) * np.cos(np.radians(gde.iloc[i])), G.dec - gde.iloc[i]) * 3600
        j = np.argmin(d.values)
        if d.values[j] < 3:
            r = G.iloc[j]
            rows.append(dict(source_id=g.source_id.iloc[i], G=g.phot_g_mean_mag.iloc[i], bprp=g.bp_rp.iloc[i], plx=g.parallax.iloc[i],
                             nuv=r.nuv_mag, enuv=r.nuv_magerr, fuv=r.fuv_mag, efuv=r.fuv_magerr, ebv=r.e_bv, art=r.nuv_artifact, fov=r.fov_radius, sep=d.values[j]))
    X = pd.DataFrame(rows)
    tgt = X[X.source_id == sid]
    C = X[(X.source_id != sid) & (X.nuv > 0) & (X.enuv > 0) & (X.enuv < 0.15) & (X.fov < 0.55) & (X.nuv > 13.5)]
    C = C.assign(c=C.nuv - C.G - 4.9 * C.ebv)
    p = np.polyfit(C.bprp, C.c, 1); rr = C.c - np.polyval(p, C.bprp)
    m = np.abs(rr) < 4 * rob(rr); p = np.polyfit(C.bprp[m], C.c[m], 1); rr = C.c - np.polyval(p, C.bprp); sc = rob(rr)
    # target measurement: the catalogue row(s) at the target from the small cone (all surveys); AIS row used for consistency
    tcat = [r for r in json.load(open(D + f"dl/galex/cat_{nm}.json"))["data"] if r["distance_arcmin"] < 0.05]
    k = dr4.loc[sid]
    G_t, bprp_t = k.phot_g_mean_mag, k.bp_rp
    ebv = tcat[0]["e_bv"]
    pred = G_t + np.polyval(p, bprp_t) + 4.9 * ebv
    meas = [(r["survey"], r["nuv_mag"], r["nuv_magerr"], r["fuv_mag"], r["fuv_magerr"], r["nuv_exptime"], r["fuv_exptime"], r["fov_radius"], r["nuv_artifact"]) for r in tcat]
    # adopt the deepest NUV measurement (smallest error)
    best = min([x for x in meas if x[1] > 0], key=lambda x: x[2])
    nuv, enuv = best[1], best[2]
    sig_m = np.hypot(sc, enuv)
    z = (pred - nuv) / sig_m    # positive = brighter than predicted (excess)
    Fo, Fp = F(nuv), F(pred); sF_ = 0.921 * sig_m * Fp
    fwd_correct = max(Fo - Fp, 0) + 3 * sF_          # physically correct: observed = photosphere + WD
    fwd_wording = max(Fp - Fo, 0) + 3 * sF_          # CRITERIA wording (logged as a slip); kept for the conservative choice
    fwd_max = max(fwd_correct, fwd_wording, Fo - Fp + 3 * sF_)
    # FUV: detected? else tile limit from catalogue: magnitude where median FUV error = 0.217
    fuv_det = [x for x in meas if x[3] > 0]
    def tile_limit(band):
        col, ecol, ex = (f"{band}_mag", f"{band}_magerr", f"{band}_exptime")
        # use the measurement row with the longest exposure in this band (FUV may be absent in the deepest NUV visit)
        src = max(meas, key=lambda x: x[6] if band == "fuv" else x[5])
        texp = src[6] if band == "fuv" else src[5]
        T_ = pd.DataFrame(a); T_ = T_[(T_.survey == src[0]) & (np.abs(T_[ex] - texp) < 1) & (T_[col] > 0) & (T_[ecol] > 0)]
        bins = np.arange(16, 25, 0.25); med = []
        for lo in bins:
            s = T_[(T_[col] >= lo) & (T_[col] < lo + 0.25)]
            med.append(np.median(s[ecol]) if len(s) >= 5 else np.nan)
        med = np.array(med); ok = np.isfinite(med)
        lim = np.interp(0.217, med[ok], bins[ok] + 0.125) if ok.sum() > 3 and np.nanmax(med) >= 0.217 else np.nan
        return float(lim), float(texp), int(len(T_))
    fuv_lim, fuv_texp, n_t = tile_limit("fuv")
    nuv_lim, nuv_texp, n_tn = tile_limit("nuv")
    if fuv_det:
        fd = min(fuv_det, key=lambda x: x[4]); Ffuv_max = F(fd[3]) * (1 + 3 * 0.921 * fd[4]); fuv_note = f"detected {fd[3]:.2f}+-{fd[4]:.2f} ({fd[0]})"
    else:
        Ffuv_max = F(fuv_lim) if np.isfinite(fuv_lim) else np.nan; fuv_note = f"not detected; tile 5-sigma limit {fuv_lim:.2f} (exp {fuv_texp:.0f} s, from {n_t} tile sources)"
    dist = 1000 / k.parallax
    hott, hott_nuv, hott_fuv = None, None, None
    scan = []
    for T in np.arange(6000, 60001, 250):
        Mn, Mf, det = wd_abs(T)
        DM = 5 * np.log10(dist) - 5
        fn, ff = F(Mn + DM), F(Mf + DM)
        okn = fn <= fwd_max; okf = (not np.isfinite(Ffuv_max)) or ff <= Ffuv_max
        scan.append((float(T), float(Mn + DM), float(Mf + DM), bool(okn), bool(okf)))
        if okn and hott_nuv is None or (okn and hott_nuv is not None and scan[-2][3]): hott_nuv = T if okn else hott_nuv
    # hottest T such that all cooler T also hide (contiguous)
    def hottest(idx):
        h = None
        for s in scan:
            if s[idx]: h = s[0]
            else: break
        return h
    hN = hottest(3); hF = hottest(4)
    both = None
    for s in scan:
        if s[3] and s[4]: both = s[0]
        else: break
    res[nm] = dict(n_ctrl=int(len(C)), ctrl_fit=p.tolist(), ctrl_scatter=float(sc), ebv=ebv, measurements=meas, adopted_nuv=nuv, adopted_err=enuv,
                   adopted_survey=best[0], predicted_nuv=float(pred), z_excess=float(z), F_obs_over_pred=float(Fo / Fp),
                   nuv_tile_limit=nuv_lim, fuv=fuv_note, hottest_hidden_nuv=hN, hottest_hidden_fuv=hF, hottest_hidden_both=both,
                   dist_pc=float(dist))
    print(f"{nm}: ctrl n={len(C)} scatter {sc:.2f} | NUV {nuv:.2f}+-{enuv:.3f} ({best[0]}) pred {pred:.2f} -> excess z={z:+.2f} (F_obs/F_pred={Fo/Fp:.2f}) | NUV tile lim {nuv_lim:.2f} | FUV {fuv_note}")
    print(f"     hottest hidden 0.6 Msun WD: NUV-only {hN} K, FUV-only {hF} K, both {both} K (d={dist:.0f} pc)")
# S2: no GALEX coverage
res["S2"] = dict(note="no GALEX observation covers this position (MAST CAOM cone and GALEX catalogue cone both empty)")
json.dump(res, open(D + "out/galex_wd.json", "w"), indent=1, default=float)
for T in [10000, 12000, 14000, 16000, 18000, 20000, 25000]:
    Mn, Mf, det = wd_abs(T); print(T, f"adopted M_NUV {Mn:.2f} M_FUV {Mf:.2f}", {k: (round(v, 2) if v is not None else None) for k, v in det.items()})
