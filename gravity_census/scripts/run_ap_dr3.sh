#!/bin/bash
cd gravity_census/data/gaia
for k in 0 1 2 3 4 5; do
  [ -s ap_dr3_$k.csv ] && [ $(wc -l < ap_dr3_$k.csv) -gt 1000 ] && continue
  bash ../../scripts/gaia_up.sh ap_ids_$k.txt q_dr3.adql ap_dr3_$k.csv > ap_dr3_$k.log 2>&1
  sleep 10
done
echo ALLDONE > ap_dr3_done
