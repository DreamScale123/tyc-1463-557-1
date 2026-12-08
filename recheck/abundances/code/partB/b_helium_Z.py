"""Part B (non-blind) check of Part A helium caveat (i): within the Dartmouth omega-Cen grid, how does the
main-sequence L at fixed Teff depend on total Z, and what Y is required at each [Fe/H] file?
Uses helium.py's reader. Files: [Fe/H] = -0.25 (Z=0.040), -0.50 (0.024), -1.00 (0.008), -1.50 (0.0014)."""
import sys, json, glob, os
sys.path.insert(0, "recheck/abundances/code")
import numpy as np
import importlib.util
B = "recheck/abundances"
# re-implement the two helpers (helium.py runs on import)
def read_iso(fn):
    hdr = open(fn, encoding="latin-1").read().splitlines()
    Y, Z, Zeff, feh, afe = [float(x) for x in hdr[3].split()[2:7]]
    blocks = {}; age = None
    for ln in hdr:
        if ln.startswith("#AGE="):
            age = float(ln.split("=")[1].split()[0]); blocks[age] = []
        elif ln.startswith("#") or not ln.strip():
            continue
        elif age is not None:
            v = ln.split(); blocks[age].append([float(v[1]), float(v[2]), float(v[3]), float(v[4])])
    return dict(Y=Y, Z=Z, feh=feh, afe=afe, ages={a: np.array(b) for a, b in blocks.items()})
def ms_at_teff(arr, logT):
    M, lt, lg, ll = arr.T
    iT = np.argmax(lt); lt1, ll1, M1 = lt[:iT + 1], ll[:iT + 1], M[:iT + 1]
    j = np.where((lt1[:-1] <= logT) & (lt1[1:] > logT))[0]
    if len(j) == 0: return None
    j = j[0]; f = (logT - lt1[j]) / (lt1[j + 1] - lt1[j])
    return dict(logL=ll1[j] + f * (ll1[j + 1] - ll1[j]), M=M1[j] + f * (M1[j + 1] - M1[j]))
files = {}
for d in [f"{B}/dl/zenodo/iso", f"{B}/dl/zenodo/iso_more"]:
    for fn in glob.glob(f"{d}/fehm*afep2*.HST_ACSWF"):
        files[os.path.basename(fn).split(".")[0]] = read_iso(fn)
rad = json.load(open(f"{B}/q/radii.json"))
out = {}
for s in ["T", "S1", "S2", "S3", "S4"]:
    T = rad[s]["Tcolour"]["Teff"][0]; L = rad[s]["Tcolour"]["L_sed"][0]; logT = np.log10(T); logL = np.log10(L)
    print(f"== {s} Teff {T:.0f} logL {logL:+.3f}")
    out[s] = []
    for fe in ["02", "05", "10", "15"]:
        lo = files[f"fehm{fe}afep2"]; hi = files[f"fehm{fe}afep2y40"]
        for age in [5.0, 8.0, 10.0]:
            a = ms_at_teff(lo["ages"][age], logT); b = ms_at_teff(hi["ages"][age], logT)
            if a is None or b is None: continue
            slope = (b["logL"] - a["logL"]) / (hi["Y"] - lo["Y"])
            Yreq = lo["Y"] + (logL - a["logL"]) / slope
            Mreq = a["M"] + (b["M"] - a["M"]) / (hi["Y"] - lo["Y"]) * (Yreq - lo["Y"])
            r = dict(feh=lo["feh"], Z=lo["Z"], Y0=lo["Y"], age=age, logL_Y0=a["logL"], M_Y0=a["M"], logL_Y40=b["logL"], Y_req=Yreq, M_req=Mreq)
            out[s].append(r)
            print(f"   [Fe/H] {lo['feh']:+.2f} Z {lo['Z']:.4f} Y0 {lo['Y']:.3f} age {age:4.1f}: MS logL at Teff {a['logL']:+.3f} (M {a['M']:.3f}); Y=0.40 {b['logL']:+.3f}; Y_req {Yreq:.3f} M_req {Mreq:.3f}")
json.dump(out, open(f"{B}/q/partB_helium_Z.json", "w"), indent=1)
