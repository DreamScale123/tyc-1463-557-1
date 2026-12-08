import sys, json, numpy as np, pandas as pd
sys.path.insert(0, "recheck/companions/scripts")
from astro import *
from scipy import stats
NM = {1247688175582546688:'T',817780125554614912:'S1',369906845803082880:'S2',4991372058087030144:'S3',5040370900425205760:'S4'}
cat = pd.read_csv("dl/gaia/dr4_gaia_source.csv").set_index("source_id")
res = {}
for sid, nm in NM.items():
    c, meta = load(sid)
    A = design(c.tau.values, c.theta.values, c.fw.values)
    wt = 1 / c.err.values**2
    x, C, r, chi2 = wls(A, c.w.values, wt)
    N = len(c); uwe = np.sqrt(chi2 / (N - 5))
    # with source excess noise added (AGIS-like weights)
    wt2 = 1/(c.err.values**2 + meta['exn']**2)
    x2, C2, r2, chi2b = wls(A, c.w.values, wt2)
    k = cat.loc[sid]
    e = np.sqrt(np.diag(C))
    d = dict(name=nm, N_ccd=N, N_transits=int(c.tid.nunique()), rows_in_file=meta['n_rows'],
             n_good_obs_cat=int(k.astrometric_n_good_obs_al), matched_transits_cat=int(k.astrometric_matched_transits),
             plx=x[2], plx_err=e[2], plx_cat=k.parallax, plx_err_cat=k.parallax_error,
             pmra=x[3], pmra_cat=k.pmra, pmdec=x[4], pmdec_cat=k.pmdec, pmra_err=e[3], pmdec_err=e[4],
             plx_exn=x2[2], pmra_exn=x2[3], pmdec_exn=x2[4],
             dra=x[0], ddec=x[1], chi2=chi2, chi2_cat=k.astrometric_chi2_al, uwe=uwe, ruwe_cat=k.ruwe,
             u0=uwe / k.ruwe, exn_unscaled=meta['exn'], exn_cat=k.astrometric_excess_noise,
             n_multipeak_rows=meta['n_multipeak'], n_blended_rows=meta['n_blended'])
    # transit level
    tl = transit_level(c)
    res5 = {}
    for npar in (5, 7, 9):
        At = design_t(tl, npar)
        xt, Ct, rt, ch = wls(At, tl.w.values, tl.wt.values)
        res5[npar] = (xt, Ct, rt, ch)
    nt = len(tl)
    # extra transit-level noise making reduced chi2 = 1 for 5-par
    rt5 = res5[5][2]
    def redchi(s):
        w = 1/(tl.err.values**2 + s**2)
        return np.sum(w*rt5**2)/(nt-5)
    s = 0.0
    if redchi(0) > 1:
        lo, hi = 0, 5.0
        for _ in range(60):
            mid = (lo+hi)/2
            if redchi(mid) > 1: lo = mid
            else: hi = mid
        s = hi
    w = 1/(tl.err.values**2 + s**2)
    rss = {}
    for npar in (5, 7, 9):
        At = design_t(tl, npar)
        xt, Ct, rt, ch = wls(At, tl.w.values, w)
        rss[npar] = ch
        if npar == 7:
            g = xt[5:7]; ge = np.sqrt(np.diag(Ct)[5:7])
            d['accel_mas_yr2'] = list(map(float, g)); d['accel_err'] = list(map(float, ge))
        if npar == 9:
            d['jerk_mas_yr3'] = list(map(float, xt[7:9])); d['jerk_err'] = list(map(float, np.sqrt(np.diag(Ct)[7:9])))
    F7 = ((rss[5]-rss[7])/2)/(rss[7]/(nt-7)); p7 = stats.f.sf(F7, 2, nt-7)
    F9 = ((rss[5]-rss[9])/4)/(rss[9]/(nt-9)); p9 = stats.f.sf(F9, 4, nt-9)
    d.update(N_transit_used=nt, transit_redchi2_formal=float(np.sum(tl.wt*rt5**2)/(nt-5)), s_extra_mas=s,
             F7=F7, p7=p7, F9=F9, p9=p9,
             transit_rms_resid_mas=float(np.sqrt(np.mean(rt5**2))), median_transit_err_formal=float(np.median(tl.err)),
             tau_span_yr=float(tl.tau.max()-tl.tau.min()))
    res[nm] = {kk: (float(v) if isinstance(v, (np.floating, float, np.integer)) and not isinstance(v, bool) else v) for kk, v in d.items()}
    print(nm, json.dumps(res[nm], default=float))
json.dump(res, open("out/real_fit.json", "w"), indent=1, default=float)
