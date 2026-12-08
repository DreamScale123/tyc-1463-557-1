"""GALEX GUVcat AIS (II/335/galex_ais) and AllWISE (II/328/allwise) for F and A stars, the five, and 300 random N stars.
Positions moved from J2016 to the survey epoch with Gaia proper motions (GALEX 2008.0, AllWISE 2010.5). Nearest match within
4 arcsec (GALEX) / 2 arcsec (WISE). VizieR Harvard mirror, 50 positions per request, 2 connections."""
import os, re, time, requests, pandas as pd, numpy as np
from concurrent.futures import ThreadPoolExecutor
W = "."
UA = {"User-Agent": "astro-archive-client/1.0", "Content-Type": "text/plain"}
s0 = pd.read_csv(f"{W}/data/sample.csv").drop_duplicates("sid")
sel = pd.concat([s0[s0.set.isin(["F", "A"])], s0[s0.set == "N"].sample(300, random_state=9)])[["sid", "ra", "dec"]]
par = pd.read_pickle("WORKDIR/metalcheck/data/parent.pkl")
five = [1247688175582546688, 817780125554614912, 369906845803082880, 4991372058087030144, 5040370900425205760]
f5 = par[par.source_id.isin(five)][["source_id", "ra", "dec"]].rename(columns={"source_id": "sid"})
s = pd.concat([f5, sel]).drop_duplicates("sid").reset_index(drop=True)
gz = pd.read_csv(f"{W}/data/viz_gaia.csv").rename(columns={"Source": "sid"}).drop_duplicates("sid")[["sid", "pmRA", "pmDE"]]
s = s.merge(gz, on="sid", how="left").fillna({"pmRA": 0.0, "pmDE": 0.0})
CATS = {"galex": ("II/335/galex_ais", "NUVmag,e_NUVmag,FUVmag,e_FUVmag,Nafl,Nexf", 2008.0, 4),
        "wise": ("II/328/allwise", "W1mag,e_W1mag,W2mag,e_W2mag,W3mag,e_W3mag,W4mag,e_W4mag,ccf,qph", 2010.5, 2)}
def chunk(args):
    tag, i = args; cat, cols, ep, rad = CATS[tag]; ch = s.iloc[i:i + 50]; dt = ep - 2016.0
    ra = ch.ra + dt * ch.pmRA / 3.6e6 / np.cos(np.radians(ch.dec)); de = ch.dec + dt * ch.pmDE / 3.6e6
    body = f"-source={cat}\n-c.rs={rad}\n-out.add=_q\n-out.add=_r\n-out={cols}\n-out.max=unlimited\n-c=<<====L\n" + "".join(f"{a:.7f} {b:+.7f}\n" for a, b in zip(ra, de)) + "====L\n"
    for attempt in range(5):
        try:
            r = requests.post("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", data=body, headers=UA, timeout=400)
            if r.status_code == 200 and "#RESOURCE" in r.text:
                rows, hdr = [], None
                for ln in r.text.split("\n"):
                    if not ln or ln.startswith("#"): continue
                    q = ln.split("\t")
                    if hdr is None and q[0].strip() == "_q": hdr = [x.strip() for x in q]; continue
                    if hdr and len(q) == len(hdr) and re.match(r"\s*\d+\s*$", q[0]):
                        d = dict(zip(hdr, [x.strip() for x in q])); d["sid"] = int(ch.sid.iloc[int(d["_q"]) - 1]); rows.append(d)
                open(f"{W}/raw/viz/{tag}_{i}.tsv", "w").write(r.text)
                return rows
            print(tag, i, "status", r.status_code, flush=True)
        except Exception as e:
            print(tag, i, "err", repr(e)[:100], flush=True)
        time.sleep(15 * (attempt + 1))
    print("FAILED", tag, i, flush=True); return None
for tag in ("galex", "wise"):
    allr, fail = [], 0
    with ThreadPoolExecutor(2) as ex:
        for res in ex.map(chunk, [(tag, i) for i in range(0, len(s), 50)]):
            if res is None: fail += 1
            else: allr += res
    d = pd.DataFrame(allr)
    if len(d):
        d["_r"] = pd.to_numeric(d._r, errors="coerce"); d = d.sort_values("_r").drop_duplicates("sid")
    d.to_csv(f"{W}/data/viz_{tag}.csv", index=False); print(tag, "targets", len(s), "matched", len(d), "failed chunks", fail, flush=True)
