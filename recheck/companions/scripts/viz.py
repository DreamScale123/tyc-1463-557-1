import requests, sys, time
UA = {"User-Agent": "astro-archive-client/1.0"}
def viz(source, ra, dec, rad_arcsec, out, cols="**"):
    p = {"-source": source, "-c": f"{ra} {dec:+}", "-c.rs": str(rad_arcsec), "-out": cols, "-out.max": "50", "-out.add": "_r"}
    for k in range(3):
        try:
            r = requests.get("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", params=p, headers=UA, timeout=120)
            r.raise_for_status(); open(out, "w").write(r.text); return r.text
        except Exception as e:
            print("retry", e, file=sys.stderr); time.sleep(10 * (k + 1))
    raise RuntimeError("vizier failed")
def rows(txt):
    L = [l for l in txt.splitlines() if l and not l.startswith("#")]
    return L
if __name__ == "__main__":
    print(rows(viz(sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]))[:8])
