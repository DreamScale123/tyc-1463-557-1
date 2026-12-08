"""Part B supplementary (non-blind): download DR19 Astra mwmStar spectra (APOGEE/APO coadds) for S1 and matched
normal-luminosity ASPCAP controls. Controls: apo25m, Teff +-80 K, logg +-0.15, [Fe/H] +-0.10 of S1's ASPCAP values,
S/N 80-400, flag_bad False, |dMG|<0.3 from the Part A ASPCAP ridge; one per star. Files saved in dl/mwm (untrusted)."""
import sys, os, json, time
sys.path.insert(0, "recheck/abundances/code")
import numpy as np, pandas as pd
import net
from ctl import absmag
B = "recheck/abundances"
OUT = f"{B}/dl/mwm"; os.makedirs(OUT, exist_ok=True)
SID = 817780125554614912
pool = pd.read_csv(f"{B}/q/ctl_aspcap_pool.csv", skiprows=1)
for c in pool.columns:
    if pool[c].dtype == object and c not in ("telescope", "release", "short_grid_name"):
        pool[c] = pd.to_numeric(pool[c], errors="coerce")
pool = pool.replace(-9999, np.nan)
rid = json.load(open(f"{B}/q/res_aspcap_S1.json"))["windows"]["ridge"]
pool["MG"] = absmag(pool.g_mag, pool.plx); pool["BPRP"] = pool.bp_mag - pool.rp_mag
pool["dMG"] = pool.MG - (rid[0] + rid[1] * pool.BPRP + rid[2] * pool.fe_h)
s = pool[pool.gaia_dr3_source_id == SID].iloc[0]
c = pool[(pool.gaia_dr3_source_id != SID) & (pool.telescope == "apo25m") & (np.abs(pool.teff - s.teff) <= 80)
         & (np.abs(pool.logg - s.logg) <= 0.15) & (np.abs(pool.fe_h - s.fe_h) <= 0.10) & pool.snr.between(80, 400)
         & ((pool.flag_bad == 0) | (pool.flag_bad == False)) & (np.abs(pool.dMG) < 0.3) & pool.c_h.notna()]
c = c.sort_values("snr", ascending=False).drop_duplicates("sdss_id")
MAXN = int(sys.argv[1]) if len(sys.argv) > 1 else 400
c = c.sample(n=min(MAXN, len(c)), random_state=1) if len(c) > MAXN else c
print("S1 sdss_id", int(s.sdss_id), "controls selected", len(c), flush=True)
c.to_csv(f"{B}/q/partB_apogee_spec_controls.csv", index=False)
ids = [int(s.sdss_id)] + [int(x) for x in c.sdss_id]
ok = 0; nf = 0
for k, i in enumerate(ids):
    st = str(i); fn = f"{OUT}/mwmStar-0.6.0-{st}.fits"
    if os.path.exists(fn) and os.path.getsize(fn) > 10000:
        ok += 1; continue
    url = f"https://data.sdss.org/sas/dr19/spectro/astra/0.6.0/spectra/star/{st[-4:-2]}/{st[-2:]}/mwmStar-0.6.0-{st}.fits"
    try:
        r = net.S.get(url, timeout=60)
        if r.status_code == 404:
            nf += 1; continue
        r.raise_for_status()
        open(fn, "wb").write(r.content); ok += 1
    except Exception as e:
        print("fail", i, repr(e)[:150], flush=True)
    if k % 50 == 0:
        print(k, "done", ok, flush=True)
    time.sleep(0.15)
print("downloaded", ok, "of", len(ids), "not found (404)", nf)
