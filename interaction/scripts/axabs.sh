#!/bin/bash
# usage: axabs.sh <id> [chars] : prints title + abstract
cd interaction
f=dl/arxiv/abs_$1.html; [ -s $f ] || { curl -sS -A "astro-archive-client/1.0" -m 60 "https://arxiv.org/abs/$1" -o $f; sleep 3; }
python3 -I -c "
import re,html,sys
t=open('$f',encoding='utf8',errors='ignore').read()
ti=re.search(r'<h1 class=\"title mathjax\">(.*?)</h1>',t,re.S); ab=re.search(r'<blockquote class=\"abstract mathjax\">(.*?)</blockquote>',t,re.S)
au=re.search(r'<div class=\"authors\">(.*?)</div>',t,re.S)
cl=lambda s: re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
print('[$1]', cl(ti.group(1)) if ti else '?', '|', cl(au.group(1))[:100] if au else '')
print('   ', cl(ab.group(1))[:${2:-1500}] if ab else 'no abstract')
"
