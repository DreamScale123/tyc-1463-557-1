import requests, time, pandas as pd, numpy as np
V = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
D = "census"; T = "earlier_rounds"
s = dict(source_id="1150102120571406208", ra=92.244659, dec=85.473316, G=12.352, bp_rp=0.832)
out = dict(s)
for src, cols in (("II/335/galex_ais", "NUVmag,e_NUVmag,FUVmag,e_FUVmag,Nafl,Fafl"), ("II/328/allwise", "W1mag,W2mag,W3mag,W4mag,e_W3mag,e_W4mag,qph,ccf"), ("II/246/out", "Jmag,Hmag,Kmag,Qflg")):
    for a in range(3):
        try:
            r = requests.get(V, params={"-source": src, "-c": f"{s['ra']} {s['dec']:+}", "-c.rs": "4", "-out": cols, "-out.max": "1", "-sort": "_r"}, timeout=90, headers={"User-Agent": "astro-archive-client/1.0"})
            if r.status_code == 200: break
        except Exception as e: time.sleep(10)
    L = [l for l in r.text.split("\n") if l and not l.startswith("#")]
    if len(L) >= 4:
        for h, x in zip(L[0].split("\t"), L[3].split("\t")): out[h] = x.strip()
    else: print(src, "no row")
    time.sleep(0.7)
print(out)
g = pd.read_csv(f"{T}/galex_sample.csv", low_memory=False); h = pd.read_csv(f"{T}/galex_sample_hits.csv")
gc = [x for x in g.columns if x.lower() in ("gaiaedr3", "source_id")][0]
z = g.merge(h, left_on=gc, right_on="GaiaEDR3"); z = z[(z.NUVmag.notna()) & (z.Nafl == 0) & (z.NUVmag > 13.5)]
bp = z["bp_rp"] if "bp_rp" in z else z["m_BP"] - z["m_RP"]; G = z["m_G"] if "m_G" in z else z["phot_g_mean_mag"]
y = z.NUVmag - G; ok = bp.between(0.65, 1.0); p = np.polyfit(bp[ok], y[ok], 2); res = y[ok] - np.polyval(p, bp[ok]); sc = 1.4826 * np.median(np.abs(res - np.median(res)))
print("comparison stars", int(ok.sum()), "scatter", round(sc, 2))
if out.get("NUVmag"):
    nuv = float(out["NUVmag"]); ex = np.polyval(p, s["bp_rp"]) - (nuv - s["G"])
    print(f"NUV {nuv:.2f}  NUV-G {nuv - s['G']:.2f}  NUV excess {ex:+.2f} mag (positive = brighter in UV than normal) = factor {10**(0.4*ex):.2f}")
u = pd.read_csv(f"{D}/candidates_uv_ir.csv", dtype={"source_id": str})
print(u[["source_id", "bp_rp", "NUV_G", "NUV_excess", "G_K", "W1_W2"]].round(2).to_string(index=False))
for k in ("Kmag", "W1mag", "W2mag"):
    if out.get(k): out[k] = float(out[k])
if out.get("Kmag"): print("G-K", round(s["G"] - out["Kmag"], 2), "W1-W2", round(out.get("W1mag", np.nan) - out.get("W2mag", np.nan), 2))
