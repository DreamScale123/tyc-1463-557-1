#!/bin/bash
# LAMOST DR11 MRS (V/162/dr11sm) controls around each target: matched in CNN Teff (+-150), CNN [Fe/H] (+-0.15); dwarf and S/N cuts applied locally
cd interaction/dl/vz
q() { # name coord teff_lo teff_hi feh_lo feh_hi radius_arcsec
 curl -sS -A "astro-archive-client/1.0" -m 900 "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=V/162/dr11sm&-c=$2&-c.rs=$7&-out.all&-out.max=60000&Teffcnn=$3..$4&%5BFe%2FH%5Dcnn=$5..$6" -o ctrl_$1.tsv
 echo "$1 $(grep -v '^#' ctrl_$1.tsv | grep -c .)"; sleep 3
}
q T 206.44675+18.25124 5490 5790 -0.445 -0.145 36000
q S1 139.60427+43.50314 5704 6004 -0.28 0.02 36000
q S2 18.69272+37.87700 5502 5802 -0.424 -0.124 36000
