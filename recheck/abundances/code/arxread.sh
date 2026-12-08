#!/bin/bash
# usage: arxread.sh <id> [grep-pattern] : fetch arxiv abs page (and html if available), print abstract + matching lines
id=$1; d=recheck/abundances/dl/arxiv
f=$d/abs_$(echo $id | tr / _).html
[ -s $f ] || { timeout 90 curl -sS -L -A "astro-archive-client/1.0" "https://arxiv.org/abs/$id" -o $f; sleep 3; }
python3 -I -c "
import re,sys,html
t=open(sys.argv[1],errors='replace').read()
ti=re.search(r'<h1 class=\"title mathjax\">(.*?)</h1>',t,flags=re.S)
au=re.search(r'<div class=\"authors\">(.*?)</div>',t,flags=re.S)
ab=re.search(r'<blockquote class=\"abstract mathjax\">(.*?)</blockquote>',t,flags=re.S)
cl=lambda s: html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>','',s))).strip()
print('TITLE:',cl(ti.group(1)) if ti else '?')
print('AUTHORS:',cl(au.group(1))[:200] if au else '?')
jr=re.search(r'<td class=\"tablecell jref\">(.*?)</td>',t,flags=re.S)
print('JREF:',cl(jr.group(1)) if jr else '-')
print('ABSTRACT:',cl(ab.group(1)) if ab else '?')
" $f
if [ -n "$2" ]; then
  h=$d/html_$(echo $id | tr / _).html
  [ -s $h ] || { timeout 120 curl -sS -L -A "astro-archive-client/1.0" "https://arxiv.org/html/$id" -o $h; sleep 3; }
  python3 -I -c "
import re,sys,html
t=open(sys.argv[1],errors='replace').read()
t=re.sub(r'<(script|style|math)[^>]*>.*?</\1>',' ',t,flags=re.S)
x=html.unescape(re.sub(r'<[^>]+>',' ',t)); x=re.sub(r'\s+',' ',x)
for m in re.finditer(sys.argv[2],x,flags=re.I):
    print('...',x[max(0,m.start()-350):m.end()+350],'...')
" $h "$2" | head -${3:-12}
fi
