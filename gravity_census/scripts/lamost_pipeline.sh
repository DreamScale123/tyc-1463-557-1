#!/bin/bash
# LAMOST full run after all Gaia DR3 chunks are in: prep -> stage 1 -> DR4 gaia_source -> DR4 NSS parallaxes + 7-table random-control check -> stage 2 -> stage 3 (pass 1)
# usage: bash lamost_pipeline.sh <file to wait for QUEUEDONE in>
W=gravity_census
until grep -q QUEUEDONE "$1"; do sleep 15; done
cd $W
step() { echo "$(date -u +%H:%M:%S) $*"; }
step prep;   python3 -I scripts/prep_lamost.py > out/lamost_prep.log 2>&1 || { step FAIL prep; exit 1; }
step stage1; python3 -I scripts/stage1.py lamost > out/lamost_stage1.log 2>&1 || { step FAIL stage1; exit 1; }
step dr4ids; python3 -I scripts/dr4_ids_inc.py lamost F > out/lamost_dr4ids.log 2>&1 || { step FAIL dr4ids; exit 1; }
cat out/lamost_dr4ids.log
cd $W/scripts; bash run_queue.sh "la4s q_dr4s.adql dr4" | tail -2; cd $W
step nsslists; python3 -I scripts/nss_lists.py lamost F > out/lamost_nsslists.log 2>&1 || { step FAIL nsslists; exit 1; }
cat out/lamost_nsslists.log
cd $W/scripts
bash run_queue.sh "la4n q_nss_two_body_orbit.adql nss_two_body_orbit" "la4n q_nss_acceleration_astro.adql nss_acceleration_astro" "la4n q_nss_multiple_orbits.adql nss_multiple_orbits" \
  "la4c q_nss_two_body_orbit.adql nss_two_body_orbit" "la4c q_nss_acceleration_astro.adql nss_acceleration_astro" "la4c q_nss_multiple_orbits.adql nss_multiple_orbits" \
  "la4c q_nss_resolved_pair.adql nss_resolved_pair" "la4c q_nss_non_linear_spectro.adql nss_non_linear_spectro" "la4c q_nss_vim_fl.adql nss_vim_fl" "la4c q_nss_multiplicity.adql nss_multiplicity" | grep -v " att 1 " | tail -5
cd $W
step stage2; python3 -I scripts/stage2.py lamost > out/lamost_stage2.log 2>&1 || { step FAIL stage2; exit 1; }
step stage3; python3 -I scripts/stage3.py lamost > out/lamost_stage3_pass1.log 2>&1 || { step FAIL stage3; exit 1; }
tail -2 out/lamost_stage3_pass1.log
step PIPEDONE
