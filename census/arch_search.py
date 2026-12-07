# Search public archives for spectra at the positions of TYC 1463-557-1 and its look-alikes. One request at a time, generic client.
import requests, time, json, io, csv, sys
import pandas as pd
D = "./census"
f = pd.read_csv(f"{D}/flagged.csv", dtype={"source_id": str}).set_index("source_id")
T = [("TYC 1463-557-1", 206.446744, 18.251260), ("S1 817780125554614912", 139.604269, 43.503156), ("S2 369906845803082880", 18.692747, 37.877010),
     ("5040370900425205760", 21.8701, -24.0633), ("4991372058087030144", 2.8407, -44.6289), ("3982809352100554880", 161.5513, 17.4380),
     ("6613514101216190592", 331.9740, -30.4176), ("2969791699878023808", 81.7076, -18.2486), ("4232043314990924416", 310.3869, 2.5700),
     ("6531548395584818048", float(f.loc["6531548395584818048"].ra), float(f.loc["6531548395584818048"].dec)),
     ("1713021459465748992", float(f.loc["1713021459465748992"].ra), float(f.loc["1713021459465748992"].dec))]
H = {"User-Agent": "astro-archive-client/1.0"}
def tap(url, q, fmt="csv"):
    for a in range(3):
        try:
            r = requests.post(url, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": fmt, "QUERY": q}, headers=H, timeout=120)
            if r.status_code == 200: return r.text
            msg = f"HTTP {r.status_code}: {r.text[:200]}"
        except Exception as e: msg = repr(e)[:200]
        time.sleep(15)
    return "ERR " + msg
out = {}
for name, ra, de in T:
    o = {}
    o["ESO"] = tap("https://archive.eso.org/tap_obs/sync", f"SELECT target_name, instrument_name, obs_collection, em_res_power, snr, t_exptime, t_min, dp_id FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND CONTAINS(POINT('ICRS', s_ra, s_dec), CIRCLE('ICRS', {ra}, {de}, 0.0015))=1")
    time.sleep(2)
    o["ESO_raw"] = tap("https://archive.eso.org/tap_obs/sync", f"SELECT TOP 40 object, instrument, dp_cat, dp_type, exposure, date_obs, prog_id FROM dbo.raw WHERE dp_cat='SCIENCE' AND ra BETWEEN {ra - 0.003} AND {ra + 0.003} AND dec BETWEEN {de - 0.002} AND {de + 0.002}")
    time.sleep(2)
    o["CADC"] = tap("https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync", f"SELECT TOP 40 o.collection, o.instrument_name, o.target_name, p.dataProductType, p.energy_resolvingPower, p.time_exposure, p.time_bounds_lower, p.productID FROM caom2.Observation AS o JOIN caom2.Plane AS p ON o.obsID = p.obsID WHERE p.dataProductType = 'spectrum' AND INTERSECTS(CIRCLE('ICRS', {ra}, {de}, 0.0015), p.position_bounds) = 1")
    time.sleep(2)
    for inst in ("koa_hires", "koa_esi", "koa_kpf", "koa_deimos", "koa_lris"):
        o["KOA_" + inst] = tap("https://koa.ipac.caltech.edu/TAP/sync", f"SELECT koaid, object, targname, date_obs, elaptime, progid FROM {inst} WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {de}, 0.002))=1", fmt="csv"); time.sleep(1.5)
    out[name] = o
    def n(t): return "ERR" if t.startswith("ERR") else max(len([l for l in t.strip().split("\n") if l.strip()]) - 1, 0)
    print(name, {k: n(v) for k, v in o.items()}, flush=True)
    json.dump(out, open(f"{D}/arch/hits.json", "w"), indent=1)
