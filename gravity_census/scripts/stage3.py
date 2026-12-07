"""Stage 3 (per survey): star-level aggregation, target selection, cleanliness, classification, population test, named stars.
usage: python3 -I stage3.py apogee|lamost [--gcol logg_cal]
Needs: data/<S>/<TAG>_proc.csv, out/<TAG>_stage1.json, out/<TAG>_stage2.json, DR4 chunks, data/gaia/<pre>_nb.csv (neighbours; if missing, writes the id list and stops)."""
import sys, os, json, numpy as np, pandas as pd
from scipy.stats import norm
W = "gravity_census"
sys.path.insert(0, f"{W}/scripts")
import census as C
from stage2 import load_dr4
S = sys.argv[1]; GCOL = sys.argv[sys.argv.index("--gcol") + 1] if "--gcol" in sys.argv else "logg_spec"
TAG = S + ("" if GCOL == "logg_spec" else "_" + GCOL)
NAMED = {1247688175582546688: "T", 817780125554614912: "S1", 369906845803082880: "S2", 4991372058087030144: "N1", 5040370900425205760: "N2"}
R1 = json.load(open(f"{W}/out/{TAG}_stage1.json")); R2 = json.load(open(f"{W}/out/{TAG}_stage2.json"))
sA = {g["tr"]: g["s"] for g in R1["gate_a"]}
powered = {k for k, v in sA.items() if v is not None and np.isfinite(v) and v >= 0.4}
bB = R2["gateB_slope"]["slope"]
sig = {(int(r["sc"]), int(r["tr"])): r["sig"] for r in R1["sigma_r"]}
rs = {(int(r["sc"]), int(r["tr"])): r for r in R1.get("repeat_split", [])}

d = pd.read_csv(f"{W}/data/{S}/{TAG}_proc.csv", low_memory=False)
d["sig"] = [sig.get((int(a), int(b)), np.nan) for a, b in zip(d.sc, d.tr)]
def srand(a, b):
    x = rs.get((int(a), int(b)))
    return x["sig_rand"] if x else np.nan
def ssys(a, b):
    x = rs.get((int(a), int(b)))
    if x: return x["sig_sys"]
    v = [y["sig_sys"] for (s_, t_), y in rs.items() if t_ == int(b)]
    return float(np.median(v)) if v else 0.0
if S == "lamost":
    d["srand"] = [srand(a, b) for a, b in zip(d.sc, d.tr)]
    d["srand"] = d.srand.fillna(d.sig)
    d["ssys"] = [ssys(a, b) for a, b in zip(d.sc, d.tr)]
else:
    d["srand"] = d.sig; d["ssys"] = 0.0
# ---------- star level ----------
u = d[d.r.notna() & d.sig.notna() & (d.qual | d.sid.isin(NAMED))].copy()
u["w"] = 1 / u.srand**2
u = u.sort_values("snr", ascending=False)
# vectorized aggregation (same definitions as the original per-group function, kept in stage3_v1_apply.py)
u["wr"] = u.w * u.r
gb = u.groupby("sid", sort=False)
st = gb.agg(n_spec=("r", "size"), Wsum=("w", "sum"), WRsum=("wr", "sum"), ssys=("ssys", "first"), snr=("snr", "max"), sc=("sc", "first"),
            tr=("tr", "first"), qual=("qual", "any"), single=("single", "first"))
st["r"] = st.WRsum / st.Wsum; st["sig_star"] = np.sqrt(st.ssys**2 + 1 / st.Wsum)
st = st.join(gb[["delta", "feh", "teff", "logg_spec", "loggL", "D_colour", "dT_colour"]].median())
if "rv_s" in u:
    st["rv_s"] = gb.rv_s.median(); st["rv_s_sd"] = gb.rv_s.std(ddof=0).where(st.n_spec > 1)
    st["rv_s_err"] = gb.rv_err.median() if "rv_err" in u else np.nan
st = st.drop(columns=["Wsum", "WRsum", "ssys"]).reset_index()
st["sc"] = st.sc.astype(int); st["tr"] = st.tr.astype(int); st["qual"] = st.qual.astype(bool); st["single"] = st.single.astype(bool)
sub = u[u.sid.isin(set(st.sid[st.delta >= 0.15]) | set(NAMED))]
lists = sub.groupby("sid").agg(r_list=("r", lambda v: ";".join(f"{x:+.3f}" for x in v)), snr_list=("snr", lambda v: ";".join(f"{x:.0f}" for x in v)))
st = st.merge(lists, on="sid", how="left")
first = d.sort_values("snr", ascending=False).drop_duplicates("sid").set_index("sid")
extra = ["ra", "dec", "b", "G", "BP", "RP", "bprp", "ks", "plx", "plx_err", "ruwe", "ipd", "nss", "rv_g", "e_rv_g", "rv_p", "rv_gof", "spec"] + \
        [c for c in ["s_rv", "nvis", "ncomp", "vsini", "logg_cal", "alpha"] if c in d.columns]
st = st.join(first[extra], on="sid")
g = load_dr4(S); st = st.merge(g, on="sid", how="left")
st["ratio"] = st.plx4_best / st.plx
st["sA"] = st.tr.map(sA); st["sAc"] = st.sA.clip(0, 1)
st["P_C"] = -(1 - st.sAc) * st.delta; st["P_LM"] = bB * st.delta
st["mid"] = (st.P_C + st.P_LM) / 2
st["z_C"] = (st.r - st.P_C) / st.sig_star; st["z_LM"] = (st.r - st.P_LM) / st.sig_star
def classify(r, s, pc, plm, mid):
    if r <= mid and r <= pc - 3 * s: return "LM-like"
    if abs(r - pc) <= 2 * s and r >= plm + 2 * s: return "compact"
    return "undecided"
st["cls"] = [classify(*a) for a in zip(st.r, st.sig_star, st.P_C, st.P_LM, st.mid)]
def classify_lit(r, s, dl, sa):
    if r <= -0.5 * dl * sa and r <= -3 * s: return "LM-like"
    if abs(r) <= 2 * s and r >= -dl * sa + 2 * s: return "compact"
    return "undecided"
st["cls_literal"] = [classify_lit(*a) for a in zip(st.r, st.sig_star, st.delta, st.sAc)]
# RV checks
cc = st[st.single & st.rv_g.notna() & st.rv_s.notna() & (st.delta.abs() < 0.1)]
off = float(np.median(cc.rv_s - cc.rv_g)) if len(cc) else 0.0
if S == "lamost":
    scomb = np.sqrt(st.rv_s_err.fillna(5)**2 + st.e_rv_g.fillna(0)**2)
else:
    scomb = np.sqrt(0.3**2 + st.e_rv_g.fillna(0)**2)
st["drv"] = st.rv_s - st.rv_g - off
rv_ok = st.drv.isna() | (st.drv.abs() <= np.maximum(5, 3 * scomb))
rv_ok &= ~((st.rv_p < 0.01) & (st.rv_gof > 4))
if S == "apogee":
    rv_ok &= ~((st.nvis >= 2) & (st.s_rv > 1.0)) & (st.ncomp.fillna(0) <= 1)
else:
    rv_ok &= st.rv_s_sd.isna() | (st.rv_s_sd <= 3 * st.rv_s_err.fillna(5))
st["rv_ok"] = rv_ok
# astrometry
st["astro3_ok"] = (st.ruwe < 1.2) & (st.ipd <= 2) & (st.nss == 0)
st["astro4_ok"] = st.origin_ok.fillna(False).astype(bool) & (st.ruwe4 < 1.25) & ((st.ratio - 1).abs() < 0.02) & ~st.nss_astro4.fillna(True).astype(bool) & ~(st.nss_checked.fillna(False).astype(bool) & st.nss_table4.fillna(False).astype(bool))
# targets
st["sel"] = st.qual & (st.delta >= 0.20) & (st.D_colour >= 0.40) & (st.dT_colour.abs() <= 150) & (st.feh >= -0.40)
nbf = f"{W}/data/gaia/{S[:2]}_nb.csv"
# neighbour and 7-table NSS checks are only needed where they can change the outcome: selected stars that pass every other cleanliness test
st["pre_clean"] = st.astro3_ok & st.origin_ok.fillna(False).astype(bool) & (st.ruwe4 < 1.25) & ((st.ratio - 1).abs() < 0.02) & ~st.nss_astro4.fillna(True).astype(bool) & st.rv_ok
cand = st[st.sel & st.pre_clean].copy()
cand["prio"] = cand.cls.map({"LM-like": 0, "undecided": 1, "compact": 2}) * 2 + (cand.feh < -0.30)   # A3 order: LM-like, undecided, compact; primary tier first
cand = cand.sort_values(["prio", "delta"], ascending=[True, False])
need = cand[["sid", "ra", "dec"]]
ALLOW_NB_MISSING = "--allow-missing-nb" in sys.argv
missing_nss = cand[~cand.nss_checked.fillna(False).astype(bool)]
if not os.path.exists(nbf) or len(missing_nss):
    need.to_csv(f"{W}/data/gaia/{S[:2]}_nb_ids.txt", sep=" ", header=False, index=False, float_format="%.8f")
    ids = np.array(sorted(set(cand.sid.astype(np.int64)) | set(NAMED)), dtype=np.int64)
    np.savetxt(f"{W}/data/gaia/{S[:2]}4t_ids_00.txt", ids, fmt="%d")
    print("selected:", int(st.sel.sum()), "pre-clean candidates:", len(cand), "- neighbour list and NSS/RVS id list written; run those queries, then rerun"); sys.exit(0)
nb = pd.read_csv(nbf)
nb = nb.merge(st[["sid", "G"]], on="sid", how="left")
bad = set(nb[(nb.sep <= 2.0) & (nb.phot_g_mean_mag < nb.G + 5)].sid)
checked_nb = set(nb.sid)   # neighbours.py writes one self row per queried target
if not set(need.sid) <= checked_nb and not ALLOW_NB_MISSING:
    need[~need.sid.isin(checked_nb)].to_csv(f"{W}/data/gaia/{S[:2]}_nb_ids_more.txt", sep=" ", header=False, index=False, float_format="%.8f")
    print("neighbour check missing for", int((~need.sid.isin(checked_nb)).sum()), "candidates: list written to", f"{S[:2]}_nb_ids_more.txt"); sys.exit(0)
st["nb_ok"] = pd.Series(np.where(st.sid.isin(checked_nb), ~st.sid.isin(bad), np.nan), index=st.index, dtype=object)
st["clean"] = st.astro3_ok & st.astro4_ok & (st.nb_ok == True) & st.rv_ok
st["nb_unchecked"] = st.sel & st.pre_clean & ~st.sid.isin(checked_nb)
st["powered"] = st.tr.isin(powered)
st.to_csv(f"{W}/out/{TAG}_stars.csv", index=False)
R = dict(survey=S, gravity_column=GCOL, gateA=R1["gate_a"], powered_ranges=sorted(powered), gateB_slope=bB, rv_offset=off,
         n_star_level=int(len(st)), n_selected_any_astrometry=int(st.sel.sum()))
def summ(x, label):
    if not len(x): return dict(label=label, n=0)
    se = float(np.sqrt((x.sig_star**2).sum()) / len(x))
    return dict(label=label, n=int(len(x)), mean_delta=float(x.delta.mean()), mean_r=float(x.r.mean()), se=se, mean_P_C=float(x.P_C.mean()), mean_P_LM=float(x.P_LM.mean()),
                n_LM=int((x.cls == "LM-like").sum()), n_compact=int((x.cls == "compact").sum()), n_undecided=int((x.cls == "undecided").sum()),
                n_LM_literal=int((x.cls_literal == "LM-like").sum()), n_compact_literal=int((x.cls_literal == "compact").sum()))
groups = {}
for tier, fmin in (("primary", -0.30), ("looser", -0.40)):
    base = st[st.sel & (st.feh >= fmin)]
    groups[f"{tier}_clean_powered"] = summ(base[base.clean & base.powered], f"{tier} clean powered")
    groups[f"{tier}_clean_unpowered"] = summ(base[base.clean & ~base.powered], f"{tier} clean, Teff range without power")
    groups[f"{tier}_preclean_powered"] = summ(base[base.pre_clean & base.powered], f"{tier} pre-clean powered (all tests but neighbours)")
    groups[f"{tier}_preclean_nb_unchecked"] = summ(base[base.nb_unchecked & base.powered], f"{tier} pre-clean powered, neighbour check not done")
    groups[f"{tier}_dr3clean_dr4fail"] = summ(base[base.astro3_ok & ~base.astro4_ok & base.powered], f"{tier} DR3-clean but DR4 fails")
    groups[f"{tier}_wrongdist"] = summ(base[(base.nss_astro4.fillna(False).astype(bool) | (base.ratio < 0.95) | (base.ruwe > 1.4)) & base.powered], f"{tier} wrong-distance group")
for k, v in groups.items():
    if v.get("n", 0):
        pc, plm, m, se = v["mean_P_C"], v["mean_P_LM"], v["mean_r"], v["se"]
        v["verdict"] = ("supports missing light" if (m < pc - 3 * se and abs(m - plm) < abs(m - pc)) else
                        "supports compact" if (m > plm + 3 * se and abs(m - pc) < abs(m - plm)) else "undecided")
R["groups"] = groups
P = st[st.sel & (st.feh >= -0.30) & st.clean & st.powered]
R["multiple_testing"] = dict(N=int(len(P)), f3=R1["f3_controls"], expected_noise_flags=float(len(P) * R1["f3_controls"]), gaussian=float(len(P) * 0.00135))
# pure-noise selection: expected number of clean near-solar dwarfs pushed to delta >= 0.20 by measurement error alone
from scipy.stats import norm as _n
kT = 0.00034 if S == "apogee" else 0.00053
pool = st[st.qual & st.astro3_ok & (st.feh >= -0.30) & st.powered & (st.dT_colour.abs() <= 150)].copy()
et = d.drop_duplicates("sid").set_index("sid").e_teff if "e_teff" in d else None
pool["e_teff"] = pool.sid.map(et).fillna(100) if et is not None else 100.0
smag = 0.02
pool["sig_delta"] = np.sqrt((0.8686 * pool.plx_err / pool.plx)**2 + (0.4 * smag)**2 + (kT * pool.e_teff)**2)
R["noise_selection"] = dict(N_pool=int(len(pool)), median_sig_delta=float(pool.sig_delta.median()),
                            expected_pure_noise_delta_ge_020=float(_n.sf(0.20 / pool.sig_delta).sum()),
                            expected_pure_noise_delta_ge_015=float(_n.sf(0.15 / pool.sig_delta).sum()))
cols = ["sid", "ra", "dec", "G", "bprp", "teff", "feh", "snr", "n_spec", "delta", "D_colour", "dT_colour", "logg_spec", "loggL", "r", "sig_star", "P_C", "P_LM",
        "z_C", "z_LM", "cls", "cls_literal", "ruwe", "ruwe4", "ratio", "nss_astro4", "nss_table4", "drv", "rv_ok", "nb_ok", "mh_gspspec_ann", "logg_gspspec_ann", "r_list"]
cols = [c for c in cols if c in st.columns]
R["n_sel_without_dr4"] = int((st.sel & st.ruwe4.isna() & st.plx4_best.isna()).sum())
R["clean_targets"] = st[st.sel & st.clean].sort_values("delta", ascending=False)[cols + ["powered"]].to_dict("records")
R["named"] = []
for sid, nm in NAMED.items():
    x = st[st.sid == sid]
    if len(x):
        rec = x[cols + ["qual", "sel", "clean", "powered", "snr_list"]].iloc[0].to_dict(); rec["name"] = nm
        sp = d[d.sid == sid][["spec", "snr", "teff", "logg_spec", "feh", "loggL", "r", "delta", "sig", "qual"]]
        rec["spectra"] = sp.to_dict("records"); R["named"].append(rec)
json.dump(R, open(f"{W}/out/{TAG}_stage3.json", "w"), indent=1, default=lambda o: None if (isinstance(o, float) and not np.isfinite(o)) else (o.item() if hasattr(o, "item") else str(o)))
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
print(json.dumps({k: R[k] for k in ("powered_ranges", "gateB_slope", "rv_offset", "n_star_level", "n_selected_any_astrometry", "multiple_testing")}, default=str))
for k, v in groups.items(): print(k, v)
print(st[st.sel & st.clean][cols[:24]].sort_values("delta", ascending=False).round(3).to_string(index=False))
for rec in R["named"]: print(rec["name"], {k: rec[k] for k in ("r", "sig_star", "delta", "P_C", "P_LM", "cls", "qual", "sel", "clean")})
