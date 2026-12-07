# Positive controls for arch_search.py: stars with known archive spectra must return rows through the same queries.
import requests, time, json
H = {"User-Agent": "astro-archive-client/1.0"}
def tap(url, q, fmt="csv"):
    try:
        r = requests.post(url, data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": fmt, "QUERY": q}, headers=H, timeout=120)
        return r.text if r.status_code == 200 else f"ERR HTTP {r.status_code}: {r.text[:300]}"
    except Exception as e: return "ERR " + repr(e)[:200]
def n(t): return t[:200] if t.startswith("ERR") else max(len([l for l in t.strip().split("\n") if l.strip()]) - 1, 0)
C = [("HD 10700 tau Cet", 26.0170, -15.9375, 0.02), ("51 Peg", 344.3665, 20.7689, 0.01), ("HD 209458", 330.7950, 18.8843, 0.004), ("HD 189733", 300.1821, 22.7097, 0.004)]
for name, ra, de, rad in C:
    o = {}
    o["ESO"] = n(tap("https://archive.eso.org/tap_obs/sync", f"SELECT TOP 50 target_name, instrument_name, obs_collection, em_res_power, snr, t_exptime, t_min, dp_id FROM ivoa.ObsCore WHERE dataproduct_type='spectrum' AND CONTAINS(POINT('ICRS', s_ra, s_dec), CIRCLE('ICRS', {ra}, {de}, {rad}))=1")); time.sleep(2)
    o["ESO_raw"] = n(tap("https://archive.eso.org/tap_obs/sync", f"SELECT TOP 40 object, instrument, dp_cat, dp_type, exposure, date_obs, prog_id FROM dbo.raw WHERE dp_cat='SCIENCE' AND ra BETWEEN {ra - 2*rad} AND {ra + 2*rad} AND dec BETWEEN {de - rad} AND {de + rad}")); time.sleep(2)
    o["CADC"] = n(tap("https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/argus/sync", f"SELECT TOP 40 o.collection, o.instrument_name, o.target_name, p.dataProductType, p.energy_resolvingPower, p.time_exposure, p.time_bounds_lower, p.productID FROM caom2.Observation AS o JOIN caom2.Plane AS p ON o.obsID = p.obsID WHERE p.dataProductType = 'spectrum' AND INTERSECTS(CIRCLE('ICRS', {ra}, {de}, {rad}), p.position_bounds) = 1")); time.sleep(2)
    for inst in ("koa_hires", "koa_kpf"):
        o["KOA_" + inst] = n(tap("https://koa.ipac.caltech.edu/TAP/sync", f"SELECT TOP 40 koaid, object, targname, date_obs, elaptime, progid FROM {inst} WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {de}, {rad}))=1")); time.sleep(1.5)
    print(name, o, flush=True)
