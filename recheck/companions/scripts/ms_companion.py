"""Hidden main-sequence companion from Gaia+AllWISE colours vs a control sample (CRITERIA sec 4, as amended in LOG).
Companion photometry: empirical 40-pc main sequence (Gaia DR3 x AllWISE, RUWE<1.2) as a function of M_G.
Mass of the companion: Mann+2019 M_Ks-mass relation (n=5 polynomial; 0.075-0.70 Msun) with M_Ks = M_W1 + (Ks-W1),
Ks-W1 from Pecaut & Mamajek (2013) as a function of BP-RP-like temperature (approximated here as 0.05-0.20 mag:
0.05 for M_W1<4, rising linearly to 0.20 at M_W1=8); above 0.70 Msun log-linear interpolation to the primary
(0.9 Msun at the target's own M_Ks). Approximations stated in RESULTS.
"""
import json, numpy as np, pandas as pd
D = "recheck/companions/"
rob = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))
ir = json.load(open(D + "out/ir_targets.json"))
NM = {'T': 1247688175582546688, 'S1': 817780125554614912, 'S2': 369906845803082880, 'S3': 4991372058087030144, 'S4': 5040370900425205760}
dr3 = {}
# DR3 photometry of the targets (same system as control); fetched in nb10dr3 files lacks BP/RP mags -> use ms-style query file
tg = pd.read_csv(D + "dl/ir/targets_dr3.csv").set_index("source_id")
ctrl = pd.concat([pd.read_csv(D + "dl/ir/ctrl.csv"), pd.read_csv(D + "dl/ir/ctrl_blue.csv")], ignore_index=True)
ok = ctrl.wise_qual.str[:2].eq("AA") & ctrl.cc_flags.str[:2].eq("00") & (ctrl.ext_flag == 0) & (ctrl.w1mpro_error < 0.05) & (ctrl.w2mpro_error < 0.05)
ctrl = ctrl[ok].copy()
ctrl["MG"] = ctrl.phot_g_mean_mag + 5 * np.log10(ctrl.parallax / 100)
ms = pd.read_csv(D + "dl/ir/ms50.csv")
ms = ms[ms.wise_qual.str[:2].eq("AA") & ms.cc_flags.str[:2].eq("00") & (ms.ext_flag == 0)].copy()
ms["MG"] = ms.phot_g_mean_mag + 5 * np.log10(ms.parallax / 100)
for b, col in [("BP", "phot_bp_mean_mag"), ("RP", "phot_rp_mean_mag"), ("W1", "w1mpro"), ("W2", "w2mpro")]:
    ms["M" + b] = ms[col] + 5 * np.log10(ms.parallax / 100)
# main-sequence locus: median M_x in 0.25-mag bins of M_G, single-star sequence (reject > 0.75 mag above locus via iterating on BP-RP)
bins = np.arange(4.0, 13.01, 0.25)
loc = []
for lo in bins:
    s = ms[(ms.MG >= lo) & (ms.MG < lo + 0.25)]
    if len(s) < 8: continue
    # keep stars near the modal colour (removes subdwarfs / binaries / WDs)
    c0 = np.median(s.bp_rp); s = s[np.abs(s.bp_rp - c0) < 3 * max(rob(s.bp_rp), 0.02)]
    loc.append([lo + 0.125, np.median(s.MBP), np.median(s.MRP), np.median(s.MW1), np.median(s.MW2), len(s)])
loc = np.array(loc)
def comp_mags(MG):
    return {b: np.interp(MG, loc[:, 0], loc[:, i]) for i, b in [(1, "BP"), (2, "RP"), (3, "W1"), (4, "W2")]} | {"G": MG}
a = [-0.642, -0.208, -8.43e-4, 7.87e-3, 1.42e-4, -2.13e-4]
def mass_from_MKs(MKs):
    x = MKs - 7.5
    return 10 ** sum(ai * x ** i for i, ai in enumerate(a))
def ks_w1(MW1):
    return np.clip(0.05 + (MW1 - 4) * 0.0375, 0.05, 0.20)
res = {}
for nm, sid in NM.items():
    r = tg.loc[sid]
    plx = r.parallax  # DR3 parallax for consistency with DR3 photometry
    DM = -5 * np.log10(plx / 100)
    aw = ir[nm]["allwise"][0]
    W1, eW1, W2, eW2 = float(aw["W1mag"]), float(aw["e_W1mag"]), float(aw["W2mag"]), float(aw["e_W2mag"])
    obs = dict(G=r.phot_g_mean_mag, BP=r.phot_bp_mean_mag, RP=r.phot_rp_mean_mag, W1=W1, W2=W2)
    MKs_prim = W1 - DM + ks_w1(W1 - DM)
    # control relation near the target colour: local linear fits vs BP-RP
    def ctrl_fit(colour, q):
        s = ctrl[np.abs(ctrl.bp_rp - colour) < 0.03]
        y = q(s); p = np.polyfit(s.bp_rp, y, 1); rr = y - np.polyval(p, s.bp_rp)
        return np.polyval(p, colour), rob(rr), len(s)
    tests = {"G-W1": lambda s: s.phot_g_mean_mag - s.w1mpro, "G-W2": lambda s: s.phot_g_mean_mag - s.w2mpro,
             "W1-W2": lambda s: s.w1mpro - s.w2mpro, "MG": lambda s: s.MG}
    def colours(m):  # m: apparent mags dict
        return {"G-W1": m["G"] - m["W1"], "G-W2": m["G"] - m["W2"], "W1-W2": m["W1"] - m["W2"], "MG": m["G"] - DM}, m["BP"] - m["RP"]
    errs = {"G-W1": eW1, "G-W2": eW2, "W1-W2": np.hypot(eW1, eW2), "MG": 0.01}
    # observed residuals
    c_obs, bprp_obs = colours(obs)
    base = {}
    for k, q in tests.items():
        pred, sc, n = ctrl_fit(bprp_obs, q)
        base[k] = dict(obs=float(c_obs[k]), pred=float(pred), scatter=float(sc), n_ctrl=int(n), z=float((c_obs[k] - pred) / np.hypot(sc, errs[k])))
    # scan companion M_G
    rows = []
    for MGc in np.arange(12.5, 4.0, -0.05):
        cm = comp_mags(MGc)
        fc = {b: 10 ** (-0.4 * (cm[b] + DM)) for b in cm}
        fo = {b: 10 ** (-0.4 * obs[b]) for b in obs}
        if any(fc[b] >= 0.98 * fo[b] for b in obs):
            break
        prim = {b: -2.5 * np.log10(fo[b] - fc[b]) for b in obs}   # primary alone = observed minus companion
        c_p, bprp_p = colours(prim)
        if not (0.53 <= bprp_p <= 0.875):
            rows.append(dict(MGc=float(MGc), stop="primary-alone BP-RP %.3f outside control range" % bprp_p)); break
        zp, shift = {}, {}
        for k, q in tests.items():
            pred, sc, n = ctrl_fit(bprp_p, q)
            zp[k] = float((c_p[k] - pred) / np.hypot(sc, errs[k]))
            pred0, sc0, _ = ctrl_fit(bprp_obs, q)
            shift[k] = float(((c_obs[k] - pred0) - (c_p[k] - pred)) / np.hypot(sc, errs[k]))
        MW1c = cm["W1"]; MKs_c = MW1c + ks_w1(MW1c)
        if MKs_c >= 4.0:
            mass = mass_from_MKs(MKs_c)
        else:  # log-linear between (MKs=4.0, Mann) and the primary (0.9 Msun at its own M_Ks)
            m4 = mass_from_MKs(4.0); fr = (4.0 - MKs_c) / (4.0 - MKs_prim)
            mass = 10 ** (np.log10(m4) + fr * (np.log10(0.9) - np.log10(m4)))
        rows.append(dict(MGc=float(MGc), mass=float(mass), dG=float(prim["G"] - obs["G"]), z_primary=zp, z_shift=shift))
    def maxhidden(key):
        pass
        # most massive companion that passes AND all lighter ones pass (contiguous from faint end)
        best = None
        for r_ in rows:
            if "stop" in r_: best = dict(best or {}, stopped=r_["stop"]); break
            if not all(abs(v) <= 3 for v in r_[key].values()): break
            best = r_
        return best
    for r_ in rows:
        if "z_primary" in r_: r_["z_primary_colours"] = {k: v for k, v in r_["z_primary"].items() if k != "MG"}
    bp = maxhidden("z_primary"); bs = maxhidden("z_shift"); bc = maxhidden("z_primary_colours")
    res[nm] = dict(base=base, M_G_obs=float(c_obs["MG"]), bprp=float(bprp_obs), MKs_primary=float(MKs_prim),
                   max_hidden_primary_test=bp, max_hidden_shift_test=bs, max_hidden_primary_colours_only=bc, scan=rows)
    print(nm, "baseline z:", {k: round(v["z"], 2) for k, v in base.items()}, "n_ctrl", base["G-W1"]["n_ctrl"])
    for lab, b, key in [("primary-alone test (incl. M_G)", bp, "z_primary"), ("shift test", bs, "z_shift"), ("primary-alone, colours only", bc, "z_primary_colours")]:
        if b and "MGc" in b: print(f"   {lab}: max hidden companion M_G={b['MGc']:.2f} mass~{b['mass']:.2f} Msun (dG={b['dG']:+.2f})  z={ {k: round(v,1) for k,v in b[key].items()} } {b.get('stopped','')}")
        else: print(f"   {lab}: {b}")
json.dump(res, open(D + "out/ms_companion.json", "w"), indent=1, default=float)
