#!/bin/bash
cd interaction
for k in 1 2 3 4 5; do ./scripts/run_async.sh q/ctrl_pool_$k.adql dl/ctrl_pool_$k.csv > dl/ctrl_pool_$k.log 2>&1; sleep 5; done
echo done > dl/pool_done
