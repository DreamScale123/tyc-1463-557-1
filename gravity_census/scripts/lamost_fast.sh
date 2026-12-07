#!/bin/bash
# LAMOST reduced run (Amendment A3): prep -> stage 1 -> DR4 for selected stars + 5k controls -> NSS parallaxes + 7-table control check -> stage 2
# -> stage 3 pass 1 -> (Gaia: 7-table NSS + RVS for pre-clean candidates) || (VizieR neighbours, time-capped) -> stage 3 -> stage 4
# usage: bash lamost_fast.sh <file to wait for QUEUEDONE in> <neighbour time cap, s>
W=gravity_census
until grep -q QUEUEDONE "$1"; do sleep 10; done
cd $W
step() { echo "$(date -u +%H:%M:%S) $*"; }
step prep;   python3 -I scripts/prep_lamost.py > out/lamost_prep.log 2>&1 || { step FAIL prep; tail -3 out/lamost_prep.log; exit 1; }
tail -1 out/lamost_prep.log
step stage1; python3 -I scripts/stage1.py lamost > out/lamost_stage1.log 2>&1 || { step FAIL stage1; tail -3 out/lamost_stage1.log; exit 1; }
step dr4ids; python3 -I scripts/dr4_ids_inc.py lamost F sel > out/lamost_dr4ids.log 2>&1 || { step FAIL dr4ids; tail -3 out/lamost_dr4ids.log; exit 1; }
cat out/lamost_dr4ids.log
cd $W/scripts; bash run_queue.sh "la4s q_dr4s.adql dr4" | grep -v "^ALLDONE" ; cd $W
step nsslists; python3 -I scripts/nss_lists.py lamost F > out/lamost_nsslists.log 2>&1 || { step FAIL nsslists; tail -3 out/lamost_nsslists.log; exit 1; }
cat out/lamost_nsslists.log
cd $W/scripts
bash run_queue.sh "la4n q_nss_two_body_orbit.adql nss_two_body_orbit" "la4n q_nss_acceleration_astro.adql nss_acceleration_astro" "la4n q_nss_multiple_orbits.adql nss_multiple_orbits" \
  "la4c q_nss_two_body_orbit.adql nss_two_body_orbit" "la4c q_nss_acceleration_astro.adql nss_acceleration_astro" "la4c q_nss_multiple_orbits.adql nss_multiple_orbits" \
  "la4c q_nss_resolved_pair.adql nss_resolved_pair" "la4c q_nss_non_linear_spectro.adql nss_non_linear_spectro" "la4c q_nss_vim_fl.adql nss_vim_fl" "la4c q_nss_multiplicity.adql nss_multiplicity" | grep -v "^ALLDONE"
cd $W
step stage2; python3 -I scripts/stage2.py lamost > out/lamost_stage2.log 2>&1 || { step FAIL stage2; tail -3 out/lamost_stage2.log; exit 1; }
step stage3-pass1; python3 -I scripts/stage3.py lamost > out/lamost_stage3_pass1.log 2>&1 || { step FAIL stage3; tail -3 out/lamost_stage3_pass1.log; exit 1; }
tail -1 out/lamost_stage3_pass1.log
cd $W/scripts
( bash run_queue.sh "la4t q_rvs.adql rvs" "la4t q_nss_two_body_orbit.adql nss_two_body_orbit" "la4t q_nss_acceleration_astro.adql nss_acceleration_astro" \
  "la4t q_nss_multiple_orbits.adql nss_multiple_orbits" "la4t q_nss_resolved_pair.adql nss_resolved_pair" "la4t q_nss_non_linear_spectro.adql nss_non_linear_spectro" \
  "la4t q_nss_vim_fl.adql nss_vim_fl" "la4t q_nss_multiplicity.adql nss_multiplicity" > $W/out/lamost_la4t_queue.log 2>&1 ) &
( python3 -I neighbours.py $W/data/gaia/la_nb_ids.txt $W/data/gaia/la_nb.csv $2 > $W/out/lamost_nb.log 2>&1 ) &
wait
cd $W
step gaia+vizier done; grep -v " att 1 \|ALLDONE" out/lamost_la4t_queue.log | tail -3; tail -2 out/lamost_nb.log
step stage3; python3 -I scripts/stage3.py lamost --allow-missing-nb > out/lamost_stage3.log 2>&1 || { step FAIL stage3; tail -3 out/lamost_stage3.log; exit 1; }
head -1 out/lamost_stage3.log | cut -c1-300
step stage4; python3 -I scripts/stage4.py lamost > out/lamost_stage4.log 2>&1 || { step FAIL stage4; tail -3 out/lamost_stage4.log; exit 1; }
step FASTDONE
