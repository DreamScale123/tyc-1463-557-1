"""Physics helpers: BCs, mass relation, luminosity-based gravity. Coefficients from out/calib.json (GALAH DR4 fits; see calib.py)."""
import json, numpy as np
W = "gravity_census"
try:
    C = json.load(open(f"{W}/out/calib.json"))
except Exception:
    C = None
def _x(T): return (np.asarray(T, float) - 5772) / 1000
def bc_ks(T, feh, logg=4.4):
    x = _x(T); f = np.asarray(feh, float); g = np.asarray(logg, float) - 4.4 + 0 * x
    X = np.vstack([np.ones_like(x), x, x**2, x**3, x**4, f, f*x, f**2, g, g*x]).T
    return X @ np.array(C["bc_ks"])
def bc_g(T):
    """Andrae+2018 BC_G polynomial (4000-8000 K and 3300-4000 K branches)."""
    T = np.asarray(T, float); x = T - 5772
    hi = 6.000e-02 + 6.731e-05*x - 6.647e-08*x**2 + 2.859e-11*x**3 - 7.197e-15*x**4
    lo = 1.749 + 1.977e-03*x + 3.737e-07*x**2 - 8.966e-11*x**3 - 4.183e-14*x**4
    return np.where(T >= 4000, hi, lo)
def logL_ridge(T, feh):
    x = _x(T); f = np.asarray(feh, float)
    return np.vstack([np.ones_like(x), x, x**2, x**3, f, f**2, f*x]).T @ np.array(C["ridge"])
def logm(T, feh, logL):
    x = _x(T); f = np.clip(np.asarray(feh, float), -1.5, 0.6)
    l = np.maximum(np.asarray(logL, float), logL_ridge(T, f))
    X = np.vstack([np.ones_like(x), x, x**2, x**3, f, f**2, f*x, l, l**2, l*x, l*f, l**3]).T
    return X @ np.array(C["logm"])
def logg_from_L(T, feh, logL):
    T = np.asarray(T, float)
    return 4.438 + logm(T, feh, logL) + 4 * np.log10(T / 5772) - logL
def logL_ks(ks, plx, T, feh, logg=4.4):
    Mbol = np.asarray(ks, float) + 5 * np.log10(np.asarray(plx, float) / 100) + bc_ks(T, feh, logg)
    return -0.4 * (Mbol - 4.74)
def logL_g(G, plx, T):
    Mbol = np.asarray(G, float) + 5 * np.log10(np.asarray(plx, float) / 100) + bc_g(T)
    return -0.4 * (Mbol - 4.74)
def loggL_ks(ks, plx, T, feh):
    """two-pass: BC_Ks needs logg; first pass at 4.4."""
    l1 = logL_ks(ks, plx, T, feh, 4.4); g1 = logg_from_L(T, feh, l1)
    l2 = logL_ks(ks, plx, T, feh, g1); return logg_from_L(T, feh, l2)
def loggL_g(G, plx, T, feh):
    return logg_from_L(T, feh, logL_g(G, plx, T))
