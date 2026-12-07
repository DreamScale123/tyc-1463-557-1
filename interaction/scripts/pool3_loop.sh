#!/bin/bash
cd interaction
for k in 0 1 2 3 4 5; do ./scripts/run_async.sh q/dr3_pool_$k.adql dl/dr3_pool_$k.csv > dl/dr3_pool_$k.log 2>&1; sleep 5; done
echo done > dl/pool3_done
