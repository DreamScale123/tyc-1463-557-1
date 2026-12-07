# Refit 5-parameter astrometry of T, S1, S2 from Gaia DR4 epoch astrometry (laptop hand-back), then jackknife.
# Usage: python3 -I fit.py <dir with gaia_dr4_epoch_astrometry_*_part*.csv>
import sys, glob, csv, json, math
import numpy as np
csv.field_size_limit(10**9)
STARS = {"T": 1247688175582546688, "S1": 817780125554614912, "S2": 369906845803082880}
PUB = {"T": (10.16, 10.10), "S1": (6.84, 6.79), "S2": (4.87, 4.84)}   # DR3, DR4 published parallax (mas), from earlier work
T0 = 2739.375  # J2017.5 in days after J2010.0 (TCB)

def arr(s, typ=float):
    out = []
    for x in s.split(";"):
        x = x.strip()
        if x in ("", "nan", "NaN"): out.append(float("nan"))
        elif x in ("True", "true"): out.append(1.0)
        elif x in ("False", "false"): out.append(0.0)
        else: out.append(typ(x))
    return out

def load(D, sid):
    rows = []
    for f in sorted(glob.glob(f"{D}/gaia_dr4_epoch_astrometry_{sid}_part*.csv"), key=lambda p: int(p.split("_part")[1].split(".")[0])):
        with open(f, newline="") as fh:
            for r in csv.DictReader(fh):
                rows.append(r)
    obs = []
    for r in rows:
        try: pf = float(r["parallax_factor_al"])
        except: continue
        if not np.isfinite(pf): continue
        tid = int(r["transit_id"])
        t = arr(r["obs_time_tcb"]); psi = arr(r["scan_pos_angle"]); w = arr(r["centroid_pos_al"]); e = arr(r["centroid_pos_error_al"])
        used = arr(r["used_by_agis_al"]); gates = arr(r["gates"]); mu = arr(r["mu"]); cf = arr(r["colour_factor_al"])
        bc = float(r["obs_time_bary_corr"])
        for k in range(len(w)):
            if not (np.isfinite(w[k]) and np.isfinite(psi[k]) and np.isfinite(e[k])): continue
            obs.append(dict(tid=tid, ccd=k, t=(t[k] + bc) * 1e-9 / 86400.0, psi=math.radians(psi[k]), w=w[k], e=e[k], used=int(used[k]),
                            pf=pf, gate=int(gates[k]) if np.isfinite(gates[k]) else -1, mu=mu[k], zeta=float(r["zeta"]),
                            exn=float(r["agis_source_excess_noise"]), cf=cf[k] if k < len(cf) else float("nan"),
                            fov=(tid >> 15) & 3, row=(tid >> 12) & 7))
    return rows, obs

def fit(obs, extra=None):
    o = obs
    tau = np.array([(x["t"] - T0) / 365.25 for x in o]); s = np.sin([x["psi"] for x in o]); c = np.cos([x["psi"] for x in o])
    pf = np.array([x["pf"] for x in o]); w = np.array([x["w"] for x in o])
    sig = np.sqrt(np.array([x["e"] for x in o]) ** 2 + np.array([x["exn"] for x in o]) ** 2)
    cols = [s, c, pf, tau * s, tau * c]
    if extra is not None: cols += extra
    A = np.vstack(cols).T
    Aw = A / sig[:, None]; yw = w / sig
    cov = np.linalg.inv(Aw.T @ Aw); p = cov @ Aw.T @ yw
    res = w - A @ p
    chi2 = float(np.sum((res / sig) ** 2)); dof = len(w) - len(p)
    return p, np.sqrt(np.diag(cov)), res, chi2 / dof, sig

