#!/usr/bin/env python3
"""Download SDSS spec-lite files (SEGUE-1, run2d 26) for the lists given. Two connections, skip files already there.
Usage: fetch.py <outdir> <list.csv> [...]   (lists are SkyServer CSV with a '#Table1' first line)"""
import sys, os, time, requests, pandas as pd
from concurrent.futures import ThreadPoolExecutor
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
fr = [pd.read_csv(f, comment="#") for f in sys.argv[2:]]
d = pd.concat(fr).drop_duplicates("specObjID")
d = d[d.run2d.astype(str) == "26"]
s = requests.Session(); s.headers.update({"User-Agent": "astro-archive-client/1.0"})
def get(r):
    name = f"spec-{int(r.plate):04d}-{int(r.mjd)}-{int(r.fiberID):04d}.fits"
    p = os.path.join(out, name)
    if os.path.exists(p) and os.path.getsize(p) > 50000: return 0
    u = f"https://data.sdss.org/sas/dr17/sdss/spectro/redux/26/spectra/lite/{int(r.plate):04d}/{name}"
    for k in range(3):
        try:
            x = s.get(u, timeout=60)
            if x.status_code == 200 and len(x.content) > 50000:
                open(p + ".part", "wb").write(x.content); os.replace(p + ".part", p); return 1
            if x.status_code in (403, 404): return -1
        except requests.RequestException:
            pass
        time.sleep(5 * (k + 1))
    return -1
with ThreadPoolExecutor(2) as ex:
    res = list(ex.map(get, [r for r in d.itertuples()]))
print("wanted", len(d), "new", res.count(1), "had", res.count(0), "failed", res.count(-1))
