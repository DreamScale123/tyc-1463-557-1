"""Stage 4: proxies for CN strength for stars without a blue spectrum (rules in CRITERIA.md, Stage 4), and the residue list.
Inputs: out/stars_s2.csv, data/viz_xp.csv, data/viz_gsp.csv, data/viz_gaia.csv, recheck_abund MRS pool, metalcheck parent/per-star.
Outputs: out/stage4.json, out/proxy_table.csv, residue.csv"""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W = "."; AG = "WORKDIR/agents"
st = pd.read_csv(f"{W}/out/stars_s2.csv").set_index("sid")
FIVE = {"T": 1247688175582546688, "S1": 817780125554614912, "S2": 369906845803082880, "S3": 4991372058087030144, "S4": 5040370900425205760}
ms = pd.read_csv(f"{AG}/metalcheck/metalcheck_per_star.csv").set_index("source_id")
par = pd.read_pickle(f"{AG}/metalcheck/data/parent.pkl").set_index("source_id")
# five: parameters. LAMOST MRS (T, S2), LAMOST LRS (S1), GALEX-based [Fe/H] for S3/S4 (metalcheck). Teff: recheck_abund spectroscopic/colour values.
five = pd.DataFrame(dict(name=list(FIVE), sid=list(FIVE.values()))).set_index("sid")
five["feh"] = [-0.20, -0.176, -0.253, 0.28, -0.145]
five["feh_alt"] = [-0.285, -0.14, -0.253, -0.157, -0.283]       # GALEX (T,S1), LAMOST (S2), Pristine dwarf (S3,S4)
five["teff"] = [5689, 5874, 5663, 5735, 5550]
five["bprp"] = [par.loc[i, "bp_rp"] for i in five.index]; five["G"] = [par.loc[i, "phot_g_mean_mag"] for i in five.index]
out = {}
# ---------- P1 XP synthetic photometry ----------
xp = pd.read_csv(f"{W}/data/viz_xp.csv").rename(columns={"Source": "sid"}).drop_duplicates("sid").set_index("sid")
import glob as _g
_ids = set(st.index) | set(FIVE.values()); _gl = []
for _f in _g.glob(f"{AG}/metalcheck/data/gspc/g_*.csv"):
    _d = pd.read_csv(_f, usecols=["source_id", "u_jkc_mag", "u_jkc_flux", "u_jkc_flux_error", "u_jkc_flag", "b_jkc_mag", "b_jkc_flag", "v_jkc_mag", "i_jkc_mag", "u_sdss_mag", "g_sdss_mag"])
    _gl.append(_d[_d.source_id.isin(_ids)])
_gs = pd.concat(_gl).rename(columns={"source_id": "sid", "u_jkc_mag": "Umag", "u_jkc_flux": "FU", "u_jkc_flux_error": "e_FU", "u_jkc_flag": "UFlag", "b_jkc_mag": "Bmag",
                                      "b_jkc_flag": "BFlag", "v_jkc_mag": "Vmag", "i_jkc_mag": "Imag", "u_sdss_mag": "umag", "g_sdss_mag": "gmag"}).drop_duplicates("sid").set_index("sid")
xp = pd.concat([xp, _gs[~_gs.index.isin(xp.index)]])
print("XP rows: VizieR", int((~xp.index.isin(_gs.index)).sum()), "+ metalcheck gspc", len(_gs))
gz = pd.read_csv(f"{W}/data/viz_gaia.csv").rename(columns={"Source": "sid"}).drop_duplicates("sid").set_index("sid")
for c in ["Umag", "Bmag", "Vmag", "Imag", "umag", "gmag", "FU", "e_FU", "UFlag", "BFlag"]: xp[c] = pd.to_numeric(xp[c], errors="coerce")
xp["UB"] = xp.Umag - xp.Bmag; xp["BV"] = xp.Bmag - xp.Vmag; xp["Q"] = xp.UB - 0.72 * xp.BV; xp["eU"] = 1.0857 * xp.e_FU / xp.FU
xp["ug"] = xp.umag - xp.gmag
xp = xp.join(gz[["BP-RP", "Gmag"]].apply(pd.to_numeric, errors="coerce"))
S = st.join(xp[["UB", "BV", "Q", "ug", "eU", "UFlag", "BP-RP", "Gmag"]], how="inner")
S = S[(S.UFlag == 1) & (S.Gmag < 15.5) & S.UB.notna()]
def X1(bprp, feh): x = bprp - 0.8; return np.c_[np.ones_like(x), x, x * x, feh, feh * x]
def X2(teff, feh): x = (np.asarray(teff) - 5800) / 300; return np.c_[np.ones_like(x), x, x * x, feh, feh * x]
ref = S[(S.set == "N") & S.cn_normal]
res = {}
for name, y, Xf, args in [("UB_at_BPRP", "UB", X1, ("BP-RP", "feh")), ("Q_at_Teff", "Q", X2, ("teff", "feh")), ("ug_at_BPRP", "ug", X1, ("BP-RP", "feh"))]:
    Xr = Xf(ref[args[0]].values, ref[args[1]].values); yr = ref[y].values; keep = np.isfinite(yr)
    for _ in range(4):
        cf, *_ = np.linalg.lstsq(Xr[keep], yr[keep], rcond=None); r = yr - Xr @ cf
        sd = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep]))); keep = np.isfinite(yr) & (np.abs(r) < 4 * sd)
    S[name] = S[y] - Xf(S[args[0]].values, S[args[1]].values) @ cf
    mem = S[S.cn_strong & S.set.isin(["F", "A"])]; nn = S[(S.set == "N") & S.cn_normal]
    allstrong = S[S.cn_strong]
    sep = (mem[name].mean() - nn[name].mean()) / np.sqrt(0.5 * (mem[name].var() + nn[name].var()))
    # correlation with CN excess over every measured star
    cc = np.corrcoef(S.CN3883_d[S.decidable], S[name][S.decidable])[0, 1]
    slope = np.polyfit(S.CN3883_d[S.decidable], S[name][S.decidable], 1)[0]
    # leave-one-out nearest-mean classification (members vs N)
    vals = pd.concat([mem[name].rename("v").to_frame().assign(lab=1), nn[name].rename("v").to_frame().assign(lab=0)])
    acc = []
    for i in range(len(vals)):
        o = vals.drop(vals.index[i]); m1 = o[o.lab == 1].v.mean(); m0 = o[o.lab == 0].v.mean()
        acc.append(int((abs(vals.v.iloc[i] - m1) < abs(vals.v.iloc[i] - m0)) == bool(vals.lab.iloc[i])))
    # five
    xf = xp.reindex(five.index)
    fv = {}
    for sid, r in five.iterrows():
        if pd.isna(xf.loc[sid, y]): fv[r["name"]] = None; continue
        a0 = r.bprp if args[0] == "BP-RP" else r.teff
        vals5 = {f"feh={fe:+.2f}": float(xf.loc[sid, y] - (Xf(np.array([a0]), np.array([fe])) @ cf)[0]) for fe in (r.feh, r.feh_alt)}
        fv[r["name"]] = dict(value=vals5, eU=float(xf.loc[sid, "eU"]))
    res[name] = dict(coef=list(map(float, cf)), sd_ref=float(sd), n_ref=int(len(ref)), n_members_in_table=int(len(mem)),
                     member_mean=float(mem[name].mean()), member_sd=float(mem[name].std()), member_median=float(mem[name].median()),
                     N_mean=float(nn[name].mean()), N_sd=float(nn[name].std()), n_N=int(len(nn)), separation_pooled_sd=float(sep),
                     loo_accuracy=float(np.mean(acc)), corr_with_dCN=float(cc), slope_per_mag_dCN=float(slope),
                     all_cnstrong_mean=float(allstrong[name].mean()), n_all_cnstrong=int(len(allstrong)), five=fv)
    print(name, json.dumps({k: v for k, v in res[name].items() if k != "coef"}, indent=1, default=float))
out["P1"] = res
S[["set", "D_star", "teff", "feh", "CN3883_d", "CN3883_s", "cn_strong", "cn_normal", "UB_at_BPRP", "Q_at_Teff", "ug_at_BPRP", "Gmag"]].to_csv(f"{W}/out/p1_xp_resid.csv")
# ---------- P2 GSP-Spec ----------
gs = pd.read_csv(f"{W}/data/viz_gsp.csv").rename(columns={"Source": "sid"}).drop_duplicates("sid").set_index("sid")
for c in ["[M/H]-S", "[N/Fe]-S", "b_[N/Fe]-S", "B_[N/Fe]-S", "logg-S", "Teff-S", "EWCN0"]: gs[c] = pd.to_numeric(gs[c], errors="coerce")
G2 = st.join(gs, how="inner"); G2["dlogg"] = G2["logg-S"] - G2.logg; G2["dteff"] = G2["Teff-S"] - G2.teff
p2 = {}
for grp, q in [("members(F+A cn_strong)", G2[G2.cn_strong & G2.set.isin(["F", "A"])]), ("F/A cn_normal", G2[G2.cn_normal & G2.set.isin(["F", "A"])]),
               ("N cn_normal", G2[(G2.set == "N") & G2.cn_normal]), ("N all", G2[G2.set == "N"])]:
    p2[grp] = dict(n=len(q), n_with_params=int(q["logg-S"].notna().sum()), dlogg_median=float(q.dlogg.median()), dlogg_p16_84=list(map(float, q.dlogg.quantile([0.16, 0.84]))),
                   dteff_median=float(q.dteff.median()), n_NFe=int(q["[N/Fe]-S"].notna().sum()), NFe_median=float(q["[N/Fe]-S"].median()) if q["[N/Fe]-S"].notna().any() else None,
                   frac_dlogg_lt_m0p5=float((q.dlogg.dropna() < -0.5).mean()) if q.dlogg.notna().any() else None, n_dlogg_lt_m0p5=int((q.dlogg < -0.5).sum()))
mm = G2[G2.cn_strong & G2.set.isin(["F", "A"])]
p2["members_rows"] = mm[["set", "CN3883_d", "teff", "logg", "Teff-S", "logg-S", "[M/H]-S", "[N/Fe]-S", "Flags"]].reset_index().to_dict("records")
g5 = gs.reindex(five.index); p2["five"] = {five.loc[i, "name"]: dict(teffS=g5.loc[i, "Teff-S"], loggS=g5.loc[i, "logg-S"], MHS=g5.loc[i, "[M/H]-S"], NFeS=g5.loc[i, "[N/Fe]-S"], flags=g5.loc[i, "Flags"]) for i in five.index}
out["P2"] = p2; print(json.dumps(p2, indent=1, default=str)[:4000])
# ---------- P3 LAMOST DR11 MRS CNN ----------
mr = pd.concat([pd.read_csv(f"{AG}/recheck_abund/q/mrs_pool_{t}.csv") for t in ("warm", "cool")])
mr = mr.dropna(subset=["GaiaDR3"]); mr["sid"] = mr.GaiaDR3.astype(np.int64)
vm = pd.read_csv(f"{W}/data/viz_mrs.csv", dtype={"GaiaDR3": "Int64"}).dropna(subset=["GaiaDR3"]); vm["sid"] = vm.GaiaDR3.astype(np.int64)
for c in ["[N/Fe]", "[C/Fe]", "[Fe/H]cnn", "snr"]: vm[c] = pd.to_numeric(vm[c], errors="coerce")
vm = vm[vm.snr >= 30]
print("own MRS query rows", len(vm), "stars", vm.sid.nunique())
mr = pd.concat([mr[["sid", "[N/Fe]", "[C/Fe]", "[Fe/H]cnn", "snr", "Obs.Date"]], vm[["sid", "[N/Fe]", "[C/Fe]", "[Fe/H]cnn", "snr", "Obs.Date"]]]).drop_duplicates(["sid", "Obs.Date", "snr"])
mg = mr.groupby("sid").agg(NFe=("[N/Fe]", "median"), CFe=("[C/Fe]", "median"), n=("[N/Fe]", "size"), feh_cnn=("[Fe/H]cnn", "median"))
M3 = st.join(mg, how="inner")
p3 = {}
for grp, q in [("members", M3[M3.cn_strong]), ("cn_normal F/A", M3[M3.cn_normal & M3.set.isin(["F", "A"])]), ("N cn_normal", M3[(M3.set == "N") & M3.cn_normal]),
               ("B/Cc cn_normal", M3[M3.cn_normal & M3.set.isin(["B", "Cc"])])]:
    p3[grp] = dict(n=len(q), NFe_median=float(q.NFe.median()) if len(q) else None, NFe_p16_84=list(map(float, q.NFe.quantile([0.16, 0.84]))) if len(q) else None,
                   CFe_median=float(q.CFe.median()) if len(q) else None, rows=q[["set", "CN3883_d", "NFe", "CFe", "teff", "feh"]].reset_index().round(3).to_dict("records") if len(q) <= 30 else None)
p3["mrs_pool_all_NFe_p50_p97p5"] = list(map(float, mg.NFe.quantile([0.5, 0.975])))
out["P3"] = p3; print(json.dumps(p3, indent=1, default=str)[:3000])
json.dump(out, open(f"{W}/out/stage4.json", "w"), indent=1, default=str)
# ---------- residue ----------
F = st[st.set == "F"]
rz = F[F.cn_normal].copy()
pr = pd.read_csv(f"{W}/data/proc_rows.csv")
fe_ep = pr.groupby("sid").agg(feh_min=("feh", "min"), feh_max=("feh", "max"), n_rows=("feh", "size"))
rz = rz.join(fe_ep, how="left")
zc = [c for c in rz.columns if c.endswith("_z")]
rz["n_index_absz_ge3"] = (rz[zc].abs() >= 3).sum(1)
rz["indices_absz_ge3"] = rz[zc].apply(lambda r: ";".join(f"{c[:-2]}={v:+.1f}" for c, v in r.items() if abs(v) >= 3), axis=1)
rz["plx_over_err"] = rz.plx / rz.plx_err
cols = ["ra", "dec", "G", "dist_pc", "plx_over_err", "ruwe", "ipd", "NSS", "D_star", "teff", "feh", "feh_min", "feh_max", "n_rows", "logg", "snr", "CN3883_d", "CN3883_s",
        "Fe5270_z", "Fe5335_z", "Mgb_z", "CH4300_z", "NaD_z", "n_index_absz_ge3", "indices_absz_ge3", "rv_lam_spread", "RV", "e_RV", "vtot_lsr", "pop", "dT", "specs"]
rz[cols].round(4).to_csv(f"{W}/residue.csv"); print("residue", len(rz)); print(rz[cols[:20]].round(3).to_string())
