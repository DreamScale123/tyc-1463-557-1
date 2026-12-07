# The nine TYC-like stars from the metal-free low-velocity list: deficits, local ranks, ecliptic latitudes (exploratory, post hoc)
import numpy as np, pandas as pd, sys, json
from scipy import stats
D = "./census"
exec(open(f"{D}/analyse.py").read().split("# ---- ecliptic test")[0].replace('print(', '(lambda *a, **k: None)('))
P = sys.stdout.write
m = pd.read_csv(f"{D}/lowv_vet.csv", dtype={"source_id": str})
cand = ["1247688175582546688", "817780125554614912", "369906845803082880", "5040370900425205760", "3982809352100554880", "6613514101216190592", "4991372058087030144", "2969791699878023808", "4232043314990924416"]
near = near.copy()
P("near-sample D percentiles by colour (99 / 99.9 / max-5th):\n")
for lo, hi in ((0.65, 0.72), (0.72, 0.78), (0.78, 0.85), (0.85, 0.92), (0.92, 1.0)):
    q = near[(near.bp_rp >= lo) & (near.bp_rp < hi)].D
    P(f"  {lo:.2f}-{hi:.2f}: n {len(q):6d}  99% {np.percentile(q, 99):.2f}  99.9% {np.percentile(q, 99.9):.2f}  5th faintest {np.sort(q.values)[-5]:.2f}\n")
rows = []
for sid in cand:
    r = m[m.source_id == sid].iloc[0]
    MG4 = r.phot_g_mean_mag + 5 * np.log10(r.parallax4 / 100.0)
    ann = r.mh_gspspec_ann4
    def Dat(MG, mh): return float((MG - design(np.array([r.bp_rp - 0.82]), np.array([float(mh)])) @ co)[0])
    Dsol = Dat(MG4, 0.0); Dann = Dat(MG4, ann + 0.25)      # ridge was calibrated on raw GSP-Spec metal content, which runs 0.25 dex above ANN/LAMOST
    q = near[(near.bp_rp >= r.bp_rp - 0.04) & (near.bp_rp < r.bp_rp + 0.04)].D
    rows.append(dict(source_id=sid, ra=round(r.ra, 4), dec=round(r.dec, 4), G=round(r.phot_g_mean_mag, 2), bp_rp=round(r.bp_rp, 3), dist=round(1000 / r.parallax4, 1), MG4=round(MG4, 2), mh_ann=round(ann, 2),
                     D_solar=round(Dsol, 2), D_ann=round(Dann, 2), pct_light=round(100 * 10 ** (-0.4 * Dann)), n_bin=len(q), n_fainter=int((q >= Dann).sum()), vtan=round(r.vtan, 1), rv=round(r.radial_velocity4, 1),
                     ecl_lat=round(r.ecl_lat, 1), ruwe4=round(r.ruwe4, 2), logg_ann=round(r.get("logg_gspspec_ann4", np.nan), 2) if "logg_gspspec_ann4" in m.columns else None, logg_cal=round(r.logg_gspspec_calib4, 2)))
t = pd.DataFrame(rows); pd.set_option("display.width", 300)
P(t.to_string(index=False) + "\n"); t.to_csv(f"{D}/candidates9.csv", index=False)
# ecliptic latitudes
c = d[d.clean & (d.vtan < 60)]
for lo, hi in ((25, 30), (26, 28)):
    p0 = float(((c.ecl_lat.abs() >= lo) & (c.ecl_lat.abs() < hi)).mean()); new = t[~t.source_id.isin(cand[:3])]
    k = int(((new.ecl_lat.abs() >= lo) & (new.ecl_lat.abs() < hi)).sum())
    P(f"band {lo}-{hi}: parent share {p0:.4f}; new candidates {k} of {len(new)}; P(>=k) = {stats.binom.sf(k - 1, len(new), p0):.3f}\n")
P(f"clean stars {int(d.clean.sum())}, clean with vtan<60 {len(c)}; candidates 9 -> rate {9 / len(c) * 1e4:.2f} per 10^4 ; LAMOST 3 / 18579 = {3 / 18579 * 1e4:.2f} per 10^4\n")
# Poisson intervals
for n, N in ((9, len(c)), (3, 18579)):
    lo = stats.chi2.ppf(0.025, 2 * n) / 2; hi = stats.chi2.ppf(0.975, 2 * (n + 1)) / 2
    P(f"  {n} of {N}: 95% interval {lo / N * 1e4:.2f} - {hi / N * 1e4:.2f} per 10^4\n")
