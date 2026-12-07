#!/bin/bash
# usage: axq.sh <name> <query string (url-encoded with +)> [type] [abstract chars]
cd interaction
curl -sS -A "astro-archive-client/1.0" -m 60 "https://arxiv.org/search/?query=$2&searchtype=${3:-all}&abstracts=show&size=25&order=-announced_date_first" -o dl/arxiv/$1.html
python3 -I scripts/axs.py dl/arxiv/$1.html ${4:-0}; sleep 3
