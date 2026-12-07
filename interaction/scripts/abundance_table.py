# Merge Part C into abundance_table.csv: every value for the five stars, its control percentile, and a quality/interpretation note.
import json, sys
import numpy as np, pandas as pd
W = sys.argv[1]
a = pd.read_csv(f'{W}/out/partC_gaia.csv'); b = pd.read_csv(f'{W}/out/partC_lamost.csv'); c = pd.read_csv(f'{W}/out/partC_gaia_mgcheck.csv')
a['test_set'] = 'Gaia (matched ANN Teff/[M/H], G or RV S/N)'; b['test_set'] = 'LAMOST MRS (matched CNN Teff/[Fe/H], S/N)'
MGF = {'S1', 'S2'}
def note(r):
    q, s = r.quantity, r.star
    if s in MGF and ('gspspec' in q and q not in ('vbroad',)):
        return 'LOW QUALITY: MatisseGauguin atmospheric parameters failed (MG log g 2.69 / 1.49 for a dwarf; more extreme than all ~1,000 matched controls); not interpreted'
    if q == 'sfe_gspspec_calib' and s == 'T': return 'LOW QUALITY: single sulphur line; not interpreted alone'
    if q == 'vbroad_dr3' and s == 'T': return 'DR3 vbroad used a 5000 K template (prior work); DR4 6.4 km/s flagged invalid'
    if q == 'rv_chisq_pvalue' and s == 'S1': return 'RV MORE constant than 99.7% of controls (errors likely overestimated); not a companion signature'
    if q == 'activityindex': return 'DR4 Ca II triplet activity index; all five lie above the 84th percentile' + ('; DR3 index for S3 is at the 42nd percentile (inconsistent)' if s == 'S3' else '')
    if 'logg' in q: return ('expected: controls are normal-luminosity stars; the targets lie 1.5-1.6 mag below the pool median line, and ordinary stars show '
                            'log g rising with that offset (CNN slope 0.19 dex/mag); T, S1, S2 sit on that trend within 0.6-1.5 sigma (out/logg_trend.json)')
    if q.endswith('[C/Fe]') and s in ('S1', 'S2'): return 'GOOD S/N (107-187); S1 4 epochs agree (0.24-0.31); ordinary stars below the main sequence show LOWER CNN [C/Fe] (out/cn_sublum.json); +0.18 to +0.24 above control median, below the pre-set +0.3 CH threshold'
    if q.endswith('[N/Fe]') and s in ('S1', 'S2'): return 'N in MRS bands for a 5,700 K dwarf is weak/indirect (data-driven label); +0.37 to +0.45 above control median; C not depleted, so the pre-set CN-cycled pattern is NOT met'
    if q.endswith('[Ca/Fe]'): return 'ordinary stars below the main sequence also read low CNN [Ca/Fe] (median residual -0.07 for 0.9-1.3 mag below); probably a pipeline-luminosity trend'
    return ''
rows = pd.concat([a, b], ignore_index=True); rows['quality_note'] = rows.apply(note, axis=1); rows['counted_test'] = True
extra = [
    dict(star='S1', quantity='SDSS-V AstroNN [C/Fe]', source='SDSS-V/APOGEE DR19 AstroNN (earlier single retrieval)', value=0.24, counted_test=False,
         quality_note='[C/H] +0.165 minus [Fe/H] -0.075; independent instrument agrees with LAMOST CNN; NO same-catalogue control reachable (data.sdss.org blocked)'),
    dict(star='S1', quantity='SDSS-V AstroNN [N/Fe]', source='SDSS-V/APOGEE DR19 AstroNN (earlier single retrieval)', value=0.46, counted_test=False,
         quality_note='[N/H] +0.384 minus [Fe/H] -0.075; NO control reachable'),
    dict(star='S2', quantity='Gaia DR4 [Nd/Fe] (only s-process value for any of the five)', source='Gaia DR4', value=-0.228, n_ctrl=187, percentile=9.6, counted_test=False,
         quality_note='LOW QUALITY (MG failure for S2); counted in the Gaia set above as ndfe_gspspec_calib'),
]
for s, (lx, lim, cat) in {'T': ('<~3e29', '<~2e-4', '2RXS/1RXS (outside eRASS1-DE)'), 'S1': ('<~7e29', '<~3e-4', '2RXS/1RXS (l=177.4, just outside eRASS1-DE)'),
                          'S2': ('<~1.3e30', '<~9e-4', '2RXS/1RXS'), 'S3': ('<~2.5e29', '<~1.4e-4', 'eRASS1 Main + 2RXS'), 'S4': ('<~5e29', '<~3e-4', 'eRASS1 Main + 2RXS')}.items():
    extra.append(dict(star=s, quantity='X-ray L_X (erg/s), L_X/L_bol', source=cat, value=np.nan, counted_test=False,
                      quality_note=f'no source within 120 arcsec; approximate flux limits (eRASS1 ~5e-14, RASS ~2e-13 erg/s/cm2): L_X {lx}, L_X/L_bol {lim}; pre-set 1e-5 threshold NOT reachable; RS CVn / sub-subgiant levels (1e30-1e31) excluded except marginally for S2'))
for s, t in {'T': 'prior work (earlier_rounds/): no rotation period; injected 0.02% spots at 0.5-6 d recovered 100%', 'S1': 'not searched here', 'S2': 'not searched here',
             'S3': 'not searched here; Gaia DR3 phot_variable_flag = VARIABLE', 'S4': 'not searched here'}.items():
    extra.append(dict(star=s, quantity='TESS rotation', source='TESS', value=np.nan, counted_test=False, quality_note=t))
for s, (r, z) in {'T': (1.06, 0.5), 'S1': (0.92, -0.7), 'S3': (1.35, 2.5), 'S4': (1.11, 0.9)}.items():
    extra.append(dict(star=s, quantity='GALEX NUV observed/predicted flux', source='GUVcat AIS vs 685 LAMOST MRS dwarfs (prior work, recheck/external_catalogues.md A6)', value=r, robust_z=z,
                      percentile=float(100 * __import__('scipy.stats', fromlist=['norm']).norm.cdf(z)), counted_test=False,
                      quality_note='percentile from z with the 0.13 mag control scatter (Gaussian approx.); S3 extrapolated in [Fe/H]' + ('' if s != 'S3' else '; S3 excess better read as its RVS [M/H] being too high')))
extra.append(dict(star='S2', quantity='GALEX NUV', source='GUVcat AIS', value=np.nan, counted_test=False, quality_note='outside GALEX AIS coverage (nearest sources 15 arcmin, field edge)'))
mg = c.copy(); mg['test_set'] = 'Gaia DR4 MG-failure check (supplementary, not counted)'; mg['counted_test'] = False
mg['quality_note'] = mg.apply(lambda r: 'fraction of ANN-matched dwarf controls with an MG log g at least this far from 4.4' if r.quantity == 'MG_logg_failure' else 'control matched on the same (failed) MG parameters; n often < 30', axis=1)
allr = pd.concat([rows, pd.DataFrame(extra), mg], ignore_index=True)
cols = ['star', 'test_set', 'source', 'quantity', 'value', 'value_range_all_epochs', 'n_ctrl', 'match_step', 'ctrl_median', 'ctrl_p2_5', 'ctrl_p97_5', 'ctrl_iqr', 'percentile', 'robust_z', 'outlier', 'counted_test', 'quality_note', 'frac_as_extreme']
allr = allr[[c for c in cols if c in allr.columns]]
allr.to_csv(f'{W}/abundance_table.csv', index=False, float_format='%.5g')
ct = allr[allr.counted_test == True]
summ = dict(n_tests=int(len(ct)), n_outliers=int(ct.outlier.sum()), expected_chance=round(0.02 * len(ct), 2),
            outliers=ct[ct.outlier == True][['star', 'quantity', 'value', 'percentile']].to_dict('records'))
json.dump(summ, open(f'{W}/out/partC_summary.json', 'w'), indent=1, default=float)
print(summ['n_tests'], summ['n_outliers'], summ['expected_chance'])
