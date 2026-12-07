#!/bin/bash
# usage: run_async.sh <adql file> <out csv>   -- submits an async TAP job to the ESA Gaia archive, polls politely, downloads the result
Q=$(tr '\n' ' ' < "$1"); OUT="$2"; TAP="https://gea.esac.esa.int/tap-server/tap/async"
for try in 1 2 3 4; do
  LOC=$(curl -sS -A astro-archive-client/1.0 -m 90 -D - -o /dev/null --data-urlencode "REQUEST=doQuery" --data-urlencode "LANG=ADQL" --data-urlencode "FORMAT=csv" --data-urlencode "PHASE=RUN" --data-urlencode "QUERY=$Q" "$TAP" | grep -i "^location:" | tail -1 | tr -d '\r' | awk '{print $2}')
  [ -n "$LOC" ] && break; sleep $((20*try))
done
[ -z "$LOC" ] && { echo "SUBMIT FAILED"; exit 1; }
echo "job $LOC"
for i in $(seq 1 170); do
  PH=$(curl -sS -A astro-archive-client/1.0 -m 60 "$LOC/phase" 2>/dev/null | tr -d '\r\n ')
  echo "$(date -u +%H:%M:%S) phase=$PH"
  case "$PH" in COMPLETED) break;; ERROR|ABORTED) curl -sS -A astro-archive-client/1.0 -m 60 "$LOC/error" | sed -e 's/<[^>]*>/ /g' | grep -v "^\s*$" | head -20; exit 2;; esac
  sleep 20
done
[ "$PH" = "COMPLETED" ] || { echo "TIMED OUT waiting"; exit 3; }
for try in 1 2 3 4; do
  curl -sS -A astro-archive-client/1.0 -L -m 1500 -o "$OUT" -w "download %{http_code} %{size_download}B %{time_total}s\n" "$LOC/results/result" && [ -s "$OUT" ] && break; sleep 30
done
head -c 300 "$OUT"; echo; wc -l "$OUT"
