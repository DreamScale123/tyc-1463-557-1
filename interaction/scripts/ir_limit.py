# B5 infrared: G-Ks colour residual of each target against LAMOST MRS dwarf controls (normal luminosity, 2MASS AAA), fit
# G-Ks = poly2(BP-RP) + b*[Fe/H]; the brightest hidden main-sequence companion has Ks flux fraction f with 2.5log10(1+f) <=
# max(0.10 mag [pre-set], residual + 2 sigma). Companion G light ignored (conservative). Mass from Mann et al. 2019 (arXiv 1811.06938).
import sys, glob, json
import numpy as np, pandas as pd
sys.path.insert(0, sys.argv[1] + '/scripts'); from vzread import vzread
W = sys.argv[1]
tm = pd.concat([pd.read_csv(f) for f in glob.glob(f'{W}/dl/xm/tmass_*.csv')]).drop_duplicates('source_id')
P = pd.read_csv(f'{W}/dl/vz/lam_pool.csv', dtype={'GaiaDR3': 'Int64'}); P = P[P.coadd == 1].sort_values('snr', ascending=False).drop_duplicates('GaiaDR3')
g = pd.concat([pd.read_csv(f'{W}/dl/lam_gaia2_{k}.csv') for k in range(3)]).drop_duplicates('source_id')
pool = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{W}/dl/ctrl_pool_[0-9].csv'))])
pool['MG'] = pool.phot_g_mean_mag + 5 * np.log10(pool.parallax / 100); bins = np.arange(0.64, 1.0, 0.02)
med = pool.groupby(np.digitize(pool.bp_rp, bins)).MG.median()
g['MG'] = g.phot_g_mean_mag + 5 * np.log10(g.parallax / 100); g['dMG'] = g.MG - pd.Series(np.digitize(g.bp_rp, bins)).map(med).values
c = P.merge(g, left_on='GaiaDR3', right_on='source_id').merge(tm, on='source_id')
c = c[(np.abs(c.dMG) < 0.5) & (c.parallax_over_error > 10) & (c.ph_qual == 'AAA') & (c.ks_msigcom < 0.05) & c['[Fe/H]cnn'].notna() & c.bp_rp.between(0.72, 0.88)]
c['GK'] = c.phot_g_mean_mag - c.ks_m; x = c.bp_rp - 0.8; X = np.vstack([np.ones(len(c)), x, x**2, c['[Fe/H]cnn']]).T
for it in range(3):
    b, *_ = np.linalg.lstsq(X, c.GK.values, rcond=None); r = c.GK.values - X @ b; s = 1.4826 * np.median(np.abs(r - np.median(r)))
    keep = np.abs(r) < 4 * s; X, c, r = X[keep], c[keep], r[keep]
s = 1.4826 * np.median(np.abs(r - np.median(r)))
print('controls', len(c), 'coef', np.round(b, 4), 'robust sigma', round(s, 4))
# targets: G, BP-RP, Ks, d, [Fe/H]
five = pd.read_csv('five_stars.csv'); uv = pd.read_csv('census/candidates_uv_ir.csv', dtype={'source_id': str})
feh = {}
for st in ('T', 'S1', 'S2'):
    t = vzread(f'{W}/dl/vz/{st}_all.tsv'); t = t[t.coadd == 1].sort_values('snr', ascending=False); feh[st] = float(t.iloc[0]['[Fe/H]cnn'])
feh.update({'S3': 0.155, 'S4': -0.10})
names = ['T', 'S1', 'S2', 'S3', 'S4']
def mann(mk):  # Mann+2019 eq. 4, n=5, no [Fe/H] term; valid 4 < M_Ks < 11
    xx = mk - 7.5; a = [-0.642, -0.208, -8.43e-4, 7.87e-3, 1.42e-4, -2.13e-4]; return 10 ** sum(ai * xx**i for i, ai in enumerate(a))
out = {}
for nm, (_, row) in zip(names, five.iterrows()):
    u = uv[uv.source_id == str(row.gaia_dr3_source_id)].iloc[0]
    gk = u.G - u.Kmag; pred = b[0] + b[1] * (u.bp_rp - 0.8) + b[2] * (u.bp_rp - 0.8)**2 + b[3] * feh[nm]; res = gk - pred
    allow = max(0.10, res + 2 * s); f = 10 ** (0.4 * allow) - 1
    MKs = u.Kmag - 5 * np.log10(row.dist_pc / 10); MKc = MKs - 2.5 * np.log10(f)
    out[nm] = dict(G_minus_Ks=round(gk, 3), predicted=round(pred, 3), residual_mag=round(res, 3), ctrl_sigma=round(s, 3), n_ctrl=int(len(c)), feh_used=feh[nm],
                   allowed_Ks_excess_mag=round(allow, 3), max_Ks_flux_fraction=round(f, 3), M_Ks_star=round(MKs, 2), M_Ks_companion_min=round(MKc, 2),
                   max_hidden_MS_mass_Msun=round(mann(MKc), 3))
    print(nm, out[nm])
json.dump(out, open(f'{W}/out/ir_limit.json', 'w'), indent=1)
