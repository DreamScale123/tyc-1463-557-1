# Extension of Part B below the 1-day grid edge (stripped-star / pre-ELM reading): P = 0.05-1 d, luminous star M1 = 0.2 Msun
# (also 0.9 for comparison). Gaia RV scatter test only (same rule as companion.py: noncentral chi2, N-1 dof, noise = observed std,
# reject at p < 0.025). For P << the 5.5-yr window the per-transit phases are effectively random, so epoch times are drawn
# uniformly over the window. Astrometry is not used here (photocentre orbit < 0.01 mas).
import json, sys, math
import numpy as np
from scipy.stats import ncx2
W = sys.argv[1]; RV = json.load(open(f'{W}/dl/rv_summary.json')); rng = np.random.default_rng(11)
periods = np.exp(np.linspace(math.log(0.05), math.log(1.0), 14)); masses = np.exp(np.linspace(math.log(0.05), math.log(1.4), 28)); NOR = 2000
out = {}
for M1 in (0.2, 0.9):
    for s, r in RV.items():
        N = int(r['n']); so = float(r['std'])
        t = rng.uniform(0, 2000, size=(N,)); cosi = rng.uniform(0, 1, NOR); sini = np.sqrt(1 - cosi**2); ph0 = rng.uniform(0, 2*math.pi, NOR)
        fr = np.zeros((len(masses), len(periods)))
        for ip, P in enumerate(periods):
            v = np.cos(2*math.pi*t[:, None]/P + ph0[None, :]) * sini[None, :]; u = np.sum((v - v.mean(0))**2, 0)
            for im, M2 in enumerate(masses):
                K = 212.9 * M2 / (M1 + M2)**(2/3) / P**(1/3); lam = u * K**2 / so**2
                fr[im, ip] = np.mean(ncx2.cdf(N, N - 1, np.maximum(lam, 1e-12)) < 0.025)
        lm = np.log(masses)
        row = {f'M2={mq}': [round(float(np.interp(math.log(mq), lm, fr[:, ip])), 4) for ip in range(len(periods))] for mq in (0.05, 0.08, 0.2, 0.6, 1.0, 1.4)}
        # smallest companion mass excluded for >= 90% of orientations, per period
        m90 = []
        for ip in range(len(periods)):
            ok = np.where(fr[:, ip] >= 0.9)[0]; m90.append(round(float(masses[ok[0]]), 3) if len(ok) else None)
        out[f'{s}|M1={M1}'] = dict(periods_d=[round(p, 4) for p in periods], frac_excluded=row, min_mass_excluded_90pct=m90, N=N, std=so)
        print(s, 'M1', M1, 'N', N, 'std', so, 'min M2 excluded at >=90%:', m90[0], '(P=0.05 d) ...', m90[-1], '(P=1 d)', ' frac for 0.6 Msun:', min(row['M2=0.6']))
json.dump(out, open(f'{W}/out/short_period_rv.json', 'w'), indent=1)
