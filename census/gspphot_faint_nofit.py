# Stars >=0.8 mag faint for colour with NO Gaia DR3 GSP-Phot result, at any speed: who are they?
import numpy as np, pandas as pd, sys
D = "./census"
exec(open(f"{D}/analyse.py").read().split("# ---- ecliptic test")[0].replace('print(', '(lambda *a, **k: None)('))
c = d[d.clean].copy()
k = c[(c.D_solar >= 0.8) & c.teff_gspphot.isna()].sort_values("vtan")
k.to_csv("./census/faint_nofit.csv", index=False)
ids = ",".join(k.source_id)
open("./census/dr4_queries/q_faint_nofit.adql", "w").write(f"""SELECT g.source_id, g.parallax, g.parallax_error, g.ruwe, g.radial_velocity, g.radial_velocity_error, g.rv_nb_transits, g.astrometry_origin, g.unreliable_astrometry,
 r.teff_gspspec_ann, r.logg_gspspec_ann, r.mh_gspspec_ann, r.mh_gspspec, x.teff_gspphot, x.logg_gspphot, x.mh_gspphot
FROM gaiadr4.gaia_source AS g LEFT JOIN gaiadr4.ap_rvs AS r ON g.source_id = r.source_id LEFT JOIN gaiadr4.ap_xp AS x ON g.source_id = x.source_id
WHERE g.source_id IN ({ids})""")
sys.stdout.write(k[["source_id","phot_g_mean_mag","bp_rp","dist","MG","D_solar","vtan","radial_velocity","ruwe","mh_gspspec","b"]].round(2).to_string(index=False)+"\n")
