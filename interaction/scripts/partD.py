# Part D summary: radius from Gaia L and spectroscopic Teff; log g each reading implies; helium needed (DSEP dlogL/dY at fixed Teff).
import json, math, sys
W = sys.argv[1]
d = json.load(open(f'{W}/out_dsep_he.json'))
k = [v for kk, v in d.items() if 'age13' not in kk]                 # 5-10 Gyr (13 Gyr is near the turnoff at 5,700 K)
dLdY = [v['dlogL_dY'] for v in k]; dMdY = [v['dM'] / v['dY'] for v in k]; dgdY = [v['dlogg'] / v['dY'] for v in k]
print('dlogL/dY range', round(min(dLdY), 2), round(max(dLdY), 2), ' dM/dY', round(min(dMdY), 2), round(max(dMdY), 2), ' dlogg/dY', round(min(dgdY), 2), round(max(dgdY), 2))
stars = {  # M_G, BC_G, Teff (spectroscopic: LAMOST CNN for T,S1,S2; Gaia DR4 ANN for S3,S4), deficit below single-star sequence (mag, five_stars.csv), [M/H]
    'T': (5.62, 0.06, 5640, 0.91, -0.28), 'S1': (5.38, 0.06, 5807, 0.92, -0.18), 'S2': (5.70, 0.06, 5652, 0.84, -0.19), 'S3': (5.53, 0.06, 5626, 0.72, 0.15), 'S4': (5.50, 0.06, 5548, 0.98, -0.10)}
out = {'dlogL_dY_range': [min(dLdY), max(dLdY)], 'dM_dY_range': [min(dMdY), max(dMdY)], 'source': 'Dartmouth isochrones, Zenodo 13810675 (Clontz et al. omega Cen set, CNO-enhanced, [alpha/Fe] +0.2/+0.4, [Fe/H] -0.25/-0.5, Y normal vs 0.40), 5-10 Gyr'}
for s, (MG, BC, T, dm, mh) in stars.items():
    L = 10 ** (-0.4 * (MG + BC - 4.74)); R = math.sqrt(L) * (5772 / T) ** 2
    lg = lambda M: 4.438 + math.log10(M) - 2 * math.log10(R)
    dY = [0.4 * dm / -x for x in dLdY]   # dlogL = -0.4 dm
    Yn = 0.2485 + 1.5 * 0.0134 * 10 ** mh                        # primordial + dY/dZ ~ 1.5 (ranges 1-3 in the literature)
    Mhe = [0.9 + a * b for a, b in zip(dMdY, dY)]
    out[s] = dict(L_Lsun=round(L, 3), Teff=T, R_Rsun=round(R, 3), logg_if_M=dict(M0p18=round(lg(0.18), 2), M0p3=round(lg(0.3), 2), M0p5=round(lg(0.5), 2), M0p9=round(lg(0.9), 2)),
                  deficit_mag=dm, dY_needed=[round(min(dY), 3), round(max(dY), 3)], Y_needed=[round(Yn + min(dY), 2), round(Yn + max(dY), 2)],
                  M_He_reading=[round(min(Mhe), 2), round(max(Mhe), 2)], logg_He_reading=[round(lg(max(min(Mhe), 0.05)), 2), round(lg(max(Mhe)), 2)])
    print(s, out[s])
json.dump(out, open(f'{W}/out/partD.json', 'w'), indent=1)
