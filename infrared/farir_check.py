"""Far-infrared check: is there any catalogued far-IR / submm source at TYC 1463-557-1, S1, S2 (cold waste-heat loophole)?"""
import requests, sys
T = {"TYC 1463-557-1": (206.4468585, 18.2510571), "S1": None, "S2": (18.692724, 37.876997)}
U = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
CATS = [("II/125/main", "IRAS PSC", 90), ("II/156A/main", "IRAS FSC", 90), ("II/298/fis", "AKARI FIS 65-160um", 60), ("II/297/irc", "AKARI IRC 9/18um", 20),
        ("VIII/106", "Herschel PACS PSC", 30), ("VIII/112", "Herschel SPIRE PSC", 40), ("J/A+A/594/A26", "Planck PCCS2", 300), ("II/328/allwise", "AllWISE", 6), ("II/311/wise", "WISE all-sky", 6)]
def cone(src, ra, de, rad):
    r = requests.get(U, params={"-source": src, "-c": f"{ra} {de}", "-c.rs": rad, "-out.max": 10, "-out.add": "_r", "-out": "**"}, timeout=120)
    L = [l for l in r.text.split("\n") if l and not l.startswith("#")]
    out = []; h = None
    for l in L:
        v = [x.strip() for x in l.split("\t")]
        if h is None or (v and v[0] == "_r"): h = v; continue
        if len(v) == len(h) and v[0].replace(".", "").isdigit(): out.append(dict(zip(h, v)))
    return out
import io, pandas as pd
# S1 position from Gaia id
try:
    r = requests.get(U, params={"-source": "I/355/gaiadr3", "Source": "817780125554614912", "-out": "RA_ICRS,DE_ICRS", "-out.max": 2}, timeout=90)
    L = [l for l in r.text.split("\n") if l and not l.startswith("#")]; v = L[3].split("\t"); T["S1"] = (float(v[0]), float(v[1]))
except Exception as e: print("S1 pos ERR", e)
for n, p in T.items():
    if p is None: continue
    print("==", n, p)
    for src, lab, rad in CATS:
        try:
            rows = cone(src, p[0], p[1], rad)
            if not rows: print(f"   {lab:22s} ({src}, {rad} arcsec): nothing"); continue
            for d in rows[:3]:
                keep = {k: d[k] for k in d if k in ("_r","Fnu_12","Fnu_25","Fnu_60","Fnu_100","q_Fnu_60","q_Fnu_100","S65","S90","S140","S160","q_S90","S09","S18","W1mag","W2mag","W3mag","W4mag","e_W3mag","e_W4mag","snr3","snr4","qph","ccf","ex","Flux","F100","F160","F70","F250","F350","F500") and d[k] != ""}
                print(f"   {lab:22s} ({src}):", keep if len(keep) > 1 else dict(list(d.items())[:10]))
        except Exception as e: print(f"   {lab} ERR {str(e)[:80]}")
