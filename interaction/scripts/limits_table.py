# Write companion_limits.csv (full grid) and out/companion_summary.json (bottom-line intervals) from companion_M1_*.json.
import json, sys, math
import numpy as np
W = sys.argv[1]
rows = []; summ = {}
def intervals(fr, P, thr):
    ok = fr >= thr; out = []; i = 0
    while i < len(P):
        if ok[i]:
            j = i
            while j + 1 < len(P) and ok[j + 1]: j += 1
            out.append((P[i], P[j])); i = j + 1
        else: i += 1
    return out
def fmtP(d):
    return f"{d:.3g} d" if d < 365.25 else f"{d/365.25:.3g} yr"
for M1 in ('0.9', '0.45'):
    d = json.load(open(f'{W}/out/companion_M1_{M1}.json'))
    for s, r in d.items():
        P = np.array(r['periods_d']); M = np.array(r['masses']); plx = r['plx']; m1 = float(M1)
        F = {k: np.array(v) for k, v in r['frac'].items()}
        for im, M2 in enumerate(M):
            Mt = m1 + M2; a = (Mt * (P / 365.25) ** 2) ** (1 / 3); al = plx * a * M2 / Mt; K = 212.9 * M2 / Mt ** (2 / 3) / P ** (1 / 3)
            for ip in range(len(P)):
                rows.append((s, r['source_id'], m1, round(M2, 4), round(P[ip], 4), round(P[ip] / 365.25, 5), round(a[ip], 5), round(al[ip], 5), round(K[ip], 4),
                             F['astro'][im, ip], F['rv'][im, ip], F['rv2'][im, ip], F['all'][im, ip]))
        lM = np.log(M)
        for mq in (0.08, 0.2, 0.3, 0.6, 1.0, 1.4):
            # linear interpolation in log mass of the excluded fraction, per period
            fr = np.array([np.interp(math.log(mq), lM, F['all'][:, ip]) for ip in range(len(P))])
            key = f'{s}|M1={M1}|M2={mq}'
            summ[key] = {f'ge{int(t*100)}': [[fmtP(a), fmtP(b), a, b] for a, b in intervals(fr, P, t)] for t in (0.9, 0.5)}
            summ[key]['min_frac_P_le_100yr'] = float(fr[P <= 36525].min()); summ[key]['P_at_min'] = float(P[P <= 36525][np.argmin(fr[P <= 36525])])
hdr = 'star,source_id,M1_Msun,M2_Msun,P_days,P_yr,a_au,photocentre_alpha_mas,K_kms_sini1,frac_excl_astrometry,frac_excl_rv_scatter,frac_excl_second_epoch_rv,frac_excl_combined\n'
with open(f'{W}/companion_limits.csv', 'w') as f:
    f.write('# Fraction of isotropic random orientations (300 per cell) of a DARK companion on a circular orbit that is excluded by the stated tests; '
            'astrometry: Gaia DR4 epoch astrometry, sinusoid (P<=4000 d) and acceleration tests at p<0.025 each; RV: Gaia RV scatter p<0.025; second epoch: LAMOST MRS vs Gaia DR4 mean RV at 2.24 control sigma. '
            'Combined = union (>=90% confidence overall). See CRITERIA.md and RESULTS.md.\n')
    f.write(hdr)
    for r in rows: f.write(','.join(str(x) if not isinstance(x, float) else f'{x:.6g}' for x in r) + '\n')
json.dump(summ, open(f'{W}/out/companion_summary.json', 'w'), indent=1)
for k, v in summ.items():
    if 'M2=0.6' in k or 'M2=0.08' in k or 'M2=1.4' in k:
        print(k, '>=90%:', [(a, b) for a, b, *_ in v['ge90']], ' >=50%:', [(a, b) for a, b, *_ in v['ge50']], ' min frac P<=100yr %.3f at %.3g d' % (v['min_frac_P_le_100yr'], v['P_at_min']))
print(len(rows), 'rows')
