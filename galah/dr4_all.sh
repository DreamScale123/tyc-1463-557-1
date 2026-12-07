#!/bin/bash
cd ./galah
R=./census/run_async.sh
bash $R data/q_dr4.adql data/dr4.csv > data/dr4.log 2>&1
for t in nss_two_body_orbit nss_acceleration_astro nss_non_linear_spectro nss_multiple_orbits nss_vim_fl nss_resolved_pair nss_multiplicity; do
  sleep 5; bash $R data/q_$t.adql data/$t.csv > data/$t.log 2>&1
done
echo done > data/dr4_done
