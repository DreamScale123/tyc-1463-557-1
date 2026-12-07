# Fetch the all-sky census in source_id ranges through ESA TAP async, one job at a time, splitting any range that
# hangs (> 6 min) or hits the 50,000-row cap. Existing chunk_0..7.csv (ranges k*2^58) are kept.
import requests, time, os, sys, re
D = "./census"
TAP = "https://gea.esac.esa.int/tap-server/tap/async"
BASE = " ".join(open(f"{D}/query.adql").read().split())
def log(*a): print(time.strftime("%H:%M:%S", time.gmtime()), *a, flush=True)
def run(lo, hi, out):
    q = f"{BASE} AND g.source_id >= {lo} AND g.source_id < {hi}"
    loc = None
    for attempt in range(4):
        try:
            r = requests.post(TAP, data=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", PHASE="RUN", QUERY=q), timeout=90, allow_redirects=False)
            loc = r.headers.get("Location")
            if loc: break
            log("submit HTTP", r.status_code)
        except Exception as e: log("submit error", str(e)[:80])
        time.sleep(20 * (attempt + 1))
    if not loc: return "submit_failed"
    t0 = time.time()
    while time.time() - t0 < 360:
        try: ph = requests.get(loc + "/phase", timeout=60).text.strip()
        except Exception as e: ph = "?"
        if ph == "COMPLETED": break
        if ph in ("ERROR", "ABORTED"): log("job", ph); return "error"
        time.sleep(15)
    else:
        try: requests.post(loc + "/phase", data={"PHASE": "ABORT"}, timeout=30)
        except Exception: pass
        return "hung"
    for attempt in range(4):
        try:
            r = requests.get(loc + "/results/result", timeout=900)
            if r.status_code == 200 and r.text.startswith("source_id"):
                open(out, "w").write(r.text); return r.text.count("\n") - 1
            log("download HTTP", r.status_code)
        except Exception as e: log("download error", str(e)[:80])
        time.sleep(30)
    return "download_failed"
work = [(k * 2**58, (k + 1) * 2**58) for k in range(8, 24)]
fails = 0
while work:
    lo, hi = work.pop(0)
    out = f"{D}/part_{lo}_{hi}.csv"
    if os.path.exists(out) and os.path.getsize(out) > 0: log("have", lo, hi); continue
    res = run(lo, hi, out)
    log("range", lo, hi, "->", res)
    if isinstance(res, int) and res < 50000: fails = 0; time.sleep(4); continue
    if isinstance(res, int):            # hit the cap: remove and split
        os.remove(out)
    fails += 1
    if fails > 12: log("too many failures in a row; stopping"); sys.exit(1)
    if hi - lo > 2**52:
        step = (hi - lo) // 4; work = [(lo + i * step, lo + (i + 1) * step) for i in range(4)] + work
    else:
        work.append((lo, hi)); time.sleep(60)
log("ALL DONE")
