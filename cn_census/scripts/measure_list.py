"""Measure all indices for a list of obsids (one per line). Resumable JSONL output. Run with python3 -I.
usage: python3 -I measure_list.py obsids.txt out.jsonl"""
import sys, os, json
sys.path.insert(0, "./scripts")
import cnmeas
from multiprocessing import Pool
ids = [int(l) for l in open(sys.argv[1]) if l.strip()]
out = sys.argv[2]; done = set()
if os.path.exists(out):
    for l in open(out):
        try: done.add(json.loads(l)["spec"])
        except Exception: pass
todo = [i for i in ids if i not in done and cnmeas.path(i)]
def f(ob):
    try: return cnmeas.measure(ob)
    except Exception as e: return dict(spec=ob, error=repr(e)[:200])
with Pool(2) as p, open(out, "a") as fo:
    for r in p.imap_unordered(f, todo, chunksize=8):
        if r: fo.write(json.dumps({k: (None if isinstance(v, float) and v != v else v) for k, v in r.items()}) + "\n")
print("measured", len(todo), "missing files", sum(1 for i in ids if not cnmeas.path(i)))
