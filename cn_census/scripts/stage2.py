"""Stage 2: member table, what distinguishes members, metal-poor-misread test, kinematics.
Inputs: out/stars.csv, out/spectra_resid.csv, out/calib.json, data/viz_gaia.csv, data/proc_rows.csv. Outputs: members.csv, out/stage2.json"""
import sys, os, json, numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zmodel as Z, cnmeas
import astropy.units as u
from astropy.coordinates import SkyCoord, Galactic
W = "."
st = pd.read_csv(f"{W}/out/stars.csv").set_index("sid")
sp = pd.read_csv(f"{W}/out/spectra_resid.csv")
calib = json.load(open(f"{W}/out/calib.json"))
gz = pd.read_csv(f"{W}/data/viz_gaia.csv").rename(columns={"Source": "sid"}).drop_duplicates("sid").set_index("sid")
pr = pd.read_csv(f"{W}/data/proc_rows.csv")
IDXS = list(cnmeas.IDX)
st = st.join(gz[["pmRA", "pmDE", "RV", "e_RV", "o_RV", "NSS", "Plx", "e_Plx", "rv_chisq_pvalue", "rv_amplitude_robust", "ipd_frac_multi_peak"]], how="left")
d4 = pd.read_csv(f"{W}/data/dr4_rows.csv").rename(columns={"source_id": "sid"}).drop_duplicates("sid").set_index("sid")
st = st.join(d4[["plx4", "plx4_err", "ruwe4", "rv4", "rv4_err", "rv4_n", "rv4_gof", "fraction_double_lined", "unreliable_astrometry"]], how="left")
st["dplx_sig"] = (st.plx4 - st.Plx) / np.hypot(st.plx4_err, st.e_Plx)
# LAMOST catalogue RVs per star (all rows in proc table: every LAMOST LRS epoch of the star, not only the sample spectra)
rvs = pr.groupby("sid").agg(n_lamost_rows=("spec", "size"), rv_lam_mean=("rv_s", "mean"), rv_lam_min=("rv_s", "min"), rv_lam_max=("rv_s", "max"),
                            rv_lam_err=("rv_err", "median"), rv_g=("rv_g", "first"), e_rv_g=("e_rv_g", "first"), rv_amp=("rv_amp", "first"),
                            rv_gof=("rv_gof", "first"), ipd=("ipd", "first"), cs=("cs", "first"))
st = st.join(rvs, how="left")
st["rv_lam_spread"] = st.rv_lam_max - st.rv_lam_min
# kinematics: LAMOST RV (catalogue mean; header RV if missing), Gaia pm, 1/parallax
rv = st.rv_lam_mean.fillna(st.rv_mean)
ok = st.pmRA.notna() & rv.notna() & (st.plx > 0)
c = SkyCoord(ra=st.ra[ok].values * u.deg, dec=st.dec[ok].values * u.deg, distance=(1000 / st.plx[ok].values) * u.pc,
             pm_ra_cosdec=st.pmRA[ok].values * u.mas / u.yr, pm_dec=st.pmDE[ok].values * u.mas / u.yr, radial_velocity=rv[ok].values * u.km / u.s, frame="icrs")
g = c.transform_to(Galactic()); v = g.velocity.d_xyz.to(u.km / u.s).value   # heliocentric U (to GC), V, W
Usun, Vsun, Wsun = 11.1, 12.24, 7.25                                              # Schoenrich et al. 2010
st.loc[ok, "U"] = v[0] + Usun; st.loc[ok, "V"] = v[1] + Vsun; st.loc[ok, "Wv"] = v[2] + Wsun
st["vtot_lsr"] = np.sqrt(st.U ** 2 + st.V ** 2 + st.Wv ** 2)
st["pop"] = np.select([st.vtot_lsr < 70, st.vtot_lsr < 180, st.vtot_lsr >= 180], ["thin", "thick", "halo"], "n/a")
st["dist_pc"] = 1000 / st.plx
st.to_csv(f"{W}/out/stars_s2.csv")
F = st[st.set == "F"]; mem = F[F.cn_strong]; non = F[~F.cn_strong & F.decidable]
A = st[st.set == "A"]; edge = A[A.cn_strong]
Nn = st[(st.set == "N") & st.decidable & ~st.cn_strong]
print("F stars", len(F), "members", len(mem), "decidable non-members", len(non), "undecided", len(F) - len(mem) - len(non), "edge members (A)", len(edge))
zc = [ix + "_z" for ix in IDXS]
cols = ["ra", "dec", "G", "dist_pc", "D_star", "teff", "feh", "logg", "snr", "n_spec", "CN3883_d", "CN3883_s"] + zc + \
       ["rv_spread", "n_lamost_rows", "rv_lam_spread", "rv_lam_err", "ruwe", "RV", "e_RV", "o_RV", "rv_chisq_pvalue", "rv_amplitude_robust", "NSS", "ipd",
        "plx4", "plx4_err", "dplx_sig", "ruwe4", "rv4", "rv4_err", "rv4_n", "rv4_gof", "fraction_double_lined", "U", "V", "Wv", "vtot_lsr", "pop", "b", "plx", "plx_err", "specs"]
mt = pd.concat([mem.assign(kind="member"), edge.assign(kind="edge_member_0.65-0.75")])[["kind"] + cols]
mt.index.name = "gaia_dr3"; mt.round(4).to_csv(f"{W}/members.csv")
# what distinguishes members from too-faint non-members (and from N)
cmp = []
for q in ["teff", "feh", "logg", "D_star", "G", "dist_pc", "snr", "ruwe", "vtot_lsr", "rv_lam_spread", "e_RV", "rv_chisq_pvalue", "rv_amplitude_robust", "ruwe4", "rv4_gof", "dplx_sig", "dT"] + zc:
    a = mem[q].dropna(); b = non[q].dropna(); n_ = Nn[q].dropna()
    p = stats.mannwhitneyu(a, b).pvalue if len(a) > 2 and len(b) > 2 else np.nan
    cmp.append(dict(q=q, n_mem=len(a), med_mem=a.median(), n_non=len(b), med_non=b.median(), p_mem_vs_non=p, med_N=n_.median(),
                    p_mem_vs_N=stats.mannwhitneyu(a, n_).pvalue if len(a) > 2 and len(n_) > 2 else np.nan))
cmp = pd.DataFrame(cmp); cmp.to_csv(f"{W}/out/stage2_compare.csv", index=False); print(cmp.round(4).to_string())
# metal-poor misread test
mp = sp[sp.set == "MP"].copy(); mis = {}
for ix in ["Fe5270", "Fe5335", "Mgb", "CaK", "CH4300", "CN3883", "NaD"]:
    cb = calib[ix]; cf = np.array(cb["coef"])
    pred_shift = Z.predict(cf, mp.teff, mp.feh + 0.5, mp.snr_m)
    sig = np.hypot(cb["s0"], cb["k"] * mp[ix + "_e"])
    z_mis = (mp[ix] - pred_shift) / sig
    z_true = (mp[ix] - Z.predict(cf, mp.teff, mp.feh, mp.snr_m)) / sig
    mis[ix] = dict(members_median_z=float(mem[ix + "_z"].median()), members_se=float(1.253 * mem[ix + "_z"].std() / np.sqrt(len(mem))),
                   nonmembers_median_z=float(non[ix + "_z"].median()), N_median_z=float(Nn[ix + "_z"].median()),
                   MP_misread_by_0p5dex_median_z=float(np.nanmedian(z_mis)), MP_at_true_feh_median_z=float(np.nanmedian(z_true)),
                   slope_per_dex_mag=float((Z.predict(cf, [5800], [0.25], [100]) - Z.predict(cf, [5800], [-0.25], [100]))[0] / 0.5))
print(json.dumps(mis, indent=1))
popc = {k: dict(mem=mem["pop"].value_counts().to_dict(), non=non["pop"].value_counts().to_dict(), N=Nn["pop"].value_counts(normalize=True).round(3).to_dict()) for k in ["pop"]}
out = dict(n_F=len(F), n_members=len(mem), n_nonmembers_decidable=len(non), n_F_undecided=int(len(F) - len(mem) - len(non)), n_edge=len(edge),
           misread=mis, populations=popc["pop"],
           rv_spread_flag=mem[(mem.rv_lam_spread > 15) | (mem.rv_spread > 15)].index.astype(str).tolist(),
           nss_nonzero=mem[mem.NSS.fillna(0) != 0].index.astype(str).tolist(),
           rv_chisq_p_lt_0p01_members=int((mem.rv_chisq_pvalue < 0.01).sum()), n_members_with_rvchisq=int(mem.rv_chisq_pvalue.notna().sum()),
           rv_chisq_p_lt_0p01_N=float((Nn.rv_chisq_pvalue < 0.01).mean()), n_N_with_rvchisq=int(Nn.rv_chisq_pvalue.notna().sum()),
           rv_chisq_p_lt_0p01_non=int((non.rv_chisq_pvalue < 0.01).sum()), n_non_with_rvchisq=int(non.rv_chisq_pvalue.notna().sum()))
json.dump(out, open(f"{W}/out/stage2.json", "w"), indent=1, default=float)
print(json.dumps({k: v for k, v in out.items() if k != "misread"}, indent=1, default=float))
pd.set_option("display.width", 250)
print(mt[["kind", "G", "dist_pc", "D_star", "teff", "feh", "CN3883_d", "CN3883_z", "CN4216_z", "CH4300_z", "NaD_z", "BaII4554_z", "SrII4077_z", "C2_4668_z", "Fe5270_z", "Mgb_z", "Halpha_z", "rv_lam_spread", "ruwe", "vtot_lsr", "pop"]].round(2).to_string())
