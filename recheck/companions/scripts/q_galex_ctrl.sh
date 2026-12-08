cd recheck/companions
for x in "T 206.446744 18.25126" "S1 139.604269 43.503156" "S3 2.840665 -44.628932" "S4 21.87013 -24.063348"; do set -- $x
python3 -I scripts/tap.py gaia async "SELECT g.source_id, g.phot_g_mean_mag, g.bp_rp, g.parallax, g.ruwe, g.mh_gspphot, x.nuvmag, x.e_nuvmag, x.fuvmag, x.e_fuvmag, x.nuvexp, x.fuvexp, x.r_fov, x.nafl, x.fafl, x.tile, DISTANCE(POINT(g.ra,g.dec), POINT(x.raj2000,x.dej2000))*3600 AS sep FROM gaiadr3.gaia_source AS g JOIN external.galex_ais AS x ON 1=CONTAINS(POINT(x.raj2000,x.dej2000), CIRCLE(g.ra,g.dec,3./3600)) WHERE 1=CONTAINS(POINT(g.ra,g.dec), CIRCLE($2,$3,4)) AND g.phot_g_mean_mag BETWEEN 9.5 AND 14.5 AND g.bp_rp BETWEEN 0.70 AND 0.92 AND g.parallax > 1.5 AND g.ruwe < 1.2" dl/galex/ctrl_$1.csv
echo "$1 $(wc -l < dl/galex/ctrl_$1.csv)"
done
