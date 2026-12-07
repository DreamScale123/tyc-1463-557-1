"""Polite VizieR (CfA mirror) helper. Generic client name, one request at a time, retries with growing waits.
usage (module): viz_query(params_dict, outpath) -> number of data rows ; read_tsv(path) -> DataFrame
"""
import requests, time, io, os, sys
import pandas as pd

URL = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
HDR = {"User-Agent": "astro-archive-client/1.0"}


def viz_query(params, outpath, timeout=1800, tries=4, body=None):
    wait = 30
    for a in range(tries):
        try:
            if body is None:
                r = requests.post(URL, data=params, headers=HDR, timeout=timeout, stream=True)
            else:
                r = requests.post(URL, data=body.encode(), headers=dict(HDR, **{"Content-Type": "text/plain"}), timeout=timeout, stream=True)
            if r.status_code == 200:
                tmp = outpath + ".part"
                with open(tmp, "wb") as f:
                    for ch in r.iter_content(1 << 20):
                        f.write(ch)
                os.replace(tmp, outpath)
                n = sum(1 for l in open(outpath, errors="replace") if l.strip() and not l.startswith("#"))
                return max(n - 3, 0)
            msg = f"HTTP {r.status_code} {r.text[:200]}"
            if r.status_code == 403:
                raise RuntimeError("403 refused: " + msg)
        except RuntimeError:
            raise
        except Exception as e:
            msg = repr(e)[:200]
        print("viz retry", a, msg, flush=True)
        time.sleep(wait); wait *= 2
    raise RuntimeError("VizieR failed: " + msg)


def read_tsv(path, numeric=None):
    lines = [l.rstrip("\n") for l in open(path, errors="replace") if not l.startswith("#")]
    lines = [l for l in lines if l.strip()]
    if len(lines) < 3:
        return pd.DataFrame()
    h = [x.strip() for x in lines[0].split("\t")]
    rows = [[x.strip() for x in l.split("\t")] for l in lines[3:]]
    rows = [r for r in rows if len(r) == len(h)]
    d = pd.DataFrame(rows, columns=h)
    for c in (numeric or []):
        if c in d:
            d[c] = pd.to_numeric(d[c], errors="coerce")
    return d
