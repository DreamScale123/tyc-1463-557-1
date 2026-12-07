# Exploratory (post hoc, metal-free): clean stars >= 0.8 mag below the solar-metal ridge with vtan < 60 km/s; DR4 follow-up query file
import numpy as np, pandas as pd, sys
D = "./census"
exec(open(f"{D}/analyse.py").read().split("# ---- ecliptic test")[0].replace('print(', '(lambda *a, **k: None)('))
c = d[d.clean].copy()
k = c[(c.D_solar >= 0.8) & (c.vtan < 60)].sort_values("D_solar", ascending=False)
k.to_csv(f"{D}/lowv_faint.csv", index=False)
sys.stdout.write(f"{len(k)} stars\n")
ids = ",".join(k.source_id)
open(f"{D}/dr4/q_lowv.adql", "w").write(f"""SELECT g.source_id, g.parallax, g.parallax_error, g.ruwe, g.radial_velocity, g.radial_velocity_error, g.rv_nb_transits, g.rv_renormalised_gof, g.teff, g.logg, g.mh, g.ap_origin, g.astrometry_origin,
 g.unreliable_astrometry, g.fraction_double_lined, r.teff_gspspec, r.logg_gspspec, r.mh_gspspec, r.teff_gspspec_calib, r.logg_gspspec_calib, r.mh_gspspec_calib, r.flags_gspspec,
 r.teff_gspspec_ann, r.logg_gspspec_ann, r.mh_gspspec_ann, x.teff_gspphot, x.logg_gspphot, x.mh_gspphot
FROM gaiadr4.gaia_source AS g LEFT JOIN gaiadr4.ap_rvs AS r ON g.source_id = r.source_id LEFT JOIN gaiadr4.ap_xp AS x ON g.source_id = x.source_id
WHERE g.source_id IN ({ids})""")
for t in ("nss_two_body_orbit", "nss_acceleration_astro", "nss_non_linear_spectro", "nss_multiple_orbits", "nss_vim_fl", "nss_resolved_pair", "nss_multiplicity"):
    open(f"{D}/dr4/q_lowv_{t}.adql", "w").write(f"SELECT source_id, solution_id FROM gaiadr4.{t} WHERE source_id IN ({ids})")
