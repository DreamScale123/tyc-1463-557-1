import requests, time
H={"User-Agent":"astro-archive-client/1.0"}
def tap(q):
    r=requests.post("https://datacentral.org.au/vo/tap/sync", data={"REQUEST":"doQuery","LANG":"ADQL","FORMAT":"csv","QUERY":q}, headers=H, timeout=900)
    return r.status_code, r.text
cond="bp_rp BETWEEN 0.66 AND 1.00 AND parallax > 0.8 AND parallax/e_parallax > 20 AND (phot_g_mean_mag + 5*LOG10(parallax) - 10) >= 4.56 + 6.3*(bp_rp - 0.812) + 0.6"
s,t=tap(f"SELECT COUNT(*) FROM galah_dr4.mainspectable WHERE {cond}"); print(s,t.strip())
cols="sobject_id, gaiadr3_source_id, flag_sp, flag_sp_fit, flag_red, snr_px_ccd2, snr_px_ccd3, chi2_sp, teff, e_teff, logg, e_logg, logg_spec, fe_h, e_fe_h, flag_fe_h, vmic, vsini, mass, lbol, phot_g_mean_mag, bp_rp, ks_m, ebv, parallax, e_parallax, ruwe, rv_comp_nr, rv_comp_1, rv_comp_2, rv_gaia_dr3, mg_fe, flag_mg_fe, ra, dec, mjd"
s,t=tap(f"SELECT {cols} FROM galah_dr4.mainspectable WHERE {cond}")
print(s,len(t.split(chr(10)))-2); open("data/galah_faint_all.csv","w").write(t)
