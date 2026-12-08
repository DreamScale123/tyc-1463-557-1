"""Where do the stars sit relative to Dartmouth (Zenodo 13810675, omega Cen CNO-enhanced) isochrones of
different Y? For each file and age, find the main-sequence point at the star's Teff and read off logL and mass.
Then interpolate/extrapolate linearly in Y to the star's L."""
import sys, json, glob, os
import numpy as np

B = "recheck/abundances"
ISO = f"{B}/dl/zenodo/iso"


def read_iso(fn):
    hdr = open(fn).read().splitlines()
    Y, Z, Zeff, feh, afe = [float(x) for x in hdr[3].split()[2:7]]
    blocks = {}
    age = None
    for ln in hdr:
        if ln.startswith("#AGE="):
            age = float(ln.split("=")[1].split()[0]); blocks[age] = []
        elif ln.startswith("#") or not ln.strip():
            continue
        elif age is not None:
            v = ln.split()
            blocks[age].append([float(v[1]), float(v[2]), float(v[3]), float(v[4])])  # M, logTeff, logg, logL
    return dict(Y=Y, Z=Z, Zeff=Zeff, feh=feh, afe=afe, ages={a: np.array(b) for a, b in blocks.items()})


def ms_at_teff(arr, logT):
    """First crossing of logT on the lower main sequence (mass increasing, before turnoff)."""
    M, lt, lg, ll = arr.T
    iT = np.argmax(lt)  # turnoff (hottest point)
    lt1, ll1, M1, lg1 = lt[:iT + 1], ll[:iT + 1], M[:iT + 1], lg[:iT + 1]
    if logT < lt1.min() or logT > lt1.max():
        return None
    j = np.where((lt1[:-1] <= logT) & (lt1[1:] > logT))[0]
    if len(j) == 0:
        return None
    j = j[0]; f = (logT - lt1[j]) / (lt1[j + 1] - lt1[j])
    return dict(logL=ll1[j] + f * (ll1[j + 1] - ll1[j]), M=M1[j] + f * (M1[j + 1] - M1[j]), logg=lg1[j] + f * (lg1[j + 1] - lg1[j]))


rad = json.load(open(f"{B}/q/radii.json"))
stars = {s: (rad[s]["Tcolour"]["Teff"][0], rad[s]["Tcolour"]["L_sed"][0], rad[s]["Tcolour"]["Teff"], rad[s]["Tcolour"]["L_sed"]) for s in ["T", "S1", "S2", "S3", "S4"]}
out = {"grid": "Dartmouth isochrones, Zenodo 13810675 (omega Cen C+N+O-enhanced mixtures), HST_ACSWF files", "files": {}, "stars": {}}
files = sorted(glob.glob(f"{ISO}/fehm0[25]afep[24]*.HST_ACSWF"))
isos = {os.path.basename(f).split(".")[0]: read_iso(f) for f in files}
for k, v in isos.items():
    out["files"][k] = dict(Y=v["Y"], Z=v["Z"], Zeff=v["Zeff"], feh=v["feh"], afe=v["afe"])
    print(k, out["files"][k])
for s, (T, L, Tq, Lq) in stars.items():
    logT = np.log10(T); logL = np.log10(L)
    rows = []
    for (fe, af) in [("02", "2"), ("02", "4"), ("05", "2"), ("05", "4")]:
        lo = isos[f"fehm{fe}afep{af}"]; hi = isos[f"fehm{fe}afep{af}y40"]
        for age in [5.0, 8.0, 10.0, 12.0, 15.0]:
            a = ms_at_teff(lo["ages"][age], logT); b = ms_at_teff(hi["ages"][age], logT)
            if a is None or b is None:
                continue
            # linear in Y: logL(Y)
            dY = hi["Y"] - lo["Y"]
            slope = (b["logL"] - a["logL"]) / dY
            Yreq = lo["Y"] + (logL - a["logL"]) / slope if slope != 0 else np.nan
            mslope = (b["M"] - a["M"]) / dY
            Mreq = a["M"] + mslope * (Yreq - lo["Y"])
            # uncertainty in Y from L and T 1-sigma ranges
            dlogL = (np.log10(Lq[2]) - np.log10(Lq[1])) / 2
            # dlogL/dlogT along fixed-Y MS ~ from neighbouring Teff
            a2 = ms_at_teff(lo["ages"][age], np.log10(Tq[2])); b2 = ms_at_teff(hi["ages"][age], np.log10(Tq[2]))
            if a2 and b2:
                s2 = (b2["logL"] - a2["logL"]) / dY
                Y2 = lo["Y"] + (logL - a2["logL"]) / s2
                dY_T = abs(Y2 - Yreq)
            else:
                dY_T = np.nan
            dY_L = abs(dlogL / slope)
            rows.append(dict(feh=lo["feh"], afe=lo["afe"], age=age, Y_lo=lo["Y"], logL_lo=a["logL"], M_lo=a["M"], logg_lo=a["logg"],
                             Y_hi=hi["Y"], logL_hi=b["logL"], M_hi=b["M"], logg_hi=b["logg"], Y_req=float(Yreq), M_req=float(Mreq),
                             dY_fromL=float(dY_L), dY_fromT=float(dY_T), extrapolated=bool(Yreq > hi["Y"] or Yreq < lo["Y"])))
    out["stars"][s] = dict(Teff=T, L=L, logL=logL, rows=rows)
    print(f"== {s}: Teff {T:.0f} L {L:.3f} (logL {logL:+.3f})")
    for r in rows:
        print(f"  [Fe/H]={r['feh']:+.2f} [a/Fe]={r['afe']:.1f} age={r['age']:4.1f}: Y={r['Y_lo']:.3f} -> logL {r['logL_lo']:+.3f} M {r['M_lo']:.3f} | "
              f"Y=0.40 -> logL {r['logL_hi']:+.3f} M {r['M_hi']:.3f} | Y_req {r['Y_req']:.3f} (+-{r['dY_fromL']:.3f} L, +-{r['dY_fromT']:.3f} T) M_req {r['M_req']:.3f} extrap={r['extrapolated']}")
json.dump(out, open(f"{B}/q/helium.json", "w"), indent=1)
