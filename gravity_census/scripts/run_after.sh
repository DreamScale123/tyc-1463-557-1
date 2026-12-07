#!/bin/bash
# run_after.sh <file to wait for containing QUEUEDONE> "prefix adql tag" ...   (keeps one Gaia job at a time)
W=$1; shift
until grep -q QUEUEDONE "$W" 2>/dev/null; do sleep 15; done
bash gravity_census/scripts/run_queue.sh "$@"
