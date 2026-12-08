"""Second-epoch RVs (LAMOST DR9 MRS for S1, S2; SDSS-V DR19 APOGEE for S1) vs Gaia DR4, with own zero-point controls."""
import json, numpy as np, pandas as pd
D = "recheck/companions/"
rob = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))
cat = pd.read_csv(D + "dl/gaia/dr4_all_source_rvs.csv").set_index("source_id")
SID = {"S1": 817780125554614912, "S2": 369906845803082880}
out = {}
for nm in ["S1", "S2"]:
    L = pd.read_csv(D + f"dl/lamost/region_{nm}.csv")
    L = L[(L.snr > 50) & (L.gp_id > 1e15)]
    Lm = L.groupby("gp_id").agg(rv0=("rv_br0", "median"), rv1=("rv_br1", "median"), e0=("rv_br0_err", "median"), n=("rv_br0", "size")).reset_index()
    G = pd.read_csv(D + f"dl/lamost/gaiadr4_{nm}.csv")
    m = Lm.merge(G, left_on="gp_id", right_on="source_id")
    sel = m[(m.bp_rp.between(0.65, 1.0)) & (m.phot_g_mean_mag.between(10, 13.5)) & (m.ruwe < 1.4) &
            ((m.rv_renormalised_gof < 4) | m.rv_renormalised_gof.isna())]
    d0 = sel.rv0 - sel.radial_velocity; d1 = sel.rv1 - sel.radial_velocity
    zp0, s0 = float(np.median(d0)), float(rob(d0)); zp1, s1 = float(np.median(d1)), float(rob(d1))
    # target
    t = pd.read_csv(D + f"dl/lamost/mrs9_{nm}.csv")
    t = t[(t.coadd == 1) & (t.band == "B") & (t.rv_br_flag == 0)]
    g = cat.loc[SID[nm]]
    vg, eg = float(g.radial_velocity_single), float(g.radial_velocity_single_error)
    rec = dict(n_ctrl=int(len(sel)), zp_br0=zp0, scat_br0=s0, zp_br1=zp1, scat_br1=s1, gaia_rv=vg, gaia_err=eg, epochs=[])
    for _, r in t.iterrows():
        dv = r.rv_br0 - zp0 - vg
        sig = np.sqrt(max(s0 ** 2, r.rv_br0_err ** 2 + eg ** 2) + (s0 / np.sqrt(len(sel))) ** 2)
        rec["epochs"].append(dict(date=r.obsdate, rv_br0=float(r.rv_br0), err=float(r.rv_br0_err), dv_corr=float(dv), sigma=float(sig), z=float(dv / sig),
                                  dv_br1=float(r.rv_br1 - zp1 - vg)))
    out[nm + "_LAMOST"] = rec
    print(nm, f"LAMOST ctrl n={len(sel)}: zp(br0-Gaia)={zp0:+.2f} robust scatter {s0:.2f}; zp(br1)={zp1:+.2f} scatter {s1:.2f}")
    for e in rec["epochs"]:
        print(f"   {e['date']}: rv_br0 {e['rv_br0']:.2f}+-{e['err']:.2f}  minus zp minus Gaia({vg:.2f}+-{eg:.2f}) = {e['dv_corr']:+.2f} km/s, sigma {e['sigma']:.2f}, z={e['z']:+.2f}  (br1 version {e['dv_br1']:+.2f})")
# APOGEE (SDSS-V DR19) for S1
A = pd.read_csv(D + "dl/sdss/apogee_ctrl.csv", skiprows=1)
Am = A.groupby("gaia_dr3_source_id").agg(v=("v_rad", "median"), n=("v_rad", "size"), sd=("v_rad", "std")).reset_index()
G = pd.read_csv(D + "dl/sdss/gaiadr4_apogee_ctrl.csv")
m = Am.merge(G, left_on="gaia_dr3_source_id", right_on="source_id")
sel = m[(m.bp_rp.between(0.65, 1.0)) & (m.phot_g_mean_mag.between(9, 13.5)) & (m.ruwe < 1.4) & ((m.rv_renormalised_gof < 4) | m.rv_renormalised_gof.isna())]
d = sel.v - sel.radial_velocity
zp, s = float(np.median(d)), float(rob(d))
v = pd.read_csv(D + "dl/sdss/apogee_visits.csv", skiprows=1)
g = cat.loc[SID["S1"]]; vg, eg = float(g.radial_velocity_single), float(g.radial_velocity_single_error)
r = v.iloc[0]
dv = r.v_rad - zp - vg; sig = np.sqrt(max(s ** 2, r.e_v_rel ** 2 + eg ** 2) + (s / np.sqrt(len(sel))) ** 2)
out["S1_APOGEE"] = dict(n_ctrl=int(len(sel)), zp=zp, scat=s, mjd=int(r.mjd), v=float(r.v_rad), e=float(r.e_v_rel), dv_corr=float(dv), sigma=float(sig), z=float(dv / sig), gaia_rv=vg)
print(f"S1 APOGEE ctrl n={len(sel)}: zp(APOGEE-GaiaDR4)={zp:+.2f} robust scatter {s:.2f}; S1 MJD {int(r.mjd)} v={r.v_rad:.2f}+-{r.e_v_rel:.2f}: dv_corr={dv:+.2f} sigma {sig:.2f} z={dv/sig:+.2f}")
json.dump(out, open(D + "out/rv_second_epoch.json", "w"), indent=1)
