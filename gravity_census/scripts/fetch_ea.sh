#!/bin/bash
# polite one-at-a-time download of Gaia DR4 epoch astrometry (CSV) for a list of source ids
cd gravity_census/data/epoch
for id in "$@"; do
  f=ea_$id.csv
  if [ -s "$f" ] && head -c 20 "$f" | grep -q solution_id; then echo "$id have"; continue; fi
  for try in 1 2 3; do
    code=$(curl -sS -A astro-archive-client/1.0 -m 240 -o "$f" -w "%{http_code}" "https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+$id&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&RELEASE=Gaia+DR4")
    if [ "$code" = "200" ] && head -c 20 "$f" | grep -q solution_id; then echo "$id ok $(wc -c < $f) bytes"; break; fi
    echo "$id http $code (try $try)"; sleep $((60*try))
  done
  sleep 15
done
