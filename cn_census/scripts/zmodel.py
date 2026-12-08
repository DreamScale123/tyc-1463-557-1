"""Reference model for an index as a function of Teff, [Fe/H], S/N (frozen in CRITERIA.md before Stage 1 measurement).
index = poly(x=(Teff-5800)/300, m=[Fe/H], u=50/S/N_g): 1, x, x^2, x^3, m, m^2, x*m, u, u*x. Robust (5 passes, 4 sigma MAD clip).
Total sigma = sqrt(s0^2 + (k*err)^2); s0, k chosen so that the robust sd of z is 1 in each S/N quintile of the reference set."""
import numpy as np
def design(teff, feh, snr):
    x = (np.asarray(teff, float) - 5800) / 300.0; m = np.asarray(feh, float); u = 50.0 / np.clip(np.asarray(snr, float), 5, None)
    return np.c_[np.ones_like(x), x, x * x, x ** 3, m, m * m, x * m, u, u * x]
def rsd(a):
    a = np.asarray(a, float); a = a[np.isfinite(a)]
    return 1.4826 * np.median(np.abs(a - np.median(a))) if len(a) > 3 else np.nan
def fit(teff, feh, snr, y):
    X = design(teff, feh, snr); y = np.asarray(y, float); g = np.isfinite(y) & np.all(np.isfinite(X), 1); keep = g.copy()
    for _ in range(5):
        c, *_ = np.linalg.lstsq(X[keep], y[keep], rcond=None); r = y - X @ c
        s = rsd(r[keep]); keep = g & (np.abs(r - np.median(r[keep])) < 4 * s)
    return c
def predict(c, teff, feh, snr):
    return design(teff, feh, snr) @ c
def calib_scatter(res, err, snr, nb=5):
    res = np.asarray(res, float); err = np.asarray(err, float); snr = np.asarray(snr, float)
    g = np.isfinite(res) & np.isfinite(err); res, err, snr = res[g], err[g], snr[g]
    q = np.quantile(snr, np.linspace(0, 1, nb + 1)); bins = [(snr >= q[i]) & (snr <= q[i + 1]) for i in range(nb)]
    best = (np.inf, None, None)
    for s0 in np.arange(0.004, 0.12, 0.002):
        for k in np.arange(0.5, 3.01, 0.05):
            t = np.sqrt(s0 ** 2 + (k * err) ** 2); z = res / t
            L = sum((rsd(z[b]) - 1) ** 2 for b in bins)
            if L < best[0]: best = (L, s0, k)
    return best[1], best[2]
def cv_residuals(teff, feh, snr, y, nfold=5, seed=3):
    """out-of-fold residuals for the reference stars themselves"""
    n = len(y); rng = np.random.default_rng(seed); fold = rng.integers(0, nfold, n); res = np.full(n, np.nan)
    teff, feh, snr, y = map(lambda a: np.asarray(a, float), (teff, feh, snr, y))
    for k in range(nfold):
        tr = fold != k; c = fit(teff[tr], feh[tr], snr[tr], y[tr]); te = ~tr
        res[te] = y[te] - predict(c, teff[te], feh[te], snr[te])
    return res
