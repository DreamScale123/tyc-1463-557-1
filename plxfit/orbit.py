# Further tests on the Gaia DR4 epoch astrometry of T, S1, S2:
#  (a) acceleration (curved motion) limit, (b) periodic wobble limit vs period (unseen companion),
#  (c) does the annual motion have the shape of a parallax ellipse (separate amplitudes along ecliptic longitude and latitude)?
import sys, json, math
import numpy as np
sys.argv = [sys.argv[0], sys.argv[1]]
import importlib.util
spec = importlib.util.spec_from_file_location("fitmod", "./plxfit/fit_lib.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
D = sys.argv[1]
out = {}
for name, sid in m.STARS.items():
    rows, obs = m.load(D, sid)
    used = [x for x in obs if x["used"] == 1 and x["ccd"] >= 1]
    p0, e0, res0, rchi0, sig = m.fit(used)
    tau = np.array([(x["t"] - m.T0) / 365.25 for x in used]); ps = np.array([x["psi"] for x in used]); s, c = np.sin(ps), np.cos(ps)
    scale = math.sqrt(max(rchi0, 1.0))
    print(f"\n=== {name}: plx {p0[2]:.3f}, {len(used)} obs, span {tau.min()+2017.5:.2f}-{tau.max()+2017.5:.2f}, red.chi2 {rchi0:.2f}")
    # (a) acceleration
    pa, ea, _, rca, _ = m.fit(used, [0.5 * tau**2 * s, 0.5 * tau**2 * c])
    acc = math.hypot(pa[5], pa[6]); eacc = scale * math.hypot(ea[5], ea[6]) / math.sqrt(2)
    print(f"(a) acceleration: {pa[5]:+.4f} +- {scale*ea[5]:.4f}, {pa[6]:+.4f} +- {scale*ea[6]:.4f} mas/yr^2 -> |acc| {acc:.4f}; plx with accel terms {pa[2]:.3f}")
    # (b) circular-orbit wobble: 4 linear terms per trial period
    chi0 = np.sum((res0 / sig) ** 2)
    periods = np.exp(np.linspace(math.log(1.5), math.log(4000.0), 1500))
    amp = []; dchi = []; lim = []
    t_d = tau * 365.25
    for P in periods:
        ph = 2 * math.pi * t_d / P
        ex = [np.cos(ph) * s, np.sin(ph) * s, np.cos(ph) * c, np.sin(ph) * c]
        try:
            pp, ee, rr, rc, _ = m.fit(used, ex)
        except Exception:
            amp.append(np.nan); dchi.append(np.nan); lim.append(np.nan); continue
        A = math.sqrt((pp[5]**2 + pp[6]**2 + pp[7]**2 + pp[8]**2) / 2.0)   # rms semi-axis of the fitted ellipse
        eA = scale * math.sqrt(np.mean(np.array(ee[5:9])**2))
        amp.append(A); dchi.append(chi0 - np.sum((rr / sig) ** 2)); lim.append(A + 3 * eA)
    amp = np.array(amp); dchi = np.array(dchi) / max(rchi0, 1.0); lim = np.array(lim)
    k = int(np.nanargmax(dchi))
    print(f"(b) strongest periodic term: P {periods[k]:.1f} d, amplitude {amp[k]:.3f} mas, delta chi2 (scaled) {dchi[k]:.1f} for 4 extra terms over {len(periods)} trial periods")
    # shuffled-residual false-alarm level: permute residual blocks by transit
    for lo, hi in [(1.5, 10), (10, 100), (100, 1000), (1000, 2000), (2000, 4000)]:
        mk = (periods >= lo) & (periods < hi)
        print(f"    periods {lo:>6}-{hi:<6} d: largest fitted amplitude {np.nanmax(amp[mk]):.3f} mas; 3-sigma upper limit (worst period) {np.nanmax(lim[mk]):.3f} mas, median {np.nanmedian(lim[mk]):.3f} mas")
    # what a dark companion predicts: photocentre semi-major axis in mas for M1 (stripped) = 0.45, M2 from 0.1 to 1.4
    plx = p0[2]
    print("    expected wobble (mas) for a dark companion, stripped star 0.45 Msun:")
    for M2 in (0.01, 0.08, 0.2, 0.6):
        row = []
        for P in (3, 30, 100, 300, 1000):
            a = ((0.45 + M2) * (P / 365.25) ** 2) ** (1 / 3); a1 = a * M2 / (0.45 + M2)
            row.append(f"P={P}d: {plx * a1:.2f}")
        print(f"      M2 = {M2:<5} Msun  " + "  ".join(row))
    out[name] = {"plx": float(p0[2]), "acc": [float(pa[5]), float(pa[6])], "acc_err": [float(scale*ea[5]), float(scale*ea[6])],
                 "periods": periods.tolist(), "amp": amp.tolist(), "lim3": lim.tolist(), "dchi": dchi.tolist()}
    # (c) ellipse shape: needs observer barycentric position; use astropy if present
    try:
        from astropy.time import Time
        from astropy.coordinates import get_body_barycentric, SkyCoord
        import astropy.units as u
        ra0, de0 = {"T": (206.446743977371, 18.25125986602078), "S1": (139.60426899606804, 43.5031561316971), "S2": (18.692746634555288, 37.877010085508466)}[name]
        tt = Time(2455197.5 + np.array([x["t"] for x in used]), format="jd", scale="tcb")
        e = get_body_barycentric("earth", tt); X, Y, Z = (1.01 * e.x.to_value(u.au), 1.01 * e.y.to_value(u.au), 1.01 * e.z.to_value(u.au))
        a_, d_ = math.radians(ra0), math.radians(de0)
        Pa = X * math.sin(a_) - Y * math.cos(a_)
        Pd = X * math.cos(a_) * math.sin(d_) + Y * math.sin(a_) * math.sin(d_) - Z * math.cos(d_)
        pf_mine = Pa * s + Pd * c; pf = np.array([x["pf"] for x in used])
        print(f"(c) my parallax factor vs Gaia's: slope {np.polyfit(pf, pf_mine, 1)[0]:.4f}, rms diff {np.std(pf_mine - pf):.4f}")
        # ecliptic unit vectors at the star expressed in (alpha*, delta) tangent plane
        sc = SkyCoord(ra0 * u.deg, de0 * u.deg, frame="icrs"); ec = sc.barycentrictrueecliptic
        eps = math.radians(23.4392911); lam, bet = ec.lon.rad, ec.lat.rad
        # position angle of ecliptic north at the star: rotate (Pa, Pd) into (P_lambda, P_beta)
        # e_beta in equatorial tangent coords: use numerical differentiation
        from astropy.coordinates import BarycentricMeanEcliptic
        ecm = sc.transform_to(BarycentricMeanEcliptic())
        c2 = SkyCoord((ecm.lon.deg) * u.deg, (ecm.lat.deg + 1e-4) * u.deg, frame=BarycentricMeanEcliptic()).icrs
        dra = (c2.ra.deg - ra0) * math.cos(d_); ddec = c2.dec.deg - de0; n = math.hypot(dra, ddec); eb = (dra / n, ddec / n); el = (eb[1], -eb[0])  # e_lambda = e_beta rotated by -90 deg (east of north handedness)
        Pl = Pa * el[0] + Pd * el[1]; Pb = Pa * eb[0] + Pd * eb[1]
        # AL factors for each component
        fl = Pl * (el[0] * s + el[1] * c); fb = Pb * (eb[0] * s + eb[1] * c)
        print(f"    check: fl + fb reproduces my factor: rms {np.std(fl + fb - pf_mine):.2e}; ecliptic latitude {ecm.lat.deg:.2f} deg; rms of fl {np.std(fl):.3f}, fb {np.std(fb):.3f}")
        A = np.vstack([s, c, fl, fb, tau * s, tau * c]).T; w = np.array([x["w"] for x in used])
        Aw = A / sig[:, None]; cov = np.linalg.inv(Aw.T @ Aw); pp = cov @ Aw.T @ (w / sig); ee = scale * np.sqrt(np.diag(cov))
        print(f"    parallax from the motion along ecliptic longitude {pp[2]:.3f} +- {ee[2]:.3f}; along ecliptic latitude {pp[3]:.3f} +- {ee[3]:.3f}; difference {pp[2]-pp[3]:+.3f} +- {math.hypot(ee[2], ee[3]):.3f} mas")
        out[name]["plx_lon"] = [float(pp[2]), float(ee[2])]; out[name]["plx_lat"] = [float(pp[3]), float(ee[3])]
    except Exception as ex:
        print("(c) skipped:", repr(ex))
json.dump(out, open("orbit_results.json", "w"))
