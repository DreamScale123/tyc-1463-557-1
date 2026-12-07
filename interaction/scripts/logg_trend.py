# Gravity check: how does LAMOST MRS CNN (and LASP) log g respond to the luminosity offset dMG among ordinary stars, and where do
# T, S1, S2 fall?  At fixed mass and Teff, log g = const + 0.4 dMG (g ~ M/R^2, L ~ R^2 Teff^4).  Fit log g = a + b*dMG + c*(Teff-5700)/100
# + d*[Fe/H] on stars with -1.2 < dMG < 1.3, RUWE < 1.4, S/N > 30, BP-RP 0.70-0.92; extrapolate to the targets' dMG and compare.
import sys, glob, json
import numpy as np, pandas as pd
W = sys.argv[1]
P = pd.read_csv(f'{W}/dl/vz/lam_pool.csv', dtype={'GaiaDR3': 'Int64'}); P = P[P.coadd == 1].sort_values('snr', ascending=False).drop_duplicates('GaiaDR3')
g = pd.concat([pd.read_csv(f'{W}/dl/lam_gaia2_{k}.csv') for k in range(3)]).drop_duplicates('source_id'); g = g[g.parallax > 0]
pool = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{W}/dl/ctrl_pool_[0-9].csv'))]); pool = pool[pool.parallax > 0]
pool['MG'] = pool.phot_g_mean_mag + 5 * np.log10(pool.parallax / 100); bins = np.arange(0.64, 1.0, 0.02)
med = pool.groupby(np.digitize(pool.bp_rp, bins)).MG.median()
g['MG'] = g.phot_g_mean_mag + 5 * np.log10(g.parallax / 100); g['dMG'] = g.MG - pd.Series(np.digitize(g.bp_rp, bins)).map(med).values
m = P.merge(g, left_on='GaiaDR3', right_on='source_id'); m = m[(m.parallax_over_error > 10) & m.bp_rp.between(0.70, 0.92) & (m.snr > 30) & (m.ruwe < 1.4)]
TG = {1247688175582546688: 'T', 817780125554614912: 'S1', 369906845803082880: 'S2'}; m['tgt'] = m.GaiaDR3.map(TG)
out = {}
for q, tcol in (('loggcnn', 'Teffcnn'), ('logglasp', 'Tefflasp')):
    d = m[m[q].notna() & m[tcol].notna()]; fit = d[d.tgt.isna() & d.dMG.between(-1.2, 1.3)]
    X = lambda z: np.vstack([np.ones(len(z)), z.dMG, (z[tcol] - 5700) / 100, z['[Fe/H]cnn']]).T
    b, *_ = np.linalg.lstsq(X(fit), fit[q].values, rcond=None); r = fit[q].values - X(fit) @ b
    keep = np.abs(r) < 4 * 1.4826 * np.median(np.abs(r)); b, *_ = np.linalg.lstsq(X(fit[keep]), fit[keep][q].values, rcond=None)
    r = fit[keep][q].values - X(fit[keep]) @ b; s = 1.4826 * np.median(np.abs(r))
    # residual scatter for the faintest normal stars (dMG 0.7-1.3)
    ff = fit[keep]; rf = ff[q].values - X(ff) @ b; sf = 1.4826 * np.median(np.abs(rf[ff.dMG.values > 0.7] - np.median(rf[ff.dMG.values > 0.7])))
    tg = {}
    for _, t in d[d.tgt.notna()].iterrows():
        pred = float((X(pd.DataFrame([t])) @ b)[0]); tg[t.tgt] = dict(logg=float(t[q]), dMG=round(float(t.dMG), 2), predicted_by_trend=round(pred, 3), resid=round(float(t[q]) - pred, 3),
                                                                 z=round((float(t[q]) - pred) / s, 2),
                                                                 predicted_if_physical_slope_0p4=round(float(b[0] + 0.4 * t.dMG + b[2] * (t[tcol] - 5700) / 100 + b[3] * t['[Fe/H]cnn']), 3))
    out[q] = dict(n=int(keep.sum()), coef=dict(a=b[0], slope_dMG=b[1], teff_per100K=b[2], feh=b[3]), resid_sigma=s, resid_sigma_faint=sf, targets=tg)
    print(q, 'n', keep.sum(), 'slope d(logg)/d(dMG) =', round(b[1], 3), '(physical, fixed mass: 0.40)', 'sigma', round(s, 3), 'faint-end sigma', round(sf, 3)); print(tg)
json.dump(out, open(f'{W}/out/logg_trend.json', 'w'), indent=1)
