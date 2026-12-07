# Robustness check for the LAMOST MRS CNN [C/Fe]/[N/Fe] outliers of S1 and S2: do OTHER stars that lie below the main sequence
# (same pool, same pipeline) also show raised CNN C and N?  Residuals relative to a fit on normal-luminosity stars:
# q = poly2(Teffcnn) + linear [Fe/H]cnn + log(snr).  Groups by dMG (offset below the pool's median M_G at that BP-RP).
import sys, glob, json
import numpy as np, pandas as pd
W = sys.argv[1]
P = pd.read_csv(f'{W}/dl/vz/lam_pool.csv', dtype={'GaiaDR3': 'Int64'}); P = P[P.coadd == 1].sort_values('snr', ascending=False).drop_duplicates('GaiaDR3')
g = pd.concat([pd.read_csv(f'{W}/dl/lam_gaia2_{k}.csv') for k in range(3)]).drop_duplicates('source_id')
pool = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{W}/dl/ctrl_pool_[0-9].csv'))]); pool = pool[pool.parallax > 0]
pool['MG'] = pool.phot_g_mean_mag + 5 * np.log10(pool.parallax / 100); bins = np.arange(0.64, 1.0, 0.02)
med = pool.groupby(np.digitize(pool.bp_rp, bins)).MG.median()
g = g[g.parallax > 0]; g['MG'] = g.phot_g_mean_mag + 5 * np.log10(g.parallax / 100); g['dMG'] = g.MG - pd.Series(np.digitize(g.bp_rp, bins)).map(med).values
m = P.merge(g, left_on='GaiaDR3', right_on='source_id'); m = m[(m.parallax_over_error > 10) & m.bp_rp.between(0.70, 0.92) & (m.snr > 20)]
TG = {1247688175582546688: 'T', 817780125554614912: 'S1', 369906845803082880: 'S2'}
m['tgt'] = m.GaiaDR3.map(TG)
out = {}
for q in ['[C/Fe]', '[N/Fe]', '[Ca/Fe]', '[Mg/Fe]']:
    d = m[m[q].notna()].copy(); x = (d.Teffcnn - 5700) / 300
    X = np.vstack([np.ones(len(d)), x, x ** 2, d['[Fe/H]cnn'], np.log10(d.snr)]).T
    norm = (np.abs(d.dMG) < 0.5) & d.tgt.isna()
    b, *_ = np.linalg.lstsq(X[norm.values], d.loc[norm, q].values, rcond=None)
    d['res'] = d[q].values - X @ b
    s = 1.4826 * np.median(np.abs(d.loc[norm, 'res'] - d.loc[norm, 'res'].median()))
    grp = pd.cut(d.dMG, [-0.5, 0.5, 0.7, 0.9, 1.3, 3.0], labels=['normal (|dMG|<0.5)', '0.5-0.7 below', '0.7-0.9 below', '0.9-1.3 below', '>1.3 below'])
    rows = []
    for lab, dd in d[d.tgt.isna()].groupby(grp, observed=True):
        rows.append(dict(group=lab, n=len(dd), median_res=round(float(dd.res.median()), 3), frac_above_2sigma=round(float(np.mean(dd.res > 2 * s)), 3),
                         frac_below_2sigma=round(float(np.mean(dd.res < -2 * s)), 3)))
    tg = {r.tgt: dict(dMG=round(float(r.dMG), 2), res=round(float(r.res), 3), z=round(float(r.res / s), 1)) for _, r in d[d.tgt.notna()].iterrows()}
    out[q] = dict(sigma=round(float(s), 4), groups=rows, targets=tg)
    print(q, 'robust sigma of normal stars', round(s, 3)); print(pd.DataFrame(rows).to_string(index=False)); print('targets', tg)
# the most subluminous non-target stars: their C and N
d = m[m.tgt.isna() & (m.dMG > 0.9)][['GaiaDR3', 'dMG', 'bp_rp', 'ruwe', 'snr', 'Teffcnn', 'loggcnn', '[Fe/H]cnn', '[C/Fe]', '[N/Fe]']].sort_values('dMG', ascending=False)
print(d.head(15).round(3).to_string(index=False)); out['n_nontarget_dMG_gt_0.9'] = int(len(d))
json.dump(out, open(f'{W}/out/cn_sublum.json', 'w'), indent=1, default=str)
