"""POST HOC, requested by the lead (rules in CRITERIA.md, 10:36 UTC): CN 3883 and CH 4300 of two widefaint stars against
neighbouring normal-luminosity stars (N, N2, MP) within +-120 K and +-0.15 dex of the assumed parameters.
Inputs: out/meas_lead.jsonl, bluecheck pool (read-only) for LAMOST parameters, out/spectra_resid.csv, out/n2_stars.csv.
Output: out/lead_stars.json, out/lead_stars.csv"""
import json, numpy as np, pandas as pd
W = "."; B = "WORKDIR/agents"
calib = json.load(open(f"{W}/out/calib.json"))
m = pd.DataFrame([json.loads(l) for l in open(f"{W}/out/meas_lead.jsonl")]).drop_duplicates("spec")
p = pd.read_pickle(f"{B}/bluecheck/data/pool.pkl")
CHECK = [673111951850020352]   # post hoc consistency check: the residue star, same method
lead = p[p.spec.isin(m.spec)][["sid", "spec", "teff", "feh", "logg_spec", "snr", "D_colour", "dT_colour"]].merge(m, on="spec")
sp = pd.read_csv(f"{W}/out/spectra_resid.csv")
lead = pd.concat([lead, sp[sp.sid.isin(CHECK)].drop_duplicates("spec")[[c for c in lead.columns if c in sp.columns]]], ignore_index=True)
sp = sp[sp.set.isin(["N", "MP"])]
n2 = pd.read_csv(f"{W}/out/n2_stars.csv")
IXS = ["CN3883", "CH4300", "CN4216", "NaD", "Mgb", "Fe5270", "Fe5335"]   # CN/CH pre-registered; the rest added post hoc as context
RC = ["sid", "set", "teff", "feh", "snr_m"] + IXS + [i + "_e" for i in IXS]
ref = pd.concat([sp[RC], n2.assign(set="N2")[RC]]).dropna(subset=["CN3883", "CH4300"])
def compare(rows, teff, feh, label, dT=120, dF=0.15):
    nb = ref[(ref.teff - teff).abs().le(dT) & (ref.feh - feh).abs().le(dF)]
    res = dict(label=label, teff=float(teff), feh=float(feh), n_neighbours=len(nb), neighbour_sets=nb.set.value_counts().to_dict())
    for ix in IXS:
        nbx = nb.dropna(subset=[ix]); k = calib[ix]["k"]; med = nbx[ix].median(); sd = 1.4826 * (nbx[ix] - med).abs().median()
        w = 1 / (k * rows[ix + "_e"]) ** 2; val = np.average(rows[ix], weights=w); me = w.sum() ** -0.5
        d = val - med; s = float(np.hypot(sd, me))
        # check: local linear fit in Teff and [Fe/H] over the same neighbours, evaluated at the assumed values
        A = np.column_stack([np.ones(len(nbx)), nbx.teff - teff, nbx.feh - feh]); cf, *_ = np.linalg.lstsq(A, nbx[ix].values, rcond=None)
        res[ix] = dict(star=float(val), neighbours_median=float(med), neighbours_sd=float(sd), Delta=float(d), sigma=s, z=float(d / s),
                       Delta_local_linear=float(val - cf[0]), per_spectrum=[round(float(x), 4) for x in rows[ix]])
    res["cn_strong"] = bool(res["CN3883"]["Delta"] >= 0.15 and res["CN3883"]["z"] >= 3)
    return res
out = {}
for sid, g in lead.groupby("sid"):
    T, F = np.average(g.teff, weights=g.snr), np.average(g.feh, weights=g.snr)
    r = [compare(g, T, F, "LAMOST parameters")]
    if g.dT_colour.mean() > 150: r.append(compare(g, T - g.dT_colour.mean(), F, "colour Teff (LAMOST Teff - dT_colour)"))
    out[str(sid)] = dict(spectra=g[["spec", "teff", "feh", "logg_spec", "snr", "snrg", "D_colour", "dT_colour", "rv"]].round(3).to_dict("records"), comparisons=r)
json.dump(out, open(f"{W}/out/lead_stars.json", "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
