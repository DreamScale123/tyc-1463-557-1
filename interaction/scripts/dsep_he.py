# Part D: effect of helium at fixed Teff on the main sequence, from Dartmouth (DSEP) isochrones on Zenodo 13810675
# (Clontz et al. omega Cen set; [Fe/H] = -0.25, [a/Fe] = +0.2 and +0.4, CNO-enhanced mixture; Y = primordial+dY/dZ vs Y = 0.40).
import sys, zipfile, re, io, json
import numpy as np
Z = zipfile.ZipFile(sys.argv[1]); out = {}
def read(name):
    txt = Z.read(name).decode(); hdr = re.search(r"#\s*([\d.]+)\s+([\d.]+)\s+([\dE.+-]+)\s+([\dE.+-]+)\s+([-\d.]+)\s+([-\d.]+)", txt)
    Y, Zm, feh = float(hdr.group(2)), float(hdr.group(3)), float(hdr.group(5)); blocks = {}
    for b in txt.split("#AGE=")[1:]:
        age = float(b.split()[0]); rows = [l.split()[:5] for l in b.splitlines()[2:] if l.strip() and not l.startswith("#")]
        a = np.array(rows, float); blocks[age] = a    # EEP, M, logTeff, logg, logL
    return Y, Zm, feh, blocks
for afe in ("afep2", "afep4"):
    for feh in ("fehm02", "fehm05"):
        base = f"updated_dotter_isochrones/HST_WFC3/{feh}{afe}"
        Y0, Z0, f0, b0 = read(base + ".HST_WFC3"); Y1, Z1, f1, b1 = read(base + "y40.HST_WFC3")
        for age in (5.0, 8.0, 10.0, 13.0):
            r = {}
            for lab, Yv, bb in (("lo", Y0, b0), ("hi", Y1, b1)):
                a = bb[age]; ms = a[(a[:, 3] > 4.0)]   # dwarfs only (before turnoff): log g > 4
                # keep the monotonic lower main sequence up to the turnoff (max Teff)
                k = int(np.argmax(ms[:, 2])); ms = ms[:k + 1]
                T = 10 ** ms[:, 2]
                if T.max() < 5700: r[lab] = None; continue
                r[lab] = dict(Y=Yv, M=float(np.interp(5700, T, ms[:, 1])), logL=float(np.interp(5700, T, ms[:, 4])), logg=float(np.interp(5700, T, ms[:, 3])))
            if r["lo"] and r["hi"]:
                dY = r["hi"]["Y"] - r["lo"]["Y"]; dL = r["hi"]["logL"] - r["lo"]["logL"]
                out[f"{feh}{afe} age{age:g}"] = dict(feh=f0, Z=Z0, lo=r["lo"], hi=r["hi"], dY=dY, dlogL=dL, dlogL_dY=dL / dY, dlogg=r["hi"]["logg"] - r["lo"]["logg"], dM=r["hi"]["M"] - r["lo"]["M"])
                print(f"{feh}{afe} [Fe/H]={f0} age {age:>4} Gyr | Y {r['lo']['Y']:.3f}: M {r['lo']['M']:.3f} logL {r['lo']['logL']:+.3f} logg {r['lo']['logg']:.3f} | Y {r['hi']['Y']:.3f}: M {r['hi']['M']:.3f} logL {r['hi']['logL']:+.3f} logg {r['hi']['logg']:.3f} | dlogL/dY {dL/dY:+.2f}  (dMag/dY {-2.5*dL/dY:+.2f})")
            else:
                print(f"{feh}{afe} age {age}: 5700 K not on the MS for one of the sets", {k: (v is not None) for k, v in r.items()})
json.dump(out, open(sys.argv[2], "w"), indent=1)
