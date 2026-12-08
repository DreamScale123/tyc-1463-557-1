"""Own minimal TAP client (sync + async) with generic UA and retry/backoff."""
import requests, time, re, sys
UA = {"User-Agent": "astro-archive-client/1.0"}
GAIA = "https://gea.esac.esa.int/tap-server/tap"

def sync(url, query, out, fmt="csv", timeout=300, tries=5, extra=None):
    w = 30
    for k in range(tries):
        try:
            d = dict(REQUEST="doQuery", LANG="ADQL", FORMAT=fmt, QUERY=query)
            if extra: d.update(extra)
            r = requests.post(f"{url}/sync", data=d, headers=UA, timeout=timeout)
            if r.status_code in (429, 500, 502, 503, 504):
                raise RuntimeError(f"HTTP {r.status_code}")
            r.raise_for_status()
            open(out, "wb").write(r.content)
            return len(r.content)
        except Exception as e:
            print(f"try {k}: {e}", file=sys.stderr)
            if k == tries - 1: raise
            time.sleep(w); w *= 2

def asyncq(url, query, out, poll=10, maxwait=2400, tries=4):
    w = 30
    for k in range(tries):
        try:
            s = requests.Session(); s.headers.update(UA)
            r = s.post(f"{url}/async", data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", PHASE="RUN", QUERY=query),
                       timeout=120, allow_redirects=False)
            loc = r.headers.get("Location")
            if not loc:
                raise RuntimeError(f"submit failed {r.status_code}: {r.text[:300]}")
            loc = loc.replace("http://", "https://")
            t0 = time.time()
            while True:
                ph = s.get(f"{loc}/phase", timeout=60).text.strip()
                if ph in ("COMPLETED", "ERROR", "ABORTED"): break
                if time.time() - t0 > maxwait: raise TimeoutError(loc)
                time.sleep(poll)
            if ph != "COMPLETED":
                err = s.get(f"{loc}/error", timeout=60).text
                raise RuntimeError(f"job {ph}: {re.sub(r'<[^>]+>', ' ', err)[:800]}")
            with s.get(f"{loc}/results/result", timeout=600, stream=True) as rr:
                rr.raise_for_status()
                with open(out, "wb") as f:
                    for ch in rr.iter_content(1 << 20): f.write(ch)
            return time.time() - t0
        except Exception as e:
            print(f"try {k}: {e}", file=sys.stderr)
            if "job ERROR" in str(e) or k == tries - 1: raise
            time.sleep(w); w *= 2

if __name__ == "__main__":
    # usage: tap.py gaia|<url> sync|async "<query>" out
    u = GAIA if sys.argv[1] == "gaia" else sys.argv[1]
    f = sync if sys.argv[2] == "sync" else asyncq
    print(f(u, sys.argv[3], sys.argv[4]))
