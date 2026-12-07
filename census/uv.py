import requests, time, json, pandas as pd, numpy as np
V = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
D = "./census"; T = "./infrared"
c = pd.read_csv(f"{D}/candidates9.csv", dtype={"source_id": str})
extra = pd.DataFrame([dict(source_id="6531548395584818048", ra=356.626, dec=-44.898, G=11.45, bp_rp=0.813), dict(source_id="1713021459465748992", ra=199.486, dec=76.416, G=11.81, bp_rp=0.829)])
c = pd.concat([c, extra], ignore_index=True)
rows = []
for _, s in c.iterrows():
    out = dict(source_id=s.source_id)
    for src, cols in (("II/335/galex_ais", "NUVmag,e_NUVmag,FUVmag,e_FUVmag,Nafl,Fafl"), ("II/328/allwise", "W1mag,W2mag,W3mag,W4mag,e_W3mag,e_W4mag,qph,ccf"), ("II/246/out", "Jmag,Hmag,Kmag,Qflg")):
        for a in range(3):
            try:
                r = requests.get(V, params={"-source": src, "-c": f"{s.ra} {s.dec:+}", "-c.rs": "4", "-out": cols, "-out.max": "1", "-sort": "_r"}, timeout=90)
                if r.status_code == 200: break
            except Exception as e: time.sleep(10)
        L = [l for l in r.text.split("\n") if l and not l.startswith("#")]
        if len(L) >= 4:
            for h, x in zip(L[0].split("\t"), L[3].split("\t")): out[h] = x.strip()
        time.sleep(0.7)
    rows.append(out)
u = pd.DataFrame(rows).merge(c[["source_id", "G", "bp_rp"]], on="source_id")
for k in ("NUVmag", "FUVmag", "W1mag", "W2mag", "W3mag", "W4mag", "Jmag", "Hmag", "Kmag"):
    if k in u: u[k] = pd.to_numeric(u[k], errors="coerce")
# comparison relation NUV-G vs colour from the earlier normal-star sample
g = pd.read_csv(f"{T}/galex_sample.csv", low_memory=False); h = pd.read_csv(f"{T}/galex_sample_hits.csv")
gc = [x for x in g.columns if x.lower() in ("gaiaedr3", "source_id")][0]
z = g.merge(h, left_on=gc, right_on="GaiaEDR3"); z = z[(z.NUVmag.notna()) & (z.Nafl == 0) & (z.NUVmag > 13.5)]
bp = z["bp_rp"] if "bp_rp" in z else z["m_BP"] - z["m_RP"]; G = z["m_G"] if "m_G" in z else z["phot_g_mean_mag"]
y = z.NUVmag - G; ok = bp.between(0.65, 1.0); p = np.polyfit(bp[ok], y[ok], 2); res = y[ok] - np.polyval(p, bp[ok]); sc = 1.4826 * np.median(np.abs(res - np.median(res)))
print("comparison stars", int(ok.sum()), "scatter", round(sc, 2))
u["NUV_G"] = u.NUVmag - u.G; u["NUV_excess"] = np.polyval(p, u.bp_rp) - u.NUV_G     # positive = brighter in the ultraviolet than normal
u["FUV_G"] = u.FUVmag - u.G; u["K_W3"] = u.Kmag - u.W3mag; u["W1_W2"] = u.W1mag - u.W2mag; u["G_K"] = u.G - u.Kmag
pd.set_option("display.width", 250)
print(u[["source_id", "G", "bp_rp", "NUVmag", "FUVmag", "NUV_G", "NUV_excess", "FUV_G", "G_K", "W1_W2", "K_W3", "W3mag", "W4mag", "qph"]].round(2).to_string(index=False))
u.to_csv(f"{D}/candidates_uv_ir.csv", index=False)
