#!/bin/bash
# usage: gaia_up.sh <ids.txt (one source_id per line)> <adql file referencing TAP_UPLOAD.ids(sid)> <out csv>
# Async ESA Gaia TAP job with an uploaded id table; polite polling; one job at a time (caller runs these sequentially).
IDS="$1"; Q=$(tr '\n' ' ' < "$2"); OUT="$3"; TAP="https://gea.esac.esa.int/tap-server/tap/async"
VOT="${OUT%.csv}.upload.xml"
NC=$(awk 'NF{print NF; exit}' "$IDS")
if [ "$NC" = "3" ]; then FLD='<FIELD name="sid" datatype="long"/><FIELD name="ra" datatype="double"/><FIELD name="dec" datatype="double"/>'; else FLD='<FIELD name="sid" datatype="long"/>'; fi
{ echo '<?xml version="1.0" encoding="UTF-8"?>'; echo "<VOTABLE version=\"1.3\" xmlns=\"http://www.ivoa.net/xml/VOTable/v1.3\"><RESOURCE><TABLE name=\"ids\">$FLD<DATA><TABLEDATA>"
  awk 'NF==1{print "<TR><TD>"$1"</TD></TR>"} NF==3{print "<TR><TD>"$1"</TD><TD>"$2"</TD><TD>"$3"</TD></TR>"}' "$IDS"; echo '</TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>'; } > "$VOT"
for try in 1 2 3 4 5; do
  LOC=$(curl -sS -m 300 -A "astro-archive-client/1.0" -D - -o /dev/null -F "REQUEST=doQuery" -F "LANG=ADQL" -F "FORMAT=csv" -F "PHASE=RUN" \
        -F "UPLOAD=ids,param:ids" -F "ids=@$VOT" --form-string "QUERY=$Q" "$TAP" | grep -i "^location:" | tail -1 | tr -d '\r' | awk '{print $2}')
  [ -n "$LOC" ] && break; echo "submit failed, try $try"; sleep $((60*try))
done
[ -z "$LOC" ] && { echo "SUBMIT FAILED"; exit 1; }
echo "job $LOC"
for i in $(seq 1 200); do
  PH=$(curl -sS -m 60 -A "astro-archive-client/1.0" "$LOC/phase" 2>/dev/null | tr -d '\r\n ')
  echo "$(date -u +%H:%M:%S) phase=$PH"
  case "$PH" in COMPLETED) break;; ERROR|ABORTED) curl -sS -m 60 "$LOC/error" | sed -e 's/<[^>]*>/ /g' | grep -v "^\s*$" | head -20; exit 2;; esac
  sleep 20
done
[ "$PH" = "COMPLETED" ] || { echo "TIMED OUT waiting"; exit 3; }
for try in 1 2 3 4; do
  curl -sS -L -m 1500 -A "astro-archive-client/1.0" -o "$OUT" -w "download %{http_code} %{size_download}B %{time_total}s\n" "$LOC/results/result" && [ -s "$OUT" ] && break; sleep 30
done
rm -f "$VOT"; head -c 300 "$OUT"; echo; wc -l "$OUT"
