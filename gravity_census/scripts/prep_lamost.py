"""Standardize LAMOST DR10 LRS (per spectrum) + Gaia DR3 (+2MASS Ks) into data/lamost/lamost_std.csv."""
import glob, numpy as np, pandas as pd
W = "gravity_census"
L = pd.concat([pd.read_csv(f, low_memory=False) for f in sorted(glob.glob(f"{W}/data/lamost/lamost_sel_*.csv"))], ignore_index=True).drop_duplicates("obsid")
g = pd.concat([pd.read_csv(f, low_memory=False) for f in sorted(glob.glob(f"{W}/data/gaia/la_dr3_*.csv"))], ignore_index=True)
for c in ["ks_m", "ks_msigcom", "j_m", "h_m", "ph_qual"]:
    if c not in g: g[c] = np.nan if c != "ph_qual" else ""   # no 2MASS join (A1): G band is used
g = g.sort_values("ks_m").drop_duplicates("source_id")   # a source can appear twice if 2MASS join duplicated; keep one
print("LAMOST spectra", len(L), "Gaia rows", len(g))
L["sid"] = L.gaia_source_id.astype(np.int64)
d = L.merge(g, left_on="sid", right_on="source_id", how="inner")
ks = d.ks_m.where(d.ph_qual.astype(str).str.slice(2, 3).isin(["A", "B", "C"]))   # Ks quality A-C
s = pd.DataFrame(dict(
    sid=d.sid, spec=d.obsid, mjd=d.mjd, teff=d.teff, e_teff=d.teff_err, logg_spec=d.logg, feh=d.feh, alpha=d.alpha_m, snr=d.snrg,
    plx=d.parallax, plx_err=d.parallax_error, G=d.phot_g_mean_mag, BP=d.phot_bp_mean_mag, RP=d.phot_rp_mean_mag, ks=ks, e_ks=d.ks_msigcom, J=d.j_m, H=d.h_m,
    ruwe=d.ruwe, ipd=d.ipd_frac_multi_peak, nss=d.non_single_star, dup=d.duplicated_source.astype(str).str.lower().isin(["true", "1"]),
    excess=d.phot_bp_rp_excess_factor, b=d.b, l=d.l, ra=d.ra_y if "ra_y" in d else d.ra, dec=d.dec_y if "dec_y" in d else d.dec,
    rv_s=d.rv, rv_err=d.rv_err, rv_g=d.radial_velocity, e_rv_g=d.radial_velocity_error, rv_p=d.rv_chisq_pvalue, rv_gof=d.rv_renormalised_gof,
    rv_amp=d.rv_amplitude_robust, planid=d.planid, spid=d.spid))
s.to_csv(f"{W}/data/lamost/lamost_std.csv", index=False)
print("standardized spectra:", len(s), "stars:", s.sid.nunique(), "Ks coverage:", round(s.ks.notna().mean(), 4))
