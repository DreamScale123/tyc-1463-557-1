# Copy of the coordinator's _lead/census/epoch/refit.py (unchanged method); only the fit_lib path and the output path point to gravcensus.
# Distance test on Gaia DR4 epoch astrometry for the census candidates (same method as plxfit/, direct CSV format).
# Usage: python3 -I refit.py <data dir> <id> [<id> ...]     (data dir holds ea_<id>.csv; scripts live elsewhere)
import sys, csv, json, math, importlib.util
import numpy as np
csv.field_size_limit(10**9)
spec = importlib.util.spec_from_file_location("fitmod", "gravity_census/scripts/fit_lib.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
from astropy.time import Time
from astropy.coordinates import get_body_barycentric, SkyCoord, BarycentricMeanEcliptic
import astropy.units as u
DD = sys.argv[1]; T0 = m.T0
def arr(s):
    s = s.strip().strip("()[]{}")
    out = []
    for x in s.split(","):
        x = x.strip().strip('"')
        if x in ("", "nan", "NaN", "null"): out.append(float("nan"))
        elif x.lower() == "true": out.append(1.0)
        elif x.lower() == "false": out.append(0.0)
        else: out.append(float(x))
    return out
def load(sid):
    rows = list(csv.DictReader(open(f"{DD}/ea_{sid}.csv", newline=""))); obs = []
    for r in rows:
        try: pf = float(r["parallax_factor_al"]); bc = float(r["obs_time_bary_corr"])
        except Exception: continue
        if not (np.isfinite(pf) and np.isfinite(bc)): continue
        tid = int(r["transit_id"]); t = arr(r["obs_time_tcb"]); psi = arr(r["scan_pos_angle"]); w = arr(r["centroid_pos_al"]); e = arr(r["centroid_pos_error_al"])
        used = arr(r["used_by_agis_al"]); gates = arr(r["gates"])
        for k in range(len(w)):
            if not (np.isfinite(w[k]) and np.isfinite(psi[k]) and np.isfinite(e[k])): continue
            obs.append(dict(tid=tid, ccd=k, t=(t[k] + bc) * 1e-9 / 86400.0, psi=math.radians(psi[k]), w=w[k], e=e[k], used=int(used[k]), pf=pf,
                            gate=int(gates[k]) if np.isfinite(gates[k]) else -1, exn=float(r["agis_source_excess_noise"]), fov=(tid >> 15) & 3, row=(tid >> 12) & 7))
    return rows, obs, float(rows[0]["ra0"]), float(rows[0]["dec0"])
def boot(oo, n=200, seed=2):
    b = {}
    for x in oo: b.setdefault(x["tid"], []).append(x)
    tt = sorted(b); rg = np.random.default_rng(seed); bb = []
    for _ in range(n):
        sp = rg.choice(tt, len(tt))
        try: bb.append(m.fit([x for t in sp for x in b[t]])[0][2])
        except Exception: pass
    bb = np.array(bb); bb = bb[np.isfinite(bb)]
    return float(np.percentile(bb, 84) - np.percentile(bb, 16)) / 2
out = {}
for sid in sys.argv[2:]:
    rows, obs, ra0, de0 = load(sid)
    used = [x for x in obs if x["used"] == 1 and x["ccd"] >= 1]
    p, e, res, rchi, sig = m.fit(used)
    keep = np.abs(res / sig) < 5 * math.sqrt(max(rchi, 1)); used = [x for x, k in zip(used, keep) if k]
    p, e, res, rchi, sig = m.fit(used); eb = boot(used, 300, 1); nt = len(set(x["tid"] for x in used))
    print(f"\n=== {sid}: transits {nt}, CCD obs {len(used)} | plx {p[2]:.3f} +- {eb:.3f} | red.chi2 {rchi:.2f} | rms {np.std(res):.3f} mas | excess noise {used[0]['exn']:.3f}")
    R = dict(n_transits=nt, n_obs=len(used), plx=float(p[2]), err=eb, rchi2=float(rchi), rms=float(np.std(res)), subsets={})
    yr = np.array([(x["t"] - T0) / 365.25 + 2017.5 for x in used]); psi = np.degrees([x["psi"] for x in used]) % 180
    subs = [(f"drop {y}", np.floor(yr).astype(int) != y) for y in sorted(set(np.floor(yr).astype(int)))]
    subs += [("to 2017.4", yr < 2017.4), ("after 2017.4", yr >= 2017.4), ("pf>0", np.array([x["pf"] > 0 for x in used])), ("pf<0", np.array([x["pf"] < 0 for x in used])), ("scan 0-90", psi < 90), ("scan 90-180", psi >= 90)]
    subs += [(f"fov {fv}", np.array([x["fov"] == fv for x in used])) for fv in sorted(set(x["fov"] for x in used))]
    worst = (0, "", 0)
    for lab, mk in subs:
        oo = [x for x, k in zip(used, mk) if k]
        if len(set(x["tid"] for x in oo)) < 12: continue
        try: pp = m.fit(oo)[0][2]; ee = boot(oo, 120)
        except Exception: continue
        R["subsets"][lab] = [float(pp), ee]
        if abs(pp - p[2]) > abs(worst[0]): worst = (pp - p[2], lab, ee)
    print(f"   {len(R['subsets'])} subsets; largest deviation {worst[0]:+.3f} mas ({100 * worst[0] / p[2]:+.1f}%) in '{worst[1]}' (+- {worst[2]:.3f})")
    R["worst_subset"] = [float(worst[0]), worst[1], float(worst[2])]
    tau = np.array([(x["t"] - T0) / 365.25 for x in used]); ps = np.array([x["psi"] for x in used]); s, c = np.sin(ps), np.cos(ps); scale = math.sqrt(max(rchi, 1.0))
    pa, ea, _, _, _ = m.fit(used, [0.5 * tau**2 * s, 0.5 * tau**2 * c])
    print(f"   acceleration {pa[5]:+.4f} +- {scale * ea[5]:.4f}, {pa[6]:+.4f} +- {scale * ea[6]:.4f} mas/yr^2 ({abs(pa[5]) / (scale * ea[5]):.1f}, {abs(pa[6]) / (scale * ea[6]):.1f} sigma)")
    R["acc"] = [float(pa[5]), float(scale * ea[5]), float(pa[6]), float(scale * ea[6])]
    chi0 = np.sum((res / sig) ** 2); periods = np.exp(np.linspace(math.log(1.5), math.log(2000.0), 700)); amp = []; lim = []; dchi = []; t_d = tau * 365.25
    for P in periods:
        ph = 2 * math.pi * t_d / P
        try: pp, ee, rr, rc, _ = m.fit(used, [np.cos(ph) * s, np.sin(ph) * s, np.cos(ph) * c, np.sin(ph) * c])
        except Exception: amp.append(np.nan); lim.append(np.nan); dchi.append(np.nan); continue
        A = math.sqrt(np.sum(pp[5:9] ** 2) / 2.0); amp.append(A); lim.append(A + 3 * scale * math.sqrt(np.mean(np.array(ee[5:9]) ** 2))); dchi.append((chi0 - np.sum((rr / sig) ** 2)) / max(rchi, 1.0))
    amp, lim, dchi = np.array(amp), np.array(lim), np.array(dchi); k = int(np.nanargmax(dchi)); ny = (periods > 330) & (periods < 400)
    print(f"   wobble: strongest P {periods[k]:.0f} d amp {amp[k]:.3f} mas dchi2 {dchi[k]:.0f}; 3-sigma limit median {np.nanmedian(lim[~ny]):.3f} mas (outside 330-400 d), worst near 1 yr {np.nanmax(lim[ny]):.2f} mas")
    R["wobble"] = dict(P=float(periods[k]), amp=float(amp[k]), dchi=float(dchi[k]), lim_med=float(np.nanmedian(lim[~ny])), lim_1yr=float(np.nanmax(lim[ny])))
    tt = Time(2455197.5 + np.array([x["t"] for x in used]), format="jd", scale="tcb"); eh = get_body_barycentric("earth", tt)
    X, Y, Z = (1.01 * eh.x.to_value(u.au), 1.01 * eh.y.to_value(u.au), 1.01 * eh.z.to_value(u.au)); a_, d_ = math.radians(ra0), math.radians(de0)
    Pa = X * math.sin(a_) - Y * math.cos(a_); Pd = X * math.cos(a_) * math.sin(d_) + Y * math.sin(a_) * math.sin(d_) - Z * math.cos(d_)
    pf_mine = Pa * s + Pd * c; pf = np.array([x["pf"] for x in used])
    sc = SkyCoord(ra0 * u.deg, de0 * u.deg, frame="icrs"); ecm = sc.transform_to(BarycentricMeanEcliptic())
    c2 = SkyCoord(ecm.lon.deg * u.deg, (ecm.lat.deg + 1e-4) * u.deg, frame=BarycentricMeanEcliptic()).icrs
    dra = (c2.ra.deg - ra0) * math.cos(d_); ddec = c2.dec.deg - de0; n = math.hypot(dra, ddec); ebv = (dra / n, ddec / n); el = (ebv[1], -ebv[0])
    Pl = Pa * el[0] + Pd * el[1]; Pb = Pa * ebv[0] + Pd * ebv[1]; fl = Pl * (el[0] * s + el[1] * c); fb = Pb * (ebv[0] * s + ebv[1] * c)
    A = np.vstack([s, c, fl, fb, tau * s, tau * c]).T; w = np.array([x["w"] for x in used]); Aw = A / sig[:, None]; cov = np.linalg.inv(Aw.T @ Aw); pp = cov @ Aw.T @ (w / sig); ee = scale * np.sqrt(np.diag(cov))
    print(f"   parallax-factor check slope {np.polyfit(pf, pf_mine, 1)[0]:.4f}; ecl lat {ecm.lat.deg:+.1f}; plx from longitude motion {pp[2]:.3f} +- {ee[2]:.3f}, from latitude motion {pp[3]:.3f} +- {ee[3]:.3f}; diff {pp[2] - pp[3]:+.3f} +- {math.hypot(ee[2], ee[3]):.3f}")
    R["plx_lon"] = [float(pp[2]), float(ee[2])]; R["plx_lat"] = [float(pp[3]), float(ee[3])]; out[sid] = R
json.dump(out, open("gravity_census/out/refit_results.json", "w"), indent=1)
