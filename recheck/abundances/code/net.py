"""Small cached HTTP helpers. Generic UA, polite retries, cache in ../dl (untrusted data)."""
import hashlib, os, time, urllib.parse
import requests

BASE = "recheck/abundances"
DL = os.path.join(BASE, "dl", "cache")
os.makedirs(DL, exist_ok=True)
UA = {"User-Agent": "astro-archive-client/1.0"}
S = requests.Session()
S.headers.update(UA)


def _key(url, data=None):
    h = hashlib.sha1((url + repr(data)).encode()).hexdigest()[:20]
    return os.path.join(DL, h)


def get(url, params=None, data=None, timeout=180, tries=5, cache=True, binary=False):
    if params:
        url = url + ("&" if "?" in url else "?") + urllib.parse.urlencode(params, safe=",:*/+")
    fn = _key(url, data)
    if cache and os.path.exists(fn):
        with open(fn, "rb") as f:
            b = f.read()
        return b if binary else b.decode("utf-8", "replace")
    wait = 10
    last = None
    for i in range(tries):
        try:
            if data is None:
                r = S.get(url, timeout=timeout)
            else:
                r = S.post(url, data=data, timeout=timeout)
            if r.status_code in (429, 500, 502, 503, 504):
                last = f"HTTP {r.status_code}"
                time.sleep(wait); wait *= 2
                continue
            r.raise_for_status()
            b = r.content
            if cache:
                with open(fn, "wb") as f:
                    f.write(b)
            return b if binary else b.decode("utf-8", "replace")
        except requests.RequestException as e:
            last = repr(e)
            time.sleep(wait); wait *= 2
    raise RuntimeError(f"failed {url[:200]}: {last}")


def vizier(source, cols="**", extra=None, maxrec=200000, **kw):
    p = {"-source": source, "-out": cols, "-out.max": str(maxrec)}
    if extra:
        p.update(extra)
    return get("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", params=p, **kw)


def skyserver(sql, **kw):
    return get("https://skyserver.sdss.org/dr19/SkyServerWS/SearchTools/SqlSearch",
               params={"cmd": sql, "format": "csv"}, **kw)


def gaia_sync(adql, **kw):
    return get("https://gea.esac.esa.int/tap-server/tap/sync",
               data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql}, **kw)


def read_tsv(txt):
    """Parse VizieR asu-tsv text into list of dicts (multiple tables -> list of (name, rows))."""
    out = []
    name = None; hdr = None; rows = []
    lines = txt.splitlines()
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("#RESOURCE") or ln.startswith("#Table"):
            pass
        if ln.startswith("#Name:"):
            if hdr is not None:
                out.append((name, rows))
            name = ln.split(":", 1)[1].strip(); hdr = None; rows = []
        elif ln.startswith("#") or not ln.strip():
            if hdr is not None and not ln.strip():
                pass
        elif hdr is None:
            hdr = ln.split("\t")
            # skip units and dashes lines
            i += 2
        else:
            v = ln.split("\t")
            if len(v) == len(hdr):
                rows.append(dict(zip(hdr, [x.strip() for x in v])))
        i += 1
    if hdr is not None:
        out.append((name, rows))
    return out
