"""Sweep VizieR journal sections by position for the five stars; keep only tables with rows.
Writes q/vz_sweep.jsonl (one line per star/section/table with the rows). Resumable."""
import sys, os, json, time
sys.path.insert(0, "recheck/abundances/code")
import net
from vz_parse import parse

BASE = "recheck/abundances"
STARS = {"S1": (139.6043, 43.5031), "T": (206.4468, 18.2512), "S2": (18.6927, 37.877),
         "S3": (2.8407, -44.6289), "S4": (21.8701, -24.0633)}
SECTIONS = ["J/ApJS/*", "J/ApJ/*", "J/AJ/*", "J/A+A/*", "J/MNRAS/*", "J/other/RAA/*",
            "J/other/PASA/*", "J/PASP/*", "J/other/*", "III/*", "V/*", "I/*", "B/*"]
out = f"{BASE}/q/vz_sweep.jsonl"
done = set()
if os.path.exists(out):
    for ln in open(out):
        d = json.loads(ln)
        done.add((d["star"], d["section"]))
order = sys.argv[1:] or list(STARS)
for sec in SECTIONS:
    for s in order:
        if (s, sec) in done:
            continue
        ra, de = STARS[s]
        url = ("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=" + sec +
               f"&-c={ra}{de:+.4f}&-c.rs=3&-out.max=20&-out=**")
        t0 = time.time()
        try:
            txt = net.get(url, timeout=600, cache=False)
        except Exception as e:
            print(s, sec, "FAIL", e, flush=True)
            continue
        tabs = [t for t in parse(txt) if t["rows"]]
        with open(out, "a") as f:
            f.write(json.dumps({"star": s, "section": sec, "n_tables": len(tabs),
                                "tables": [{"name": t["name"], "title": t["title"], "rows": t["rows"]} for t in tabs]}) + "\n")
        print(s, sec, len(tabs), f"{time.time()-t0:.0f}s", flush=True)
        time.sleep(2)
