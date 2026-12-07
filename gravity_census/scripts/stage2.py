"""Stage 2 (per survey): gate B positive control + DR4 random-control pass fraction. usage: python3 -I stage2.py apogee|lamost [--gcol logg_cal]"""
import sys, glob, json, numpy as np, pandas as pd
W = "gravity_census"
sys.path.insert(0, f"{W}/scripts")
import census as C
S = sys.argv[1]; GCOL = sys.argv[sys.argv.index("--gcol") + 1] if "--gcol" in sys.argv else "logg_spec"
TAG = S + ("" if GCOL == "logg_spec" else "_" + GCOL)


NSS_T = ["nss_two_body_orbit", "nss_acceleration_astro", "nss_multiple_orbits", "nss_resolved_pair", "nss_non_linear_spectro", "nss_vim_fl", "nss_multiplicity"]


def load_dr4(S):
    """DR4 gaia_source (+ ap_rvs if fetched) for the survey's DR4 id list, NSS parallaxes for stars whose astrometry comes from an NSS solution,
    and full 7-table NSS membership where it was queried (nss_checked)."""
    pfx = S[:2]
    g = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f"{W}/data/gaia/{pfx}4s_dr4_*.csv"))], ignore_index=True).drop_duplicates("source_id")
    g = g.rename(columns={"source_id": "sid"})
    rv = sorted(glob.glob(f"{W}/data/gaia/{pfx}4t_rvs_*.csv"))
    if rv:
        a = pd.concat([pd.read_csv(f) for f in rv], ignore_index=True).drop_duplicates("source_id").rename(columns={"source_id": "sid"})
        g = g.merge(a, on="sid", how="left")
    # NSS astrometric parallaxes (two-body > multiple > acceleration)
    g["plx4_nss"] = np.nan; g["plx4_nss_err"] = np.nan
    for t in ["nss_acceleration_astro", "nss_multiple_orbits", "nss_two_body_orbit"]:
        fs = sorted(glob.glob(f"{W}/data/gaia/{pfx}4n_{t}_*.csv")) + sorted(glob.glob(f"{W}/data/gaia/{pfx}4t_{t}_*.csv"))
        if not fs: continue
        z = pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)
        if "parallax" not in z or not len(z): continue
        z["parallax"] = pd.to_numeric(z.parallax, errors="coerce"); z["parallax_error"] = pd.to_numeric(z.parallax_error, errors="coerce")
        z["source_id"] = pd.to_numeric(z.source_id, errors="coerce")
        z = z[z.parallax.notna() & z.source_id.notna()]; z["source_id"] = z.source_id.astype(np.int64)
        z = z.drop_duplicates("source_id").set_index("source_id")
        m = g.sid.isin(z.index)
        g.loc[m, "plx4_nss"] = g.loc[m, "sid"].map(z.parallax); g.loc[m, "plx4_nss_err"] = g.loc[m, "sid"].map(z.parallax_error)
    g["plx4_best"] = g.plx4.where(g.plx4.notna(), g.plx4_nss)
    g["plx4_best_err"] = g.plx4_err.where(g.plx4.notna(), g.plx4_nss_err)
    g["nss_astro4"] = g.astrometry_origin.astype(str).str.startswith("nss")
    g["origin_ok"] = g.astrometry_origin == "all_source_astrometry"
    # full NSS membership where all 7 tables were queried (targets: <pfx>4t_*, random subsample: <pfx>4c_*)
    checked = set(); member = set()
    for tag in ("4t", "4c"):
        idf = sorted(glob.glob(f"{W}/data/gaia/{pfx}{tag}_ids_*.txt"))
        if not idf: continue
        ok = all(len(glob.glob(f"{W}/data/gaia/{pfx}{tag}_{t}_*.csv")) == len(idf) for t in NSS_T)
        if not ok: continue
        for f in idf: checked |= set(np.loadtxt(f, dtype=np.int64, ndmin=1).tolist())
        for t in NSS_T:
            for f in glob.glob(f"{W}/data/gaia/{pfx}{tag}_{t}_*.csv"):
                z = pd.read_csv(f)
                if len(z): member |= set(z.source_id.astype(np.int64).tolist())
    g["nss_checked"] = g.sid.isin(checked)
    g["nss_table4"] = g.sid.isin(member)
    g["nss4"] = g.nss_astro4 | g.nss_table4
    return g


if __name__ == "__main__":
    d = pd.read_csv(f"{W}/data/{S}/{TAG}_proc.csv", low_memory=False)
    g = load_dr4(S)
    q = d[d.qual].sort_values("snr", ascending=False).drop_duplicates("sid").merge(g, on="sid", how="left")
    q["ratio"] = q.plx4_best / q.plx
    q["dfake"] = 2 * np.log10(q.plx / q.plx4_best)
    R = dict(survey=S, gravity_column=GCOL, n_dr4_rows=int(len(g)))
    pool = q[(q.loggL >= 3.9) & ((q.ruwe >= 1.4) | (q.nss > 0) | (q.ipd > 2)) & q.r.notna()]
    gsub = sorted(glob.glob(f"{W}/data/gaia/{S[:2]}4s_ids_A*.txt")) if S == "lamost" else []
    if gsub:   # Amendment A3: LAMOST gate-B pool restricted to the stars from the first 1.64M catalogue rows
        keep = set()
        for f in gsub: keep |= set(np.loadtxt(f, dtype=np.int64, ndmin=1).tolist())
        pool = pool[pool.sid.isin(keep)]; R["gateB_subsample"] = f"first 1.64M LAMOST rows ({len(keep)} ids listed)"
    R["gateB_pool"] = int(len(pool)); R["gateB_pool_with_dr4"] = int(pool.plx4_best.notna().sum()); R["gateB_pool_nss_astro4"] = int(pool.nss_astro4.fillna(False).astype(bool).sum())
    pc = pool[(pool.nss_astro4.fillna(False).astype(bool) | (pool.ratio < 0.92)) & (pool.plx4_best / pool.plx4_best_err >= 10)]
    R["positive_control_n"] = int(len(pc))
    lo = pc[pc.ratio < 0.92]
    R["ratio_lt_0.92"] = dict(n=int(len(lo)), mean_r=float(lo.r.mean()), se=float(lo.r.std() / np.sqrt(max(len(lo), 1))),
                               mean_dfake=float(lo.dfake.mean()), mean_delta=float(lo.delta.mean()), median_r=float(lo.r.median()))
    def clipfit(x, y, k=3.0):
        m = np.ones(len(x), bool)
        for _ in range(10):
            p = np.polyfit(x[m], y[m], 1); res = y - np.polyval(p, x); s = C.mad(res[m]); m2 = np.abs(res) < k * s
            if (m2 == m).all(): break
            m = m2
        return p, m
    z = pc[pc.dfake.abs() < 1].copy()
    x = z.dfake.values; y = z.r.values
    p, m = clipfit(x, y)
    rng = np.random.default_rng(3); bs = []
    for _ in range(500):
        i = rng.integers(0, len(x), len(x)); pb, _ = clipfit(x[i], y[i]); bs.append(pb[0])
    R["gateB_slope"] = dict(slope=float(p[0]), intercept=float(p[1]), err=float(np.std(bs)), n=int(len(x)), n_used=int(m.sum()))
    per = []
    for k, (a, b) in enumerate(C.TR):
        zz = z[z.tr == k]
        if len(zz) >= 20:
            pp, mm = clipfit(zz.dfake.values, zz.r.values); bb = []
            for _ in range(200):
                i = rng.integers(0, len(zz), len(zz)); pb, _ = clipfit(zz.dfake.values[i], zz.r.values[i]); bb.append(pb[0])
            ll = zz[zz.ratio < 0.92]
            per.append(dict(tr=k, range=f"{a}-{b}", n=int(len(zz)), slope=float(pp[0]), err=float(np.std(bb)),
                            n_lt092=int(len(ll)), mean_r_lt092=float(ll.r.mean()) if len(ll) else None, se_lt092=float(ll.r.std() / np.sqrt(len(ll))) if len(ll) > 1 else None))
    R["gateB_per_range"] = per
    # pass criterion
    sl = R["gateB_slope"]; lo_ = R["ratio_lt_0.92"]
    R["gateB_pass"] = bool(sl["slope"] <= -0.4 and abs(sl["slope"]) / sl["err"] >= 5 and lo_["mean_r"] < 0 and abs(lo_["mean_r"]) / lo_["se"] >= 5)
    hi = pc[pc.dfake >= 0.15]
    R["dfake_ge_0.15"] = dict(n=int(len(hi)), mean_r=float(hi.r.mean()), se=float(hi.r.std() / np.sqrt(max(len(hi), 1))), mean_dfake=float(hi.dfake.mean()),
                              mean_delta=float(hi.delta.mean()), median_r=float(hi.r.median()))
    R["gateB_pass_A2"] = bool(sl["slope"] <= -0.4 and abs(sl["slope"]) / sl["err"] >= 5 and R["dfake_ge_0.15"]["mean_r"] < 0
                              and abs(R["dfake_ge_0.15"]["mean_r"]) / R["dfake_ge_0.15"]["se"] >= 5)
    # binned view
    bins = [-1, -0.2, -0.1, -0.03, 0.03, 0.1, 0.2, 0.35, 0.6, 1.0]
    z["bin"] = pd.cut(z.dfake, bins)
    R["gateB_binned"] = [dict(bin=str(k), n=int(len(v)), mean_dfake=float(v.dfake.mean()), median_r=float(v.r.median())) for k, v in z.groupby("bin", observed=True)]
    # DR4 random-control pass fraction
    rc = pd.read_csv(f"{W}/data/{S}/dr4_random_controls.csv")
    rr = q[q.sid.isin(rc.sid)]
    ok = (rr.ruwe4 < 1.25) & ((rr.ratio - 1).abs() < 0.02) & ~rr.nss_astro4.fillna(True).astype(bool)
    ck = rr[rr.nss_checked.fillna(False).astype(bool)]
    tab_frac = float((ck.nss_table4.astype(bool) & ~ck.nss_astro4.astype(bool)).mean()) if len(ck) else 0.0
    R["dr4_random_controls"] = dict(n=int(len(rr)), with_dr4=int(rr.sid.isin(g.sid).sum()), pass_frac_gaia_source=float(ok.sum() / max(rr.sid.isin(g.sid).sum(), 1)),
                                    n_nss_checked=int(len(ck)), frac_nss_table_only=tab_frac, pass_frac=float(ok.sum() / max(len(rr), 1)) * (1 - tab_frac),
                                    ratio_pct=list(map(float, np.nanpercentile(rr.ratio, [1, 5, 16, 50, 84, 95, 99]))),
                                    frac_ruwe4_ge_125=float((rr.ruwe4 >= 1.25).mean()), frac_nss_astro4=float(rr.nss_astro4.fillna(False).astype(bool).mean()),
                                    frac_ratio_off_2pct=float(((rr.ratio - 1).abs() >= 0.02).mean()))
    pc.to_csv(f"{W}/out/{TAG}_gateB_stars.csv", index=False)
    json.dump(R, open(f"{W}/out/{TAG}_stage2.json", "w"), indent=1, default=float)
    print(json.dumps(R, indent=1, default=float))
