"""Fetch LAMOST DR10 v2.0 LRS FITS (gzip) into an untrusted directory. Two connections at most. Resumable.
usage: python3 fetch.py obsid_list.txt out_dir"""
import sys, os, time, requests, json
from concurrent.futures import ThreadPoolExecutor
O = sys.argv[2]; os.makedirs(O, exist_ok=True)
S = requests.Session(); S.headers.update({"User-Agent": "astro-archive-client/1.0"})
LOG = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "fetch_log.jsonl"), "a")
def dl(ob):
    p = f"{O}/{ob}.fits.gz"
    if os.path.exists(p) and os.path.getsize(p) > 20000: return 1
    w = 5
    for a in range(5):
        try:
            t0 = time.time()
            r = S.get(f"https://www.lamost.org/dr10/v2.0/spectrum/fits/{ob}", timeout=120)
            if r.status_code == 200 and len(r.content) > 20000 and r.content[:2] == b"\x1f\x8b":
                open(p + ".part", "wb").write(r.content); os.replace(p + ".part", p)
                LOG.write(json.dumps(dict(ob=ob, ok=1, s=round(time.time() - t0, 2))) + "\n"); LOG.flush(); return 1
            if r.status_code in (429, 500, 502, 503, 504): time.sleep(w); w *= 2; continue
            LOG.write(json.dumps(dict(ob=ob, ok=0, code=r.status_code, n=len(r.content))) + "\n"); LOG.flush(); return 0
        except Exception as e:
            time.sleep(w); w *= 2
    LOG.write(json.dumps(dict(ob=ob, ok=0, code="exc")) + "\n"); LOG.flush()
    return 0
ids = [l.strip() for l in open(sys.argv[1]) if l.strip()]
n = 0
with ThreadPoolExecutor(2) as ex:
    for i, ok in enumerate(ex.map(dl, ids)):
        n += ok
        if i % 100 == 0: print(time.strftime("%H:%M:%S"), i, n, flush=True)
print("FINISHED", n, "of", len(ids), flush=True)
