# Resumable LAMOST DR10 v2.0 LRS spectrum downloader. Args: obsid_list_file out_dir [n_threads<=2]
import requests, sys, os, time, threading, queue
H={"User-Agent":"astro-archive-client/1.0"}
lst, outdir = sys.argv[1], sys.argv[2]; nth=min(int(sys.argv[3]) if len(sys.argv)>3 else 1, 2)
os.makedirs(outdir,exist_ok=True)
ids=[l.strip() for l in open(lst) if l.strip() and l.strip()!="obsid"]
q=queue.Queue()
for i in ids:
    if not os.path.exists(f"{outdir}/{i}.fits"): q.put(i)
log=open(f"{outdir}/../dl_{os.path.basename(lst)}.log","a"); lock=threading.Lock(); stats={"ok":0,"fail":0,"bytes":0}; t0=time.time()
def work():
    s=requests.Session(); s.headers.update(H)
    while True:
        try: i=q.get_nowait()
        except queue.Empty: return
        for att in range(4):
            try:
                r=s.get(f"https://www.lamost.org/dr10/v2.0/spectrum/fits/{i}",timeout=90)
                if r.status_code==200 and len(r.content)>2000:
                    tmp=f"{outdir}/{i}.part"; open(tmp,"wb").write(r.content); os.replace(tmp,f"{outdir}/{i}.fits")
                    with lock: stats["ok"]+=1; stats["bytes"]+=len(r.content)
                    break
                with lock: log.write(f"{i} status {r.status_code} len {len(r.content)}\n")
                if r.status_code in (404,): break
            except Exception as e:
                with lock: log.write(f"{i} err {repr(e)[:150]}\n")
            time.sleep(5*(att+1))
        else:
            with lock: stats["fail"]+=1
        with lock:
            n=stats["ok"]+stats["fail"]
            if n%50==0: log.write(f"{time.time()-t0:.0f}s ok={stats['ok']} fail={stats['fail']} MB={stats['bytes']/1e6:.1f}\n"); log.flush()
th=[threading.Thread(target=work) for _ in range(nth)]
[t.start() for t in th]; [t.join() for t in th]
log.write(f"DONE {time.time()-t0:.0f}s ok={stats['ok']} fail={stats['fail']} MB={stats['bytes']/1e6:.1f}\n"); log.close()
