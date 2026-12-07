# Part C (LAMOST DR11 MRS, V/162/dr11sm): percentiles of T, S1, S2 among matched controls; and the LAMOST-minus-Gaia RV offset
# for the second-epoch RV test (Part B3).
import sys, glob, json
import numpy as np, pandas as pd
sys.path.insert(0, sys.argv[1] + '/scripts'); from vzread import vzread
W = sys.argv[1]
g = pd.concat([pd.read_csv(f'{W}/dl/lam_gaia2_{k}.csv') for k in range(3)]).drop_duplicates('source_id'); g['MG'] = g.phot_g_mean_mag + 5 * np.log10(g.parallax / 100)
pool = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{W}/dl/ctrl_pool_[0-9].csv'))])
pool['MG'] = pool.phot_g_mean_mag + 5 * np.log10(pool.parallax / 100); bins = np.arange(0.64, 1.0, 0.02)
med = pool.groupby(np.digitize(pool.bp_rp, bins)).MG.median()
g['dMG'] = g.MG - pd.Series(np.digitize(g.bp_rp, bins)).map(med).values
good = g[(np.abs(g.dMG) < 0.5) & (g.parallax_over_error > 10)]
Q = ['loggcnn', 'logglasp', '[C/Fe]', '[N/Fe]', '[O/Fe]', '[Mg/Fe]', '[Al/Fe]', '[Si/Fe]', '[S/Fe]', '[Ca/Fe]', '[Ti/Fe]', '[Cr/Fe]', '[Ni/Fe]', '[Cu/Fe]', 'alphacnn', 'alphalasp', 'vsinilasp']
rows = []; rvoff = {}
for s in ['T', 'S1', 'S2']:
    t = vzread(f'{W}/dl/vz/{s}_all.tsv'); t = t[t.coadd == 1].sort_values('snr', ascending=False)
    t0 = t.iloc[0]
    P = pd.read_csv(f'{W}/dl/vz/lam_pool.csv'); P = P[P.GaiaDR3.isin(good.source_id)]
    tt, ff, sn = float(t0.Teffcnn), float(t0['[Fe/H]cnn']), float(t0.snr)
    for step, (dT, dF, fs) in enumerate([(150, 0.15, 1.5), (200, 0.2, 1.5), (200, 0.2, 2.0), (300, 0.3, 2.5)]):
        c = P[(abs(P.Teffcnn - tt) <= dT) & (abs(P['[Fe/H]cnn'] - ff) <= dF) & (P.snr >= sn / fs) & (P.snr <= sn * fs)]
        c = c.sort_values('snr', ascending=False).drop_duplicates('GaiaDR3')
        if len(c) >= 200: break
    print(s, 'control step', step, 'n', len(c), 'target Teff/FeH/snr', tt, ff, sn)
    for q in Q:
        v = t0[q]
        if not np.isfinite(v): continue
        cc = c[q].dropna().values
        if len(cc) < 30: rows.append(dict(star=s, quantity='LAMOST MRS ' + q, value=v, n_ctrl=len(cc), note='< 30 controls')); continue
        pct = 100 * np.mean(cc <= v); m = np.median(cc); mad = 1.4826 * np.median(np.abs(cc - m))
        allv = t[q].dropna().values
        rows.append(dict(star=s, match_step=step, quantity='LAMOST MRS ' + q, source='LAMOST DR11 MRS (V/162/dr11sm), highest-S/N coadd', value=float(v),
                         value_range_all_epochs=f'{allv.min():.3f}..{allv.max():.3f} (n={len(allv)})', n_ctrl=int(len(cc)), ctrl_median=float(m),
                         ctrl_p2_5=float(np.percentile(cc, 2.5)), ctrl_p97_5=float(np.percentile(cc, 97.5)), ctrl_iqr=float(np.subtract(*np.percentile(cc, [75, 25]))),
                         percentile=float(pct), robust_z=float((v - m) / mad) if mad > 0 else np.nan, outlier=bool(pct < 1 or pct > 99)))
    # RV offset LAMOST (RVbr0, combined arms) minus Gaia DR4 for the controls of this target
    cg = c.merge(g[['source_id', 'radial_velocity', 'radial_velocity_error', 'rv_nb_transits']], left_on='GaiaDR3', right_on='source_id')
    cg = cg[(cg.rv_nb_transits >= 10) & cg.RVbr0.notna() & cg.radial_velocity.notna()]
    d = (cg.RVbr0 - cg.radial_velocity).values; m = np.median(d); rs = 1.4826 * np.median(np.abs(d - m))
    rvoff[s] = dict(n=int(len(d)), median_offset=float(m), robust_sigma=float(rs), p2_5=float(np.percentile(d, 2.5)), p97_5=float(np.percentile(d, 97.5)),
                    frac_beyond_2p24sigma=float(np.mean(np.abs(d - m) > 2.24 * rs)),
                    target_epochs=[dict(date=str(r['Obs.Date']), mjd=float(r.MJD), rv=float(r.RVbr0), err=float(r.e_RVbr0)) for _, r in t.iterrows() if np.isfinite(r.RVbr0)])
df = pd.DataFrame(rows); df.to_csv(f'{W}/out/partC_lamost.csv', index=False)
pd.set_option('display.width', 220)
print(df[['star', 'quantity', 'value', 'value_range_all_epochs', 'n_ctrl', 'ctrl_median', 'ctrl_p2_5', 'ctrl_p97_5', 'percentile', 'robust_z', 'outlier']].to_string(index=False, float_format=lambda x: f'{x:.3g}'))
print(json.dumps(rvoff, indent=1)); json.dump(rvoff, open(f'{W}/out/lamost_rv_offset.json', 'w'), indent=1)
print('controls with Gaia & normal M_G:', len(good), 'of', len(g))
