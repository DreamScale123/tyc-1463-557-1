#!/bin/bash
# usage: sky.sh outfile "SQL"
timeout 170 curl -sS -A "astro-archive-client/1.0" -G "https://skyserver.sdss.org/dr19/SkyServerWS/SearchTools/SqlSearch" --data-urlencode "cmd=$2" --data-urlencode "format=csv" -o "$1" -w "%{http_code}\n"
