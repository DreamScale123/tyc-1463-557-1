cd recheck/companions
for x in "T 206.446744 18.25126" "S1 139.604269 43.503156" "S3 2.840665 -44.628932" "S4 21.87013 -24.063348"; do set -- $x
python3 -I scripts/tap.py gaia sync "SELECT raj2000, dej2000, nuvmag, e_nuvmag, fuvmag, e_fuvmag, nuvexp, fuvexp, r_fov, nafl, fafl, tile FROM external.galex_ais WHERE 1=CONTAINS(POINT(raj2000,dej2000), CIRCLE($2,$3,3)) AND nuvmag < 21.5" dl/galex/ais_$1.csv
python3 -I scripts/tap.py gaia sync "SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, ruwe, pmra, pmdec FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT(ra,dec), CIRCLE($2,$3,3)) AND phot_g_mean_mag BETWEEN 9.5 AND 14.5 AND bp_rp BETWEEN 0.70 AND 0.92 AND parallax > 1.5 AND ruwe < 1.2" dl/galex/gaia_$1.csv
echo "$1 ais $(wc -l < dl/galex/ais_$1.csv) gaia $(wc -l < dl/galex/gaia_$1.csv)"
done
