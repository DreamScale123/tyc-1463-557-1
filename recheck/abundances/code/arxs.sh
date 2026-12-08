#!/bin/bash
# usage: arxs.sh "query words" -> prints arXiv ids and titles (one request)
q=$(python3 -I -c "import urllib.parse,sys;print(urllib.parse.quote_plus(sys.argv[1]))" "$1")
f=recheck/abundances/dl/arxiv/s_$(echo "$1" | md5sum | cut -c1-8).html
[ -s $f ] || timeout 90 curl -sS -L -A "astro-archive-client/1.0" "https://arxiv.org/search/?query=$q&searchtype=all&abstracts=hide&order=-announced_date_first&size=50" -o $f
python3 -I -c "
import re,sys,html
t=open(sys.argv[1],errors='replace').read()
items=re.findall(r'arxiv.org/abs/([0-9.]+).*?<p class=\"title is-5 mathjax\">(.*?)</p>',t,flags=re.S)
for i,(a,ti) in enumerate(items[:int(sys.argv[2])]):
    print(a, html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>','',ti))).strip()[:150])
" $f ${2:-15}
sleep 3
