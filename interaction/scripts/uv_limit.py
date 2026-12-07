# B5 ultraviolet: hottest white dwarf that could hide under each star's GALEX flux (pre-set rule, CRITERIA.md):
# NUV: WD flux <= 0.43 x the star's observed NUV flux (3 x 0.13 mag calibration scatter); FUV: WD flux <= the measured FUV flux
# + 2 sigma (S4, artefact-flagged) or <= the AIS detection limit (~19.9 AB, approximate) where the field had FUV exposure and
# GUVcat has no FUV detection. WD = blackbody, Nauenberg (1972) radius; GALEX bands as top-hats (NUV 1771-2831 A, FUV 1344-1786 A),
# photon-weighted mean f_nu. No extinction (cancels to first order for the NUV ratio; makes the FUV limit slightly optimistic).
import json, math, sys
import numpy as np
W = sys.argv[1]
h, c, k = 6.62607e-27, 2.99792e10, 1.380649e-16; Rsun = 6.957e10; pc = 3.0857e18
def Rwd(M): x = M / 1.44; return 0.0112 * math.sqrt(x ** (-2 / 3) - x ** (2 / 3)) * Rsun
def mab(T, M, d, lo, hi):
    lam = np.linspace(lo, hi, 400) * 1e-8; nu = c / lam
    Bnu = 2 * h * nu ** 3 / c ** 2 / np.expm1(h * nu / (k * T)); fnu = math.pi * Bnu * (Rwd(M) / (d * pc)) ** 2
    fm = np.trapezoid(fnu / lam, lam) / np.trapezoid(1 / lam, lam); return -2.5 * math.log10(fm) - 48.6
NUV, FUV = (1771, 2831), (1344, 1786)
# star data: NUV, FUV (or None), FUV status, distance (pc)
stars = {'T': (15.789, None, 'no FUV detection; field FUV exposure 110 s', 99.0), 'S1': (16.224, None, 'no FUV detection; FUV exposure 125 s', 147.3),
         'S2': (None, None, 'outside GALEX AIS coverage (nearest GUVcat sources 15 arcmin away at the field edge; no AIS field centre within 36 arcmin)', 206.8),
         'S3': (17.933, None, 'no FUV detection; FUV exposure 315 s', 202.5), 'S4': (17.970, 21.78 - 2 * 0.30, 'FUV 21.78 +- 0.30 (NUV artefact flag 17); bound = 2 sigma brighter', 298.2)}
FUV_LIM = 19.9
# 0.6 Msun DA cooling ages, approximate values recalled from the Montreal (Bergeron et al.) tracks -- NOT recomputed (host blocked)
cool = [(5000, 4.5e9), (6000, 2.2e9), (8000, 1.2e9), (10000, 6.2e8), (12000, 3.9e8), (15000, 2.2e8), (20000, 6.5e7), (25000, 2.5e7), (30000, 1.1e7), (40000, 3.5e6), (60000, 7e5), (100000, 1e5)]
def age(T):
    Ts, As = zip(*cool); return float(10 ** np.interp(math.log10(T), np.log10(Ts), np.log10(As)))
Tgrid = np.exp(np.linspace(math.log(3000), math.log(150000), 2000))
out = {}
for s, (nuv, fuvb, note, d) in stars.items():
    r = dict(note=note, dist_pc=d)
    for M in (0.4, 0.6, 1.0):
        lims = []
        if nuv is not None:
            mlim = nuv - 2.5 * math.log10(0.43)          # WD NUV magnitude at the allowed flux
            mn = np.array([mab(T, M, d, *NUV) for T in Tgrid]); ok = mn > mlim
            tn = float(Tgrid[ok][-1]) if ok.any() else None; lims.append(('NUV', tn, mlim))
            fl = fuvb if fuvb is not None else FUV_LIM
            mf = np.array([mab(T, M, d, *FUV) for T in Tgrid]); okf = mf > fl
            tf = float(Tgrid[okf][-1]) if okf.any() else None; lims.append(('FUV', tf, fl))
        best = min([x for x in lims if x[1] is not None], key=lambda x: x[1], default=None)
        r[f'M{M}'] = dict(Tmax_NUV=lims[0][1] if lims else None, NUV_mag_limit=lims[0][2] if lims else None,
                          Tmax_FUV=lims[1][1] if len(lims) > 1 else None, FUV_mag_limit=lims[1][2] if len(lims) > 1 else None,
                          Tmax_combined=best[1] if best else None, deciding_band=best[0] if best else None,
                          min_cooling_age_yr_approx=(age(best[1]) if (best and M == 0.6) else None))
    out[s] = r
    print(s, {k: (v if not isinstance(v, dict) else {kk: (round(vv) if isinstance(vv, float) and vv > 100 else (round(vv, 2) if isinstance(vv, float) else vv)) for kk, vv in v.items()}) for k, v in r.items() if k != 'note'})
json.dump(out, open(f'{W}/out/uv_limit.json', 'w'), indent=1)
