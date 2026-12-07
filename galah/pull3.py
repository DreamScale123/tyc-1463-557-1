import requests, time
H={"User-Agent":"astro-archive-client/1.0"}
cols="sobject_id, gaiadr3_source_id, flag_sp, flag_red, snr_px_ccd2, chi2_sp, teff, e_teff, logg, e_logg, logg_spec, fe_h, e_fe_h, flag_fe_h, vmic, vsini, mass, age, lbol, bc_ks, phot_g_mean_mag, bp_rp, ks_m, ebv, a_ks, parallax, e_parallax, ruwe, r_med, rv_comp_nr, rv_comp_1, rv_gaia_dr3, mg_fe, flag_mg_fe, ra, dec"
out=open("data/galah_ctrl_lowsn.csv","w"); first=True; n=0
for cond in ("snr_px_ccd2>=20 AND snr_px_ccd2<30 AND teff>=5000 AND teff<5700","snr_px_ccd2>=20 AND snr_px_ccd2<30 AND teff>=5700 AND teff<6400","snr_px_ccd2>=30 AND teff>=6201 AND teff<6400"):
    q=f"SELECT {cols} FROM galah_dr4.mainspectable WHERE (flag_sp=0 OR flag_sp=64) AND flag_red=0 AND {cond} AND logg>=3.8 AND ruwe<1.2 AND rv_comp_nr=1"
    r=requests.post("https://datacentral.org.au/vo/tap/sync", data={"REQUEST":"doQuery","LANG":"ADQL","FORMAT":"csv","QUERY":q}, headers=H, timeout=900)
    lines=r.text.strip().split("\n"); print(cond, r.status_code, len(lines)-1, flush=True)
    out.write("\n".join(lines if first else lines[1:])+"\n"); first=False; time.sleep(3)
out.close()
