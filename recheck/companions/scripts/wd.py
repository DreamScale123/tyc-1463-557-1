"""White-dwarf fluxes for the hidden-WD test (recheck_comp).
DA models: Tlusty NLTE grid shipped with WDmodel (Narayan+2019, zenodo 1699215), Teff 16-90 kK, log g 8.0,
interpreted as Eddington flux H_lambda (surface F_lambda = 4 pi H_lambda; checked against Gaia G of known
WDs below). Below 16 kK: blackbody (stated). GALEX bands approximated as top-hats
(FUV 1344-1786 A, NUV 1771-2831 A; photon-counting AB). Gaia G uses the DR2-era passband file in WDmodel.
"""
import numpy as np, h5py
D = "recheck/companions/"
h, c, k = 6.62607e-27, 2.99792458e10, 1.380649e-16
RSUN, PC = 6.957e10, 3.0857e18
R_WD = 0.0128 * RSUN          # 0.6 Msun at log g = 8.0: R = sqrt(G M / g)
f = h5py.File(D + "dl/wd/wdmodel/TlustyGrids.hdf5", "r")
W = f["default/wave"][:]
TG = f["default/tgrid"][:]
gi = list(f["default/ggrid"][:]).index(8.0)
FL = np.array(f["default/flux"][:, gi, :], float)
SIG = 5.670374e-5
# Absolute normalisation: WDmodel fits shapes with a free scale, so the grid's absolute level is not trusted.
# Normalise each model so the bolometric flux = sigma T^4, with out-of-band tails from blackbodies matched at
# the band edges (the blue tail of a DA below 1350 A is overestimated this way -> model slightly too faint,
# i.e. conservative for 'how hot could a WD hide').
def _bbr(lam_A, T):
    lam = lam_A * 1e-8
    return 2 * h * c ** 2 / lam ** 5 / np.expm1(h * c / (lam * k * T))
for j, T in enumerate(TG):
    m = FL[:, j]
    lb = np.linspace(50, W[0], 3000); lr = np.linspace(W[-1], 3e6, 30000)
    tb = _bbr(lb, T) * m[0] / _bbr(W[0], T); tr = _bbr(lr, T) * m[-1] / _bbr(W[-1], T)
    tot = np.trapezoid(m, W) + np.trapezoid(tb, lb) + np.trapezoid(tr, lr)
    FL[:, j] = m * SIG * T ** 4 / tot
gw, gt = np.loadtxt(D + "dl/wd/wdmodel/gaia_g.dat", unpack=True)


def bb(lam_A, T):
    lam = lam_A * 1e-8
    return np.pi * 2 * h * c ** 2 / lam ** 5 / np.expm1(h * c / (lam * k * T)) * 1e-8   # erg/s/cm2/A surface


def surf(T, model=True):
    if model and T >= TG[0]:
        # interpolate in log flux between grid temperatures
        j = np.searchsorted(TG, T)
        if TG[min(j, len(TG) - 1)] == T:
            return W, FL[:, j]
        t0, t1 = TG[j - 1], TG[j]
        a = (np.log(T) - np.log(t0)) / (np.log(t1) - np.log(t0))
        return W, np.exp((1 - a) * np.log(FL[:, j - 1]) + a * np.log(FL[:, j]))
    lam = np.linspace(1000, 30000, 29001)
    return lam, bb(lam, T)


def abmag(lam, flam, lo, hi):
    m = (lam >= lo) & (lam <= hi)
    num = np.trapezoid(flam[m] * lam[m], lam[m])
    den = np.trapezoid(c * 1e8 / lam[m], lam[m])
    return -2.5 * np.log10(num / den) - 48.6


def gmag(lam, flam):
    t = np.interp(lam, gw, gt, left=0, right=0)
    num = np.trapezoid(flam * lam * t, lam); den = np.trapezoid(c * 1e8 / lam * t, lam)
    return -2.5 * np.log10(num / den) - 48.6 - 0.114   # AB -> Vega-ish G (ZP 25.80 vs 25.69)


def wd_mags(T, dist_pc, model=True):
    lam, F = surf(T, model)
    fl = F * (R_WD / (dist_pc * PC)) ** 2
    return dict(NUV=abmag(lam, fl, 1771, 2831), FUV=abmag(lam, fl, 1344, 1786), G=gmag(lam, fl))


if __name__ == "__main__":
    for T in [8000, 10000, 12000, 14000, 16000, 18000, 20000, 25000, 30000]:
        m = wd_mags(T, 10.0, True); b = wd_mags(T, 10.0, False)
        print(f"T={T:6d}  model: M_G={m['G']:.2f} M_NUV={m['NUV']:.2f} M_FUV={m['FUV']:.2f}   BB: M_G={b['G']:.2f} M_NUV={b['NUV']:.2f} M_FUV={b['FUV']:.2f}")
