import requests, json, sys, time
UA = {"User-Agent": "astro-archive-client/1.0", "Content-type": "application/x-www-form-urlencoded", "Accept": "text/plain"}
def mast(req, out):
    for k in range(4):
        try:
            r = requests.post("https://mast.stsci.edu/api/v0/invoke", data="request=" + requests.utils.quote(json.dumps(req)), headers=UA, timeout=180)
            r.raise_for_status()
            open(out, "w").write(r.text); return json.loads(r.text)
        except Exception as e:
            print("retry", e, file=sys.stderr); time.sleep(20 * (k + 1))
    raise RuntimeError("mast failed")
if __name__ == "__main__":
    nm, ra, dec = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    a = mast({"service": "Mast.Galex.Catalog", "params": {"ra": ra, "dec": dec, "radius": 0.0042}, "format": "json", "pagesize": 2000}, f"dl/galex/cat_{nm}.json")
    print(nm, "catalog rows", len(a.get("data", [])))
    time.sleep(2)
    b = mast({"service": "Mast.Caom.Cone", "params": {"ra": ra, "dec": dec, "radius": 0.02}, "format": "json", "pagesize": 2000,
              "columns": "obs_collection,obs_id,target_name,filters,t_exptime,s_ra,s_dec,dataproduct_type,project,t_min"}, f"dl/galex/caom_{nm}.json")
    rows = [r for r in b.get("data", []) if r.get("obs_collection") == "GALEX"]
    print(nm, "CAOM GALEX obs", len(rows))
    for r in rows: print("   ", r.get("obs_id"), r.get("target_name"), r.get("filters"), r.get("t_exptime"), r.get("project"), round(r.get("s_ra"),3), round(r.get("s_dec"),3))
