"""Pull a GALAH DR4 calibration set (datacentral TAP sync): used ONLY to (a) verify my luminosity-gravity formula against GALAH's logg,
(b) fit smooth mass M(Teff,[Fe/H],logL) and BC_Ks(Teff,[Fe/H],logg) relations. Not used as a census survey here (the lead already did that)."""
import requests, time
H = {"User-Agent": "astro-archive-client/1.0"}
W = "gravity_census/data/galah"
cols = ("sobject_id, gaiadr3_source_id, snr_px_ccd2, teff, logg, logg_spec, fe_h, mass, lbol, bc_ks, ks_m, a_ks, ebv, parallax, e_parallax, "
        "phot_g_mean_mag, bp_rp, ruwe, rv_comp_nr")
edges = [3800, 4400, 4900, 5300, 5600, 5850, 6100, 6400, 6800]
out = open(f"{W}/galah_cal.csv", "w"); first = True; n = 0
for a, b in zip(edges[:-1], edges[1:]):
    q = (f"SELECT {cols} FROM galah_dr4.mainspectable WHERE flag_sp=0 AND snr_px_ccd2>=40 AND teff>={a} AND teff<{b} AND logg>=3.3 "
         f"AND ruwe<1.2 AND rv_comp_nr=1 AND parallax/e_parallax>30")
    for k in range(4):
        try:
            r = requests.post("https://datacentral.org.au/vo/tap/sync", data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, headers=H, timeout=900)
            if r.status_code == 200: break
            print("http", r.status_code, r.text[:200], flush=True)
        except Exception as e:
            print("retry", repr(e)[:100], flush=True)
        time.sleep(30 * (k + 1))
    lines = r.text.strip().split("\n")
    print(a, b, r.status_code, len(lines) - 1, flush=True)
    out.write("\n".join(lines if first else lines[1:]) + "\n"); first = False; n += len(lines) - 1
    time.sleep(3)
out.close(); print("total", n)
