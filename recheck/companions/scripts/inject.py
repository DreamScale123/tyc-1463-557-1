"""Injection of dark-companion orbits into the real DR4 epoch astrometry (recheck_comp).

For each star, eccentricity e and period P (grid), draws NOR random orientations (deterministic seed)
and computes, for a UNIT photocentre semi-major axis (alpha = 1 mas), the coefficients that give the
exact post-injection statistics as quadratic functions of alpha:
  chi2_ccd(alpha)  = chi2_0 + 2 alpha c1 + alpha^2 c2            (5-par CCD-level fit, test A1)
  RSS_k(alpha)     = RSS_k0 + 2 alpha d1_k + alpha^2 d2_k        (transit-level 5/7/9-par, test A2)
and, for the RV test, the unit-K RV curve statistics at the real RVS transit times.
alpha and K both scale as q = M2 / (M1+M2)^(2/3), so any companion/primary mass is evaluated later.
Usage: python3 -I inject.py <star> <e>
"""
import sys, json, numpy as np
sys.path.insert(0, "recheck/companions/scripts")
from astro import load, design, wls, transit_level, design_t

NM = {'T': 1247688175582546688, 'S1': 817780125554614912, 'S2': 369906845803082880,
      'S3': 4991372058087030144, 'S4': 5040370900425205760}
YR = 365.25
PGRID = np.logspace(np.log10(0.05 / YR), np.log10(1000.0), 81)  # years
NOR = 2000


def kepler(M, e):
    M = np.mod(M, 2 * np.pi)
    if e == 0:
        return M
    E = M + 0.85 * e * np.sign(np.sin(M))
    for _ in range(40):
        f = E - e * np.sin(E) - M
        E = E - f / (1 - e * np.cos(E))
    return E


def orient(seed, n):
    rng = np.random.default_rng(seed)
    cosi = rng.uniform(-1, 1, n)
    Om = rng.uniform(0, 2 * np.pi, n)
    om = rng.uniform(0, 2 * np.pi, n)
    M0 = rng.uniform(0, 2 * np.pi, n)
    return cosi, Om, om, M0


def orbit(tau, P, e, cosi, Om, om, M0):
    """Unit-alpha photocentre offsets (dra*, ddec) [mas] and unit-K RV shape at times tau [yr].
    Returns arrays (n_orient, n_t)."""
    M = 2 * np.pi * tau[None, :] / P + M0[:, None]
    E = kepler(M, e)
    X = np.cos(E) - e
    Y = np.sqrt(1 - e * e) * np.sin(E)
    sinI = np.sqrt(1 - cosi ** 2)
    A = (np.cos(om) * np.cos(Om) - np.sin(om) * np.sin(Om) * cosi)[:, None]
    B = (np.cos(om) * np.sin(Om) + np.sin(om) * np.cos(Om) * cosi)[:, None]
    F = (-np.sin(om) * np.cos(Om) - np.cos(om) * np.sin(Om) * cosi)[:, None]
    G = (-np.sin(om) * np.sin(Om) + np.cos(om) * np.cos(Om) * cosi)[:, None]
    ddec = A * X + F * Y
    dra = B * X + G * Y
    return dra, ddec


def rvshape(tau, P, e, cosi, om, M0):
    """RV of the primary for K-unit with sin i included: sin i * [cos(nu+om) + e cos om] / sqrt(1-e^2)."""
    M = 2 * np.pi * tau[None, :] / P + M0[:, None]
    E = kepler(M, e)
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    sinI = np.sqrt(1 - cosi ** 2)[:, None]
    return sinI * (np.cos(nu + om[:, None]) + e * np.cos(om)[:, None]) / np.sqrt(1 - e * e)


def prep(nm):
    c, meta = load(NM[nm])
    A = design(c.tau.values, c.theta.values, c.fw.values)
    wt = 1 / c.err.values ** 2
    x, C, r0, chi2_0 = wls(A, c.w.values, wt)
    # per-transit sums for exact CCD-level injection (signal constant within a transit)
    tl = transit_level(c)
    tids = tl.index.values
    idx = {t: i for i, t in enumerate(tids)}
    ti = np.array([idx[t] for t in c.tid.values])
    nt = len(tids)
    s, co = np.sin(c.theta.values), np.cos(c.theta.values)
    Rs = np.bincount(ti, wt * r0 * s, nt); Rc = np.bincount(ti, wt * r0 * co, nt)
    Sss = np.bincount(ti, wt * s * s, nt); Scc = np.bincount(ti, wt * co * co, nt); Ssc = np.bincount(ti, wt * s * co, nt)
    Ms = np.stack([np.bincount(ti, wt * A[:, j] * s, nt) for j in range(5)], 1)  # (nt,5)
    Mc = np.stack([np.bincount(ti, wt * A[:, j] * co, nt) for j in range(5)], 1)
    # transit level for test A2
    real = json.load(open("recheck/companions/out/real_fit.json"))[nm]
    sx = real["s_extra_mas"]
    wtt = 1 / (tl.err.values ** 2 + sx ** 2)
    y = tl.w.values
    Q, rss0 = {}, {}
    for k in (5, 7, 9):
        At = design_t(tl, k)
        Aw = At * wtt[:, None]
        Ck = np.linalg.inv(At.T @ Aw)
        # W P = W - W A C A^T W
        Qk = np.diag(wtt) - Aw @ Ck @ Aw.T
        Q[k] = Qk
        rss0[k] = float(y @ Qk @ y)
    return dict(N=len(c), chi2_0=chi2_0, C=C, Rs=Rs, Rc=Rc, Sss=Sss, Scc=Scc, Ssc=Ssc, Ms=Ms, Mc=Mc,
                tau_t=tl.tau.values, sin_t=tl["sin"].values, cos_t=tl["cos"].values, y=y, Q=Q, rss0=rss0, nt=nt)


def run(nm, e):
    pr = prep(nm)
    rvt = np.array(json.load(open("recheck/companions/out/rvs_times.json"))[nm]["tau_valid"])
    nP = len(PGRID)
    c1 = np.zeros((nP, NOR)); c2 = np.zeros((nP, NOR))
    d1 = {k: np.zeros((nP, NOR)) for k in (5, 7, 9)}; d2 = {k: np.zeros((nP, NOR)) for k in (5, 7, 9)}
    rvS = np.zeros((nP, NOR))
    sini = None
    for ip, P in enumerate(PGRID):
        seed = hash((nm, int(round(e * 10)), ip)) % (2 ** 32)
        seed = int(abs(hash(f"{nm}-{e:.1f}-{ip}")) % (2 ** 32)) if False else (ip * 1000003 + int(e * 10) * 7919 + sum(map(ord, nm)) * 104729) % (2 ** 32)
        cosi, Om, om, M0 = orient(seed, NOR)
        dra, ddec = orbit(pr["tau_t"], P, e, cosi, Om, om, M0)       # (NOR, nt)
        # A1 exact CCD-level
        c1[ip] = dra @ pr["Rs"] + ddec @ pr["Rc"]
        sWs = (dra ** 2) @ pr["Sss"] + 2 * (dra * ddec) @ pr["Ssc"] + (ddec ** 2) @ pr["Scc"]
        b = dra @ pr["Ms"] + ddec @ pr["Mc"]                         # (NOR,5)
        c2[ip] = sWs - np.einsum("ij,jk,ik->i", b, pr["C"], b)
        # A2 transit level
        st = dra * pr["sin_t"][None, :] + ddec * pr["cos_t"][None, :]
        for k in (5, 7, 9):
            Qk = pr["Q"][k]
            d1[k][ip] = st @ (Qk @ pr["y"])
            d2[k][ip] = np.einsum("ij,jk,ik->i", st, Qk, st)
        # RV: unit-K curve at the RVS epochs -> sum of squared deviations from the mean
        u = rvshape(rvt, P, e, cosi, om, M0)
        rvS[ip] = np.sum((u - u.mean(1, keepdims=True)) ** 2, 1)
    np.savez_compressed(f"recheck/companions/out/inj_{nm}_e{e:.1f}.npz",
                        P=PGRID, c1=c1, c2=c2, d1_5=d1[5], d2_5=d2[5], d1_7=d1[7], d2_7=d2[7], d1_9=d1[9], d2_9=d2[9],
                        rvS=rvS, N=pr["N"], chi2_0=pr["chi2_0"], rss0=np.array([pr["rss0"][5], pr["rss0"][7], pr["rss0"][9]]),
                        nt=pr["nt"], nrv=len(rvt))
    print(nm, e, "done", flush=True)


if __name__ == "__main__":
    run(sys.argv[1], float(sys.argv[2]))
