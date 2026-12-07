#!/bin/bash
# LAMOST stage 3 pass 2: 7-table DR4 NSS + DR4 RVS for pre-clean candidates and named stars (Gaia archive, one job at a time)
# and Gaia DR3 neighbours within 5" (VizieR, one request at a time) -- the two archives run side by side; then stage 3 and stage 4.
W=gravity_census
cd $W/scripts
step() { echo "$(date -u +%H:%M:%S) $*"; }
step start; wc -l $W/data/gaia/la_nb_ids.txt $W/data/gaia/la4t_ids_00.txt
( bash run_queue.sh "la4t q_rvs.adql rvs" "la4t q_nss_two_body_orbit.adql nss_two_body_orbit" "la4t q_nss_acceleration_astro.adql nss_acceleration_astro" \
  "la4t q_nss_multiple_orbits.adql nss_multiple_orbits" "la4t q_nss_resolved_pair.adql nss_resolved_pair" "la4t q_nss_non_linear_spectro.adql nss_non_linear_spectro" \
  "la4t q_nss_vim_fl.adql nss_vim_fl" "la4t q_nss_multiplicity.adql nss_multiplicity" > $W/out/lamost_la4t_queue.log 2>&1 ) &
( python3 -I neighbours.py $W/data/gaia/la_nb_ids.txt $W/data/gaia/la_nb.csv > $W/out/lamost_nb.log 2>&1 ) &
wait
step gaia+vizier done; tail -2 $W/out/lamost_la4t_queue.log; tail -2 $W/out/lamost_nb.log
cd $W
python3 -I scripts/stage3.py lamost > out/lamost_stage3.log 2>&1 || { step FAIL stage3; tail -5 out/lamost_stage3.log; exit 1; }
head -12 out/lamost_stage3.log | cut -c1-400
step stage4; python3 -I scripts/stage4.py lamost > out/lamost_stage4.log 2>&1 || { step FAIL stage4; tail -5 out/lamost_stage4.log; exit 1; }
step PASS2DONE
