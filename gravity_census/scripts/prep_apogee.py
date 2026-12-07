"""Standardize APOGEE DR17 + Gaia DR3 into data/apogee/apogee_std.parquet-like CSV (one row per star; APOGEE allStar is per star)."""
import glob, numpy as np, pandas as pd
W = "gravity_census"
a = pd.read_csv(f"{W}/data/apogee/apogee_all.csv")
g = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f"{W}/data/gaia/ap_dr3_*.csv"))], ignore_index=True).drop_duplicates("source_id")
print("APOGEE rows", len(a), "Gaia DR3 rows", len(g))
a = a[(a.EFlag.fillna(0).astype(np.int64) & 16) == 0]
a = a[(a.AFlag.fillna(0).astype(np.int64) & (1 << 23)) == 0]
a = a.sort_values("SNR", ascending=False).drop_duplicates("source_id")
d = a.merge(g, on="source_id", how="inner", suffixes=("", "_g"))
feh = d["[Fe/H]"].where(d["[Fe/H]"].notna(), d["[M/H]"])
s = pd.DataFrame(dict(
    sid=d.source_id, spec=d.APOGEE, teff=d.TeffSp, logg_spec=d.loggSp, logg_cal=d.logg, teff_cal=d.Teff, feh=feh, mh=d["[M/H]"], alpha=d["[a/M]"],
    snr=d.SNR, plx=d.parallax, plx_err=d.parallax_error, G=d.phot_g_mean_mag, BP=d.phot_bp_mean_mag, RP=d.phot_rp_mean_mag,
    ks=d.Ksmag, e_ks=d.e_Ksmag, J=d.Jmag, H=d.Hmag, ruwe=d.ruwe, ipd=d.ipd_frac_multi_peak, nss=d.non_single_star,
    dup=d.duplicated_source.astype(str).str.lower().isin(["true", "1"]), excess=d.phot_bp_rp_excess_factor, b=d.b, l=d.l, ra=d.ra, dec=d.dec,
    rv_s=d.HRV, s_rv=d.s_HRV, nvis=d.Nvis, ncomp=d.Ncomp, vsini=d.Vsini, rv_g=d.radial_velocity, e_rv_g=d.radial_velocity_error,
    rv_p=d.rv_chisq_pvalue, rv_gof=d.rv_renormalised_gof, rv_amp=d.rv_amplitude_robust, ebv_sfd=d["E(B-V)"], e_teff=d.e_Teff, aflag=d.AFlag,
    sflag=d.SFlag, field=d.Field, tel=d.Tel))
s["n_spec"] = 1
s.to_csv(f"{W}/data/apogee/apogee_std.csv", index=False)
print("standardized stars:", len(s))
