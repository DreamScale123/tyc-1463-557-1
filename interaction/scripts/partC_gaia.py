# Part C (Gaia): place each of the five stars in the distribution of >= 200 matched ordinary stars from the same catalogue.
# Matching (CRITERIA.md): DR4 GSP-Spec ANN Teff +-150 K, ANN [M/H] +-0.15, G +-0.5 mag, normal luminosity (M_G within 0.5 mag of
# the pool median at that BP-RP), parallax_over_error > 10; widened in steps if < 200 (reported).
# For RV-variability quantities the match uses rv_expected_sig_to_noise (x/1.5..x*1.5) and the same rv_single_method_used instead of G.
import sys, glob, json
import numpy as np, pandas as pd
D = sys.argv[1]; OUT = sys.argv[2]
NM = {1247688175582546688: 'T', 817780125554614912: 'S1', 369906845803082880: 'S2', 4991372058087030144: 'S3', 5040370900425205760: 'S4'}
pool = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/ctrl_pool_[0-9].csv'))]).drop_duplicates('source_id')
p3 = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{D}/dr3_pool_[0-9].csv'))]).drop_duplicates('source_id')
pool = pool[~pool.source_id.isin(NM)]
pool['MG'] = pool.phot_g_mean_mag + 5 * np.log10(pool.parallax / 100)
bins = np.arange(0.64, 1.0, 0.02); pool['cb'] = np.digitize(pool.bp_rp, bins)
med = pool.groupby('cb').MG.median(); pool['dMG'] = pool.MG - pool.cb.map(med)
pool = pool[np.abs(pool.dMG) < 0.5]
pool = pool.merge(p3.drop(columns=['phot_g_mean_mag']).add_suffix('_dr3').rename(columns={'source_id_dr3': 'source_id'}), on='source_id', how='left')
pool['rv_ratio'] = pool.rv_std_dev / pool.rv_mean_of_errors
# targets
RD = lambda f: (lambda x: x.assign(source_id=x.source_id.astype(str).str.replace('.0','',regex=False).astype('int64')))(pd.read_csv(f, dtype={'source_id': str}))
t4 = RD(f'{D}/t_chem.csv'); tr = RD(f'{D}/t_rvs.csv'); te = RD(f'{D}/t_emis.csv'); t3 = RD(f'{D}/t_dr3ap.csv')
ann = {'T': (5583, -0.277, 10.597), 'S1': (5694, -0.177, 11.225), 'S2': (5485, -0.191, 12.276), 'S3': (5626, 0.155, 12.058), 'S4': (5548, -0.100, 12.869)}
tgt = {}
for sid, (_, r) in zip(t4.source_id.values, t4.iterrows()): tgt.setdefault(NM[int(sid)], {}).update({k: r[k] for k in t4.columns if k.endswith('_calib') and not k.endswith(('lower_calib', 'upper_calib'))})
for sid, (_, r) in zip(tr.source_id.values, tr.iterrows()):
    tgt.setdefault(NM[int(sid)], {}).update(dict(rv_ratio=r.rv_std_dev / r.rv_mean_of_errors, rv_chisq_pvalue=r.rv_chisq_pvalue, vbroad=r.vbroad if r.vbroad_is_valid else np.nan,
        vbroad_any=r.vbroad, rv_esn=r.rv_expected_sig_to_noise, rv_method=r.rv_single_method_used, rv_amplitude_robust=r.rv_amplitude_robust))
for sid, (_, r) in zip(te.source_id.values, te.iterrows()): tgt[NM[int(sid)]]['activityindex'] = r.activityindex
for sid, (_, r) in zip(t3.source_id.values, t3.iterrows()):
    tgt[NM[int(sid)]].update(dict(activityindex_espcs_dr3=r.activityindex_espcs, vbroad_dr3=r.vbroad, cafe_gspspec_dr3=r.cafe_gspspec, alphafe_gspspec_dr3=r.alphafe_gspspec,
                                     rv_amplitude_robust_dr3=r.rv_amplitude_robust, rv_chisq_pvalue_dr3=r.rv_chisq_pvalue, fem_gspspec_dr3=r.fem_gspspec))
QUAL = {  # quality notes for target values (catalogue flags)
    'vbroad_any': 'DR4 vbroad flagged invalid (vbroad_is_valid = False) for all but S1',
}
qty = ['activityindex', 'vbroad', 'rv_ratio', 'rv_chisq_pvalue', 'rv_amplitude_robust', 'cafe_gspspec_calib', 'sife_gspspec_calib', 'nafe_gspspec_calib', 'tife_gspspec_calib',
       'crfe_gspspec_calib', 'ndfe_gspspec_calib', 'nife_gspspec_calib', 'sfe_gspspec_calib', 'fem_gspspec_calib', 'feiim_gspspec_calib',
       'activityindex_espcs_dr3', 'vbroad_dr3', 'cafe_gspspec_dr3', 'alphafe_gspspec_dr3', 'rv_amplitude_robust_dr3', 'rv_chisq_pvalue_dr3', 'fem_gspspec_dr3']
SRC = {q: ('Gaia DR3' if q.endswith('_dr3') else 'Gaia DR4') for q in qty}
rows = []
for s, (teff, mh, G) in ann.items():
    for q in qty:
        v = tgt.get(s, {}).get(q, np.nan)
        if v is None or not np.isfinite(v): continue
        col = q
        rvq = q.startswith('rv_')
        for step, (dT, dM, dG) in enumerate([(150, 0.15, 0.5), (200, 0.2, 1.0), (300, 0.3, 1.5)]):
            m = (np.abs(pool.teff_gspspec_ann - teff) <= dT) & (np.abs(pool.mh_gspspec_ann - mh) <= dM) & pool[col].notna()
            if rvq and not q.endswith('_dr3'):
                esn = tgt[s]['rv_esn']; m &= (pool.rv_expected_sig_to_noise >= esn / 1.5) & (pool.rv_expected_sig_to_noise <= esn * 1.5) & (pool.rv_single_method_used == tgt[s]['rv_method'])
            else:
                m &= np.abs(pool.phot_g_mean_mag - G) <= dG
            if q == 'vbroad': m &= pool.vbroad_is_valid.astype(str).str.lower().eq('true')
            c = pool.loc[m, col].values
            if len(c) >= 200: break
        if len(c) < 30: rows.append(dict(star=s, quantity=q, source=SRC[q], value=v, n_ctrl=len(c), note='fewer than 30 controls')); continue
        pct = 100 * np.mean(c <= v); med_c = np.median(c); iqr = np.subtract(*np.percentile(c, [75, 25]))
        z = (v - med_c) / (1.4826 * np.median(np.abs(c - med_c))) if np.median(np.abs(c - med_c)) > 0 else np.nan
        rows.append(dict(star=s, quantity=q, source=SRC[q], value=float(v), n_ctrl=int(len(c)), match_step=step, ctrl_median=float(med_c), ctrl_p2_5=float(np.percentile(c, 2.5)),
                         ctrl_p97_5=float(np.percentile(c, 97.5)), ctrl_iqr=float(iqr), percentile=float(pct), robust_z=float(z), outlier=bool(pct < 1 or pct > 99)))
df = pd.DataFrame(rows); df.to_csv(OUT, index=False)
pd.set_option('display.width', 220); print(df[['star', 'quantity', 'value', 'n_ctrl', 'match_step', 'ctrl_median', 'ctrl_p2_5', 'ctrl_p97_5', 'percentile', 'robust_z', 'outlier']].to_string(index=False, float_format=lambda x: f'{x:.4g}'))
print('tests:', len(df), 'outliers:', int(df.outlier.sum()), 'expected by chance (2%):', round(0.02 * len(df), 2))

# --- Second control for MatisseGauguin (MG)-derived quantities: is the outlier explained by the failed MG atmospheric parameters?
# (a) MG-failure rate: fraction of ANN-matched dwarf controls whose DR4 MG log g is as far from 4.4 as the target's.
# (b) MG-matched control: dwarfs (normal M_G) with DR4 MG Teff +-200, MG log g +-0.4, MG [M/H] +-0.2 of the target (same failed state).
mg = {'T': (5565.5, 3.895, -0.001), 'S1': (5234.0, 2.688, 0.098), 'S2': (4923.0, 1.490, -0.121), 'S3': (6047.6, 5.134, 0.550), 'S4': (6362.8, 5.023, 0.179)}
rows2 = []
for s, (teff, mh, G) in ann.items():
    mT, mL, mM = mg[s]
    m = (np.abs(pool.teff_gspspec_ann - teff) <= 150) & (np.abs(pool.mh_gspspec_ann - mh) <= 0.15) & (np.abs(pool.phot_g_mean_mag - G) <= 0.5) & pool.logg_gspspec.notna()
    dev = np.abs(pool.loc[m, 'logg_gspspec'] - 4.4); frac = float(np.mean(dev >= abs(mL - 4.4)))
    rows2.append(dict(star=s, quantity='MG_logg_failure', source='Gaia DR4', value=mL, n_ctrl=int(m.sum()), ctrl_median=float(pool.loc[m, 'logg_gspspec'].median()),
                      percentile=float(100 * np.mean(pool.loc[m, 'logg_gspspec'] <= mL)), frac_as_extreme=frac))
    for q in ['cafe_gspspec_calib', 'sife_gspspec_calib', 'tife_gspspec_calib', 'crfe_gspspec_calib', 'ndfe_gspspec_calib', 'nife_gspspec_calib', 'sfe_gspspec_calib', 'fem_gspspec_calib', 'feiim_gspspec_calib', 'nafe_gspspec_calib']:
        v = tgt.get(s, {}).get(q, np.nan)
        if not np.isfinite(v): continue
        mm = (np.abs(pool.teff_gspspec - mT) <= 200) & (np.abs(pool.logg_gspspec - mL) <= 0.4) & (np.abs(pool.mh_gspspec - mM) <= 0.2) & pool[q].notna()
        c = pool.loc[mm, q].values
        rows2.append(dict(star=s, quantity=q + '|MGmatched', source='Gaia DR4', value=float(v), n_ctrl=int(len(c)), ctrl_median=float(np.median(c)) if len(c) else np.nan,
                          percentile=float(100 * np.mean(c <= v)) if len(c) >= 10 else np.nan, outlier=bool(len(c) >= 30 and (np.mean(c <= v) < 0.01 or np.mean(c <= v) > 0.99))))
d2 = pd.DataFrame(rows2); d2.to_csv(OUT.replace('.csv', '_mgcheck.csv'), index=False)
print(d2.to_string(index=False, float_format=lambda x: f'{x:.4g}'))
