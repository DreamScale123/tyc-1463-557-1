#!/bin/bash
# sequential queue of Gaia upload chunk runs: run_queue.sh "prefix adql tag" ["prefix adql tag" ...]
for job in "$@"; do set -- $job; bash gravity_census/scripts/run_gaia_chunks.sh $1 $2 $3; done
echo QUEUEDONE
