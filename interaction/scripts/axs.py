# usage: python3 -I axs.py <html file>   -> prints id | title | authors | abstract (first 700 chars)
import re, html, sys
t = open(sys.argv[1], encoding='utf8', errors='ignore').read()
for blk in t.split('class="arxiv-result"')[1:]:
    def cl(s): return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).strip()
    i = re.search(r'arXiv:([0-9.]+)', blk); ti = re.search(r'<p class="title is-5 mathjax">(.*?)</p>', blk, re.S)
    au = re.search(r'<p class="authors">(.*?)</p>', blk, re.S); ab = re.search(r'abstract-full[^>]*>(.*?)<a', blk, re.S)
    d = re.search(r'Submitted</span>(.*?);', blk, re.S)
    print(i.group(1) if i else '?', '|', cl(ti.group(1)) if ti else '', '|', cl(au.group(1))[:90] if au else '', '|', cl(d.group(1)) if d else '')
    if ab and len(sys.argv) > 2: print('   ', cl(ab.group(1))[:int(sys.argv[2])])
