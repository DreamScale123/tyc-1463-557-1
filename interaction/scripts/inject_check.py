# Injection check of Part B astrometric test: inject circular orbits of a 0.6 Msun dark companion into the REAL per-transit
# data, rerun the full period scan (same 64-period grid, P <= 4000 d) + acceleration fit, and count a detection when
# max delta-chi2 over periods > the real data's own max (or acceleration delta-chi2 > real value + chi2_2 97.5% quantile).
# Compare with the fraction predicted by the noncentral-chi2 rule in companion.py at the same (M2, P).
import sys, json, math, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location("cm", sys.argv[1]); 
src = open(sys.argv[1]).read().split("res = {}")[0]      # reuse loader/design/wls definitions only
ARGS = list(sys.argv); ns = {}; sys.argv = [sys.argv[0], sys.argv[2], sys.argv[3], "/dev/null"]; exec(compile(src, "companion_defs", "exec"), ns)
rng = np.random.default_rng(7); out = {}
for name, sid in ns["STARS"].items():
    tr, ra0, de0 = ns["load"](sid); A, tau, s, c = ns["design"](tr); y = np.array([x["w"] for x in tr]); e = np.array([x["e"] for x in tr])
    comp = json.load(open(ARGS[4]))[name]; eps = comp["eps_mas"]; sig = np.sqrt(e**2 + eps**2)
    p, ch0 = ns["wls"](A, y, sig); keep = np.abs((y - A @ p) / sig) < 5
    A, tau, s, c, y, sig = A[keep], tau[keep], s[keep], c[keep], y[keep], sig[keep]; tday = tau * 365.25
    periods = np.array(comp["periods_d"]); grid = periods[periods <= 4000]
    Qs = []
    for P in grid:
        ph = 2*math.pi*tday/P; Qs.append(np.hstack([A, np.vstack([np.cos(ph)*s, np.sin(ph)*s, np.cos(ph)*c, np.sin(ph)*c]).T]))
    Aacc = np.hstack([A, np.vstack([0.5*tau**2*s, 0.5*tau**2*c]).T])
    def scan(yy):
        _, c0 = ns["wls"](A, yy, sig); d = [c0 - ns["wls"](X, yy, sig)[1] for X in Qs]; da = c0 - ns["wls"](Aacc, yy, sig)[1]
        return max(d), da
    dmax0, da0 = scan(y)
    plx = comp["plx"]; M1 = comp["M1"]; M2 = 0.6; Mt = M1 + M2; res = {}
    for Pt in (3.0, 30.0, 300.0, 1000.0, 3000.0, 10000.0, 30000.0):
        alpha = plx * (Mt * (Pt/365.25)**2)**(1/3) * M2 / Mt; det = 0; NTR = 40
        for k in range(NOR := NTR):
            ci = rng.uniform(0, 1); Om = rng.uniform(0, 2*math.pi); ph0 = rng.uniform(0, 2*math.pi); u = 2*math.pi*tday/Pt + ph0
            ddec = math.cos(Om)*np.cos(u) - math.sin(Om)*np.sin(u)*ci; dra = math.sin(Om)*np.cos(u) + math.cos(Om)*np.sin(u)*ci
            dm, da = scan(y + alpha*(dra*s + ddec*c))
            det += (dm > dmax0 + 11.1) or (da > da0 + 7.38)   # +chi2_4 / chi2_2 97.5% quantiles above the real peaks
        ip = int(np.argmin(np.abs(periods - Pt))); im = int(np.argmin(np.abs(np.array(comp["masses"]) - M2)))
        res[f"{Pt:g}"] = dict(alpha_mas=alpha, injected_detected=det/NOR, ncx2_rule_excluded=comp["frac"]["astro"][im][ip], n=NOR)
        print(f"{name} P={Pt:>7g} d alpha={alpha:8.3f} mas: blind-scan detection {det/NOR:.2f}  vs noncentral-chi2 rule {comp['frac']['astro'][im][ip]:.2f}")
    out[name] = dict(real_max_dchi2=dmax0, real_acc_dchi2=da0, cells=res)
json.dump(out, open(ARGS[5], "w"), indent=1)

# Boundary check: at the mass where the noncentral-chi2 rule excludes ~50-90% of orientations, inject into the real data at
# the SAME period and count orientations where delta-chi2(P) of real+signal exceeds the real delta-chi2(P) by more than the
# chi2_4 97.5% quantile (11.1) -- i.e. a clear, period-specific detection.
out2 = {}
for name, sid in ns["STARS"].items():
    tr, ra0, de0 = ns["load"](sid); A, tau, s, c = ns["design"](tr); y = np.array([x["w"] for x in tr]); e = np.array([x["e"] for x in tr])
    comp = json.load(open(ARGS[4]))[name]; eps = comp["eps_mas"]; sig = np.sqrt(e**2 + eps**2)
    p, _ = ns["wls"](A, y, sig); keep = np.abs((y - A @ p) / sig) < 5
    A, tau, s, c, y, sig = A[keep], tau[keep], s[keep], c[keep], y[keep], sig[keep]; tday = tau * 365.25
    periods = np.array(comp["periods_d"]); masses = np.array(comp["masses"]); F = np.array(comp["frac"]["astro"]); M1 = comp["M1"]; plx = comp["plx"]
    rows = []
    for Pt in (3.0, 30.0, 300.0, 3000.0):
        ip = int(np.argmin(np.abs(periods - Pt))); P = periods[ip]; col = F[:, ip]
        cand = np.where((col >= 0.4) & (col <= 0.95))[0]
        if len(cand) == 0: continue
        im = cand[0]; M2 = masses[im]; Mt = M1 + M2; alpha = plx * (Mt * (P/365.25)**2)**(1/3) * M2 / Mt
        ph = 2*math.pi*tday/P; X = np.hstack([A, np.vstack([np.cos(ph)*s, np.sin(ph)*s, np.cos(ph)*c, np.sin(ph)*c]).T])
        Aacc = np.hstack([A, np.vstack([0.5*tau**2*s, 0.5*tau**2*c]).T])
        d0 = ns["wls"](A, y, sig)[1] - ns["wls"](X, y, sig)[1]; da0 = ns["wls"](A, y, sig)[1] - ns["wls"](Aacc, y, sig)[1]; det = 0; N = 100
        for k in range(N):
            ci = rng.uniform(0, 1); Om = rng.uniform(0, 2*math.pi); ph0 = rng.uniform(0, 2*math.pi); u = 2*math.pi*tday/P + ph0
            yy = y + alpha*((math.sin(Om)*np.cos(u) + math.cos(Om)*np.sin(u)*ci)*s + (math.cos(Om)*np.cos(u) - math.sin(Om)*np.sin(u)*ci)*c)
            c0 = ns["wls"](A, yy, sig)[1]; d = c0 - ns["wls"](X, yy, sig)[1]; da = c0 - ns["wls"](Aacc, yy, sig)[1]
            det += (d > d0 + 11.1) or (da > da0 + 7.38)
        rows.append(dict(P=P, M2=M2, alpha=alpha, rule=col[im], injected=det/N))
        print(f"{name} P={P:8.1f} d M2={M2:.3f} alpha={alpha:.3f} mas: rule excludes {col[im]:.2f}; real-data injection clear detection {det/N:.2f}")
    out2[name] = rows
d = json.load(open(ARGS[5])); d["boundary"] = out2; json.dump(d, open(ARGS[5], "w"), indent=1)
