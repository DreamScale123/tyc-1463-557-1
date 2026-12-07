#!/bin/bash
# usage: run_gaia_chunks.sh <prefix e.g. ap> <adql file> <outtag e.g. dr3>  -- runs <prefix>_ids_NN.txt sequentially (one job at a time), retries on error
# a chunk counts as done when its output CSV exists and starts with the header "source_id" (or "sid" for neighbour queries)
cd gravity_census/data/gaia
P=$1; Q=$2; T=$3
isdone() { [ -s "$1" ] && head -c 9 "$1" | grep -qE "^(source_id|sid)"; }
for f in ${P}_ids_*.txt; do
  k=${f#${P}_ids_}; k=${k%.txt}; out=${P}_${T}_$k.csv
  for att in 1 2 3 4; do
    if isdone $out; then break; fi
    bash ../../scripts/gaia_up.sh $f $Q $out > ${P}_${T}_$k.log 2>&1
    echo "$(date -u +%H:%M:%S) $P $T $k att $att $(tail -1 ${P}_${T}_$k.log)"
    if isdone $out; then sleep 8; break; fi
    rm -f $out; sleep $((45*att))
  done
done
echo ALLDONE
