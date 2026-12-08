"""VizieR (Harvard mirror) list queries, 50 positions per request, 2 connections: I/355/gaiadr3 (astrometry, RV),
I/360/syntphot (XP synthetic photometry), I/355/paramp (GSP-Spec [N/Fe], CN EW). Positions are Gaia DR3 (J2016) from the pool;
radius 1 arcsec; rows are kept only when Source equals the requested source_id. Output: raw/viz/<tag>.tsv (untrusted) + data/viz_<tag>.csv"""
import os, sys, re, time, requests, pandas as pd, numpy as np
from concurrent.futures import ThreadPoolExecutor
W = "."
UA = {"User-Agent": "astro-archive-client/1.0", "Content-Type": "text/plain"}
s0_ = pd.read_csv(f"{W}/data/sample.csv").drop_duplicates("sid")
gsp_ok = set(s0_[s0_.set.isin(["F", "A", "U", "MP"])].sid) | set(s0_[s0_.set == "N"].sample(800, random_state=5).sid)
import glob as _g
_gs = set()
for _f in _g.glob("WORKDIR/metalcheck/data/gspc/g_*.csv"): _gs |= set(pd.read_csv(_f, usecols=["source_id"]).source_id)
xp_ok = set(s0_[s0_.set.isin(["F", "A"])].sid) | set(s0_[(s0_.set == "N") & ~s0_.sid.isin(_gs)].sample(300, random_state=6).sid)
mrs_ok = set(s0_[s0_.set.isin(["F", "A"])].sid) | set(s0_[s0_.set == "N"].sample(300, random_state=8).sid)
s = s0_[["sid", "ra", "dec", "G"]]
par = pd.read_pickle("WORKDIR/metalcheck/data/parent.pkl")
five = [1247688175582546688, 817780125554614912, 369906845803082880, 4991372058087030144, 5040370900425205760]
f5 = par[par.source_id.isin(five)][["source_id", "ra", "dec", "phot_g_mean_mag"]].rename(columns={"source_id": "sid", "phot_g_mean_mag": "G"})
s = pd.concat([f5, s]).drop_duplicates("sid").reset_index(drop=True)
if os.environ.get("LIMIT"): s = s.iloc[:int(os.environ["LIMIT"])]
print("targets", len(s), "five found", len(f5), flush=True)
CATS = {"gaia": ("I/355/gaiadr3", "Source,Plx,e_Plx,pmRA,pmDE,RUWE,RV,e_RV,Gmag,BP-RP,NSS,o_RV"),
        "xp": ("I/360/syntphot", "Source,Umag,e_FU,FU,UFlag,Bmag,FB,e_FB,BFlag,Vmag,FV,e_FV,Imag,umag,Fu,e_Fu,uFlag,gmag,Fg,e_Fg"),
        "mrs": ("V/162/dr11sm", "GaiaDR3,snr,Band,Obs.Date,Teffcnn,loggcnn,[Fe/H]cnn,[C/Fe],[N/Fe]"),
        "gsp": ("I/355/paramp", "Source,[M/H]-S,[N/Fe]-S,b_[N/Fe]-S,B_[N/Fe]-S,o_[N/Fe]-S,s_[N/Fe]-S,EWCN0,e_EWCN0,Flags,Teff-S,logg-S")}
def chunk(args):
    tag, i = args; cat, cols = CATS[tag]; ch = s.iloc[i:i + 50]
    cf = f"{W}/raw/viz/cache_{tag}_{i}_{len(s)}.tsv"
    if os.path.exists(cf): return open(cf).read()
    body = f"-source={cat}\n-c.rs={2 if tag == 'mrs' else 1}\n-out.add=_q\n-out={cols}\n-out.max=unlimited\n-c=<<====L\n" + "".join(f"{r.ra:.7f} {r.dec:+.7f}\n" for r in ch.itertuples()) + "====L\n"
    for attempt in range(5):
        try:
            t0 = time.time()
            r = requests.post("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", data=body, headers=UA, timeout=150)
            if r.status_code == 200 and "#RESOURCE" in r.text:
                open(cf, "w").write(r.text); print(tag, i, "ok", round(time.time() - t0, 1), flush=True)
                return r.text
            print(tag, i, "status", r.status_code, flush=True)
        except Exception as e:
            print(tag, i, "err", repr(e)[:100], flush=True)
        time.sleep(15 * (attempt + 1))
    print("FAILED", tag, i, flush=True); return None
os.makedirs(f"{W}/raw/viz", exist_ok=True)
S_ALL = s
for tag in sys.argv[1:]:
    s = S_ALL[(S_ALL.G < 13.5) & (S_ALL.sid.isin(gsp_ok | set(five)))].reset_index(drop=True) if tag == "gsp" else (S_ALL[S_ALL.sid.isin(mrs_ok | set(five))].reset_index(drop=True) if tag == "mrs" else S_ALL[S_ALL.sid.isin(xp_ok | set(five))].reset_index(drop=True))
    print(tag, "targets", len(s), flush=True)
    texts = []
    with ThreadPoolExecutor(2) as ex:
        for t in ex.map(chunk, [(tag, i) for i in range(0, len(s), 50)]): texts.append(t)
    open(f"{W}/raw/viz/{tag}.tsv", "w").write("\n#=====CHUNK=====\n".join(t or "" for t in texts))
    rows = []
    for t in texts:
        if not t: continue
        hdr = None
        for ln in t.split("\n"):
            if not ln or ln.startswith("#"): continue
            q = ln.split("\t")
            if hdr is None and q[0].strip() == "_q": hdr = [x.strip() for x in q]; continue
            if hdr and len(q) == len(hdr) and re.match(r"\s*\d+\s*$", q[0]): rows.append(dict(zip(hdr, [x.strip() for x in q])))
    d = pd.DataFrame(rows)
    if len(d):
        if tag == "mrs":
            d["Source"] = pd.to_numeric(d.GaiaDR3, errors="coerce"); d = d[d.Source.isin(set(s.sid))]
        else:
            d["Source"] = pd.to_numeric(d.Source, errors="coerce"); d = d[d.Source.isin(set(s.sid))].drop_duplicates("Source")
    d.to_csv(f"{W}/data/viz_{tag}.csv", index=False); print(tag, "rows", len(d), "failed chunks", sum(t is None for t in texts), flush=True)
