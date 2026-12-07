# Refit 5-parameter astrometry of T, S1, S2 from Gaia DR4 epoch astrometry (laptop hand-back), then jackknife.
# Usage: python3 -I fit.py <dir with gaia_dr4_epoch_astrometry_*_part*.csv>
import sys, glob, csv, json, math
import numpy as np
csv.field_size_limit(10**9)
D = sys.argv[1]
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

def load(sid):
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

out = {}
for name, sid in STARS.items():
    rows, obs = load(sid)
    used = [x for x in obs if x["used"] == 1 and x["ccd"] >= 1]
    print(f"\n=== {name} {sid}: transits {len(rows)}, CCD obs with astrometry {len(obs)}, used by AGIS (AF) {len(used)}; fov values {sorted(set(x['fov'] for x in used))}, rows {sorted(set(x['row'] for x in used))}, gates {sorted(set(x['gate'] for x in used))}")
    p, e, res, rchi, sig = fit(used)
    # error scale: inflate by sqrt(reduced chi2) and also by per-transit correlation (bootstrap over transits below)
    print(f"all used: dra* {p[0]:+.3f} ddec {p[1]:+.3f} mas | plx {p[2]:.3f} +- {e[2]:.3f} | pmra {p[3]:+.3f} pmdec {p[4]:+.3f} mas/yr | red.chi2 {rchi:.2f} | rms res {np.std(res):.3f} mas | published DR3/DR4 {PUB[name]}")
    # robust refit: clip |res| > 5 sigma (scaled)
    keep = np.abs(res / sig) < 5 * math.sqrt(max(rchi, 1))
    used2 = [x for x, k in zip(used, keep) if k]
    p2, e2, res2, rchi2, sig2 = fit(used2)
    print(f"clipped ({len(used) - len(used2)} dropped): plx {p2[2]:.3f} +- {e2[2]:.3f} | red.chi2 {rchi2:.2f} | rms {np.std(res2):.3f}")
    # bootstrap over transits for an honest error
    tids = sorted(set(x["tid"] for x in used2)); rng = np.random.default_rng(1); bs = []
    by = {}
    for x in used2: by.setdefault(x["tid"], []).append(x)
    for _ in range(400):
        samp = rng.choice(tids, len(tids))
        oo = [x for t in samp for x in by[t]]
        try: bs.append(fit(oo)[0][2])
        except Exception: pass
    print(f"bootstrap over {len(tids)} transits: plx {np.mean(bs):.3f} +- {np.std(bs):.3f}")
    res_out = {"n_transits": len(tids), "n_obs": len(used2), "plx": float(p2[2]), "plx_err_formal": float(e2[2]), "plx_err_boot": float(np.std(bs)),
               "pm": [float(p2[3]), float(p2[4])], "rchi2": rchi2, "rms": float(np.std(res2)), "subsets": {}}
    # subsets
    tau = np.array([(x["t"] - T0) / 365.25 + 2017.5 for x in used2])
    def sub(label, mask):
        oo = [x for x, m in zip(used2, mask) if m]
        nt = len(set(x["tid"] for x in oo))
        if nt < 12: print(f"   {label:34s} too few transits ({nt})"); return
        try:
            pp, ee, rr, rc, _ = fit(oo)
        except Exception as ex:
            print(f"   {label:34s} fit failed {ex}"); return
        # bootstrap error
        b = {}; 
        for x in oo: b.setdefault(x["tid"], []).append(x)
        tt = sorted(b); r2 = np.random.default_rng(2); bb = []
        for _ in range(200):
            sp = r2.choice(tt, len(tt)); o3 = [x for t in sp for x in b[t]]
            try: bb.append(fit(o3)[0][2])
            except Exception: pass
        bb = np.array(bb); bb = bb[np.isfinite(bb)]
        eb = float(np.percentile(bb, 84) - np.percentile(bb, 16)) / 2 if len(bb) > 20 else float("nan")
        print(f"   {label:34s} transits {nt:3d} obs {len(oo):4d}  plx {pp[2]:7.3f} +- {eb:.3f}  (diff from full {pp[2] - p2[2]:+.3f}, {(pp[2] - p2[2]) / max(eb, 1e-6):+.1f} sigma)")
        res_out["subsets"][label] = {"n_transits": nt, "plx": float(pp[2]), "err": eb}
    yrs = sorted(set(np.floor(tau).astype(int)))
    for y in yrs: sub(f"drop year {y}", np.floor(tau).astype(int) != y)
    sub("first half (<= DR3 span, to 2017.4)", tau < 2017.4)
    sub("second half (after 2017.4)", tau >= 2017.4)
    for fv in sorted(set(x["fov"] for x in used2)): sub(f"field of view {fv} only", np.array([x["fov"] == fv for x in used2]))
    sub("parallax factor > 0 only", np.array([x["pf"] > 0 for x in used2]))
    sub("parallax factor < 0 only", np.array([x["pf"] < 0 for x in used2]))
    psi = np.degrees([x["psi"] for x in used2]) % 180
    sub("scan angle 0-90 (mod 180)", psi < 90); sub("scan angle 90-180 (mod 180)", psi >= 90)
    for g in sorted(set(x["gate"] for x in used2)): sub(f"gate {g} only", np.array([x["gate"] == g for x in used2]))
    cc = np.array([x["ccd"] for x in used2]); sub("CCD strips 1-4", cc <= 4); sub("CCD strips 5-9", cc >= 5)
    rw = np.array([x["row"] for x in used2])
    sub("CCD rows 1-3", rw <= 3); sub("CCD rows 4-7", rw >= 4)
    # what the fault reading needs
    out[name] = res_out
    # residual structure: annual sinusoid left in residuals? scan-angle harmonics?
    ps = np.array([x["psi"] for x in used2])
    for lab, extra in [("cos2psi,sin2psi", [np.cos(2 * ps), np.sin(2 * ps)]), ("cos3psi,sin3psi", [np.cos(3 * ps), np.sin(3 * ps)])]:
        pe, ee, _, rc, _ = fit(used2, extra)
        print(f"   with extra terms {lab}: plx {pe[2]:.3f}; amplitudes {pe[5]:+.3f} +- {ee[5]:.3f}, {pe[6]:+.3f} +- {ee[6]:.3f} mas; red.chi2 {rc:.2f}")
json.dump(out, open("fit_results.json", "w"), indent=1)
