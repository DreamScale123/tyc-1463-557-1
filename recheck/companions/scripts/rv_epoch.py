"""Epoch-mode RV test G1 (CRITERIA sec 2) on Gaia DR4 epoch RVs (EPOCH_PARAMETERS_RVS_SINGLE, valid transits).
G1: remove points > 5 robust sigma (1.4826*MAD) from the median; chi2 of constancy about the weighted mean with the
per-transit radial_velocity_error; DETECTED if p < 1e-4.
Injection: same orientations/phases as inject.py (same seeds), injected curve K*u(t) ADDED to the real velocities,
same clipping and chi2 redone. Output: out/rvep_<star>_e<e>.npz with det[iM1, iM2, iP, iorient] (bool).
Usage: python3 -I rv_epoch.py <star>
"""
import sys, json, numpy as np, pandas as pd
from scipy import stats
sys.path.insert(0, "recheck/companions/scripts")
from inject import PGRID, NOR, orient, rvshape
D = "recheck/companions/"
NM = {'T': 1247688175582546688, 'S1': 817780125554614912, 'S2': 369906845803082880,
      'S3': 4991372058087030144, 'S4': 5040370900425205760}
M2GRID = np.array([0.05, 0.08, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.4])
M1S = (0.9, 0.5)
ES = [0.0, 0.3, 0.6, 0.9]
J2017_5 = 2739.375   # days after J2010.0


def load(nm):
    d = pd.read_csv(D + "dl/epochrv/epoch_rvs_dr4.csv")
    s = d[(d.source_id == NM[nm]) & (d.rv_validity_flag == True)].sort_values("obs_time_rv")
    return ((s.obs_time_rv.values - J2017_5) / 365.25, s.radial_velocity.values, s.radial_velocity_error.values, s)


def g1(v, err):
    """v: (..., n). Returns chi2, dof, p, nclip with clipping per row."""
    med = np.median(v, axis=-1, keepdims=True)
    mad = 1.4826 * np.median(np.abs(v - med), axis=-1, keepdims=True)
    keep = np.abs(v - med) <= 5 * mad
    w = keep / err ** 2
    mu = (w * v).sum(-1, keepdims=True) / w.sum(-1, keepdims=True)
    chi2 = (w * (v - mu) ** 2).sum(-1)
    dof = keep.sum(-1) - 1
    return chi2, dof, stats.chi2.sf(chi2, dof), v.shape[-1] - keep.sum(-1)


if __name__ == "__main__":
    nm = sys.argv[1]
    tau, v0, err, s = load(nm)
    chi2, dof, p, ncl = g1(v0, err)
    med = np.median(v0); mad = 1.4826 * np.median(np.abs(v0 - med))
    clipped = [dict(transit_id=int(t), tau=float(x), rv=float(r), err=float(e_)) for t, x, r, e_ in
               zip(s.transit_id, tau, v0, err) if abs(r - med) > 5 * mad]
    real = dict(n_valid=int(len(v0)), n_clipped=int(ncl), clipped=clipped, chi2=float(chi2), dof=int(dof), p=float(p),
                median_rv=float(med), robust_sigma=float(mad), median_err=float(np.median(err)),
                weighted_std=float(np.sqrt(np.cov(v0[np.abs(v0 - med) <= 5 * mad]))),
                detected=bool(p < 1e-4))
    print(nm, json.dumps(real))
    json.dump(real, open(D + f"out/rvep_real_{nm}.json", "w"), indent=1)
    for e in ES:
        det = np.zeros((len(M1S), len(M2GRID), len(PGRID), NOR), bool)
        for ip, P in enumerate(PGRID):
            seed = (ip * 1000003 + int(e * 10) * 7919 + sum(map(ord, nm)) * 104729) % (2 ** 32)
            cosi, Om, om, M0 = orient(seed, NOR)
            u = rvshape(tau, P, e, cosi, om, M0)                    # (NOR, n), unit K
            for a, M1 in enumerate(M1S):
                q = M2GRID / (M1 + M2GRID) ** (2 / 3)
                K = 29.78 * q * P ** (-1 / 3)                        # km/s (P in yr, masses in Msun)
                v = v0[None, None, :] + K[:, None, None] * u[None]  # (nM2, NOR, n)
                _, _, pp, _ = g1(v, err)
                det[a, :, ip] = pp < 1e-4
        np.savez_compressed(D + f"out/rvep_{nm}_e{e:.1f}.npz", det=det, P=PGRID, M2=M2GRID, M1=np.array(M1S))
        i6 = list(M2GRID).index(0.6)
        f = det[0, i6].mean(1)
        ok = np.where(f >= 0.9)[0]
        print(f"  e={e}: M2=0.6 M1=0.9 RV-epoch 90% grid points: {len(ok)}; max P with f>=0.9: "
              f"{PGRID[ok].max() * 365.25 if len(ok) else None}")
