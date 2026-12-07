#!/bin/bash
# Resumable, single-stream download of the LAMOST DR10 v2.0 LRS AFGK stellar-parameter catalogue (csv.gz, ~1.0 GB).
OUT=gravity_census/data/lamost/dr10_v2.0_LRS_stellar.csv.gz
URL="https://www.lamost.org/dr10/v2.0/catdl?name=dr10_v2.0_LRS_stellar.csv.gz"
for try in $(seq 1 30); do
  curl -sS -m 14000 -A "astro-archive-client/1.0" -C - -o "$OUT" "$URL"
  sz=$(stat -c %s "$OUT" 2>/dev/null || echo 0)
  echo "$(date -u +%H:%M:%S) try $try size $sz"
  [ "$sz" -ge 1013679748 ] && { echo DONE; exit 0; }
  sleep 30
done
