"""L and R for the five stars: own SED integration + published BC_G cross-check, own colour-Teff relation.
Approximations (stated in RESULTS): zero extinction with an uncertainty term; generic parallax zero point
-0.025 +- 0.015 mas; Vega zero points (Gaia DR3 from SVO filter service values, 2MASS Cohen+2003, WISE
Jarrett+2011) with 2% systematic; blackbody tails at the adopted Teff blueward of BP and redward of W3."""
import sys, json
sys.path.insert(0, "recheck/abundances/code")
import numpy as np, pandas as pd
from ctl import absmag, ridge_fit2, add_dmg

B = "recheck/abundances"
rng = np.random.default_rng(42)
h, c, k, sig = 6.62607015e-34, 2.99792458e8, 1.380649e-23, 5.670374419e-8
Lsun, Rsun, pc = 3.828e26, 6.957e8, 3.0856775814913673e16

# ---- own colour-Teff relation from APOGEE DR19 ASPCAP normal-luminosity dwarfs
a = pd.read_csv(f"{B}/q/ctl_aspcap_pool.csv", skiprows=1).replace(-9999, np.nan).drop_duplicates("gaia_dr3_source_id")
a["MG"] = absmag(a.g_mag, a.plx); a["BPRP"] = a.bp_mag - a.rp_mag
a = a.dropna(subset=["MG", "BPRP", "fe_h", "teff"])
coef = ridge_fit2(a.BPRP.values, a.fe_h.values, a.MG.values)
a = add_dmg(a, coef, fcol="fe_h")
n = a[(np.abs(a.dMG) < 0.3) & (a.plx > 3.3)]  # d < 300 pc to limit reddening
X = np.column_stack([np.ones(len(n)), n.BPRP, n.BPRP ** 2, n.fe_h, n.fe_h * n.BPRP])
ct, *_ = np.linalg.lstsq(X, n.teff.values, rcond=None)
resid = n.teff.values - X @ ct
ct_sig = 1.4826 * np.median(np.abs(resid - np.median(resid)))
print("colour-Teff fit (Teff = c0 + c1 C + c2 C^2 + c3 F + c4 F C):", ct, "robust sigma", ct_sig, "N", len(n))

# ---- stars
gaia = pd.read_csv(f"{B}/q/gaia_dr3src.csv")
phot = json.load(open(f"{B}/q/phot.json"))
IDS = {"T": 1247688175582546688, "S1": 817780125554614912, "S2": 369906845803082880,
       "S3": 4991372058087030144, "S4": 5040370900425205760}
FEH = {"T": -0.27, "S1": -0.18, "S2": -0.26, "S3": 0.0, "S4": 0.0}   # survey [Fe/H]; S3,S4 poorly known (+-0.2)
FEH_E = {"T": 0.05, "S1": 0.05, "S2": 0.05, "S3": 0.2, "S4": 0.2}
TSPEC = {"T": [5761, 5640, 5688], "S1": [5756, 5874, 5790, 5800], "S2": [5672, 5652], "S3": [5848, 5626], "S4": [5548]}
EBV_E = {"T": 0.01, "S1": 0.01, "S2": 0.03, "S3": 0.01, "S4": 0.01}
# Vega zero points: lambda_eff [um], F_lambda0 [W m^-2 um^-1]
ZP = {"BP": (0.5035, 4.08e-8), "G": (0.5822, 2.50e-8), "RP": (0.7619, 1.27e-8),
      "J": (1.235, 3.129e-9), "H": (1.662, 1.133e-9), "K": (2.159, 4.283e-10)}
WISE = {"W1": (3.3526, 309.540), "W2": (4.6028, 171.787), "W3": (11.5608, 31.674)}


def planck_lam(lam_um, T):
    lam = lam_um * 1e-6
    return 2 * h * c ** 2 / lam ** 5 / (np.exp(h * c / (lam * k * T)) - 1)  # W m^-3 sr^-1


def fbol_sed(mags, T):
    """mags: dict band->mag. Trapezoid in F_lambda over BP..W3, Planck tails scaled at BP and W3."""
    lam, fl = [], []
    for b in ["BP", "RP", "J", "H", "K"]:   # G omitted (broad, overlaps BP/RP)
        l0, f0 = ZP[b]; lam.append(l0); fl.append(f0 * 10 ** (-0.4 * mags[b]))
    for b in ["W1", "W2", "W3"]:
        l0, fnu0 = WISE[b]
        fnu = fnu0 * 1e-26 * 10 ** (-0.4 * mags[b])
        lam.append(l0); fl.append(fnu * c / (l0 * 1e-6) ** 2 * 1e-6)  # W m^-2 um^-1
    lam = np.array(lam); fl = np.array(fl)
    o = np.argsort(lam); lam, fl = lam[o], fl[o]
    mid = np.trapezoid(fl, lam)
    # blue tail 0.1..BP, scaled to BP point; red tail W3..1000 um scaled to W3
    lb = np.linspace(0.1, lam[0], 400); sb = fl[0] / planck_lam(lam[0], T)
    blue = np.trapezoid(planck_lam(lb, T) * sb, lb)
    lr = np.geomspace(lam[-1], 1000, 400); sr = fl[-1] / planck_lam(lam[-1], T)
    red = np.trapezoid(planck_lam(lr, T) * sr, lr)
    return mid + blue + red, blue / (mid + blue + red)


def bc_andrae(T):
    a = [6.000e-02, 6.731e-05, -6.647e-08, 2.859e-11, -7.197e-15]
    d = T - 5772.0
    return sum(a[i] * d ** i for i in range(5))


res = {}
for s, sid in IDS.items():
    g = gaia[gaia.source_id == sid].iloc[0]
    p2 = phot[s]["II/246/out"]; pw = phot[s]["II/328/allwise"]
    base = {"BP": g.phot_bp_mean_mag, "G": g.phot_g_mean_mag, "RP": g.phot_rp_mean_mag,
            "J": float(p2["Jmag"]), "H": float(p2["Hmag"]), "K": float(p2["Kmag"]),
            "W1": float(pw["W1mag"]), "W2": float(pw["W2mag"]), "W3": float(pw["W3mag"])}
    errs = {"BP": 0.01, "G": 0.005, "RP": 0.01, "J": float(p2["e_Jmag"]), "H": float(p2["e_Hmag"]), "K": float(p2["e_Kmag"]),
            "W1": float(pw["e_W1mag"]), "W2": float(pw["e_W2mag"]), "W3": float(pw["e_W3mag"] or 0.3)}
    # extinction coefficients A_X/E(B-V) (approx., stated): BP 3.37, G 2.74, RP 1.95, J .72, H .46, K .31, W1 .18, W2 .16, W3 .1
    AC = {"BP": 3.37, "G": 2.74, "RP": 1.95, "J": 0.72, "H": 0.46, "K": 0.31, "W1": 0.18, "W2": 0.16, "W3": 0.1}
    N = 4000
    plx = g.parallax + 0.025 + rng.normal(0, np.hypot(g.parallax_error, 0.015), N)
    ebv = np.abs(rng.normal(0, EBV_E[s], N))
    feh = FEH[s] + rng.normal(0, FEH_E[s], N)
    bprp0 = g.bp_rp - ebv * (AC["BP"] - AC["RP"]) + rng.normal(0, 0.01, N)
    tcol = ct[0] + ct[1] * bprp0 + ct[2] * bprp0 ** 2 + ct[3] * feh + ct[4] * feh * bprp0 + rng.normal(0, ct_sig, N)
    ts = np.array(TSPEC[s], float)
    tspec = np.median(ts); tspec_e = max(np.std(ts), 60.0) if len(ts) > 1 else 150.0
    out = {}
    for tname, Tarr in [("Tcolour", tcol), ("Tspec", tspec + rng.normal(0, tspec_e, N))]:
        F = np.empty(N); fb = np.empty(N)
        for i in range(N):
            m = {b: base[b] + rng.normal(0, errs[b]) - ebv[i] * AC[b] for b in base}
            F[i], fb[i] = fbol_sed(m, Tarr[i])
        F *= 1 + rng.normal(0, 0.02, N)   # zero-point systematics
        d = 1000.0 / plx * pc
        L = 4 * np.pi * d ** 2 * F / Lsun
        R = np.sqrt(L * Lsun / (4 * np.pi * sig * Tarr ** 4)) / Rsun
        # BC route
        MG = base["G"] - ebv * AC["G"] + 5 * np.log10(plx) - 10
        Lbc = 10 ** (-0.4 * (MG + bc_andrae(Tarr) - 4.74))
        Rbc = np.sqrt(Lbc * Lsun / (4 * np.pi * sig * Tarr ** 4)) / Rsun
        q = lambda x: [float(np.percentile(x, 50)), float(np.percentile(x, 16)), float(np.percentile(x, 84))]
        out[tname] = dict(Teff=q(Tarr), L_sed=q(L), R_sed=q(R), L_bc=q(Lbc), R_bc=q(Rbc), blue_tail_frac=float(np.median(fb)),
                          MG=q(MG), dist_pc=q(1000 / plx))
        print(f"{s} {tname}: Teff {q(Tarr)[0]:.0f} [{q(Tarr)[1]:.0f},{q(Tarr)[2]:.0f}]  L_sed {q(L)[0]:.3f} [{q(L)[1]:.3f},{q(L)[2]:.3f}]  "
              f"R_sed {q(R)[0]:.3f} [{q(R)[1]:.3f},{q(R)[2]:.3f}]  L_bc {q(Lbc)[0]:.3f} R_bc {q(Rbc)[0]:.3f} blue-tail {np.median(fb):.2f}  MG {q(MG)[0]:.2f} d {q(1000/plx)[0]:.1f}")
    res[s] = out
res["_colour_teff_fit"] = dict(coef=[float(x) for x in ct], sigma=float(ct_sig), n=int(len(n)), ridge=[float(x) for x in coef])
json.dump(res, open(f"{B}/q/radii.json", "w"), indent=1)
