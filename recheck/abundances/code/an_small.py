"""Smaller control tests for S1: Ba (J/ApJS/278/23, LAMOST MRS DR9), [C/Fe],[Na/Fe] (J/ApJS/266/40, LAMOST DR8 MRS),
A(Li) (J/ApJS/271/58, LAMOST LRS). Same criteria as CRITERIA.md (ridge locus fit on each pool)."""
import sys, json
sys.path.insert(0, "recheck/abundances/code")
import net
from vz_parse import parse
import numpy as np, pandas as pd
from gaia_upload import fetch
from ctl import absmag, compare, ridge_fit2, add_dmg, select2

B = "recheck/abundances"
SID = 817780125554614912


def vz(src, cols, cons):
    p = {"-source": src, "-out": cols, "-out.max": "200000"}; p.update(cons)
    t = parse(net.get("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", params=p, timeout=900))
    df = pd.DataFrame([r for tt in t for r in tt["rows"]])
    for c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    return df


def with_gaia(df, idcol):
    df = df.dropna(subset=[idcol]).copy(); df[idcol] = df[idcol].astype(np.int64)
    g = fetch(df[idcol].unique(), chunk=25000)
    df = df.merge(g, left_on=idcol, right_on="source_id")
    df = df[(df.parallax > 2) & (df.parallax / df.parallax_error > 10) & (df.ruwe < 1.4)].copy()
    df["MG"] = absmag(df.phot_g_mean_mag, df.parallax); df["BPRP"] = df.bp_rp
    return df


out = {}
ONLY = sys.argv[1] if len(sys.argv) > 1 else None
tests = [
    ("SPCANet LAMOST MRS DR7 (J/ApJ/891/23)", "J/ApJ/891/23/catalog", "Gaia,S/N_blue,Teff,logg,[Fe/H],[C/H],[N/H],[O/H],[Mg/H],Qual",
     {"Teff": "5480..5780", "[Fe/H]": "-0.32..0.08"}, "Gaia", "Teff", "[Fe/H]", "S/N_blue", [("[C/Fe]", "CFE"), ("[N/Fe]", "NFE"), ("[O/Fe]", "OFE"), ("[Mg/Fe]", "MGFE"), ("logg", "logg")]),
    ("Ba LAMOST MRS DR9 (J/ApJS/278/23)", "J/ApJS/278/23/table1", "GaiaDR3,Teff,logg,FeH,SN,BaFe", {"Teff": "5674..6074", "FeH": "-0.48..0.12"},
     "GaiaDR3", "Teff", "FeH", "SN", [("[Ba/Fe]", "BaFe")]),
    ("LAMOST DR8 MRS abundances (J/ApJS/266/40)", "J/ApJS/266/40/catalog", "Gaia,SNb,Teff,logg,[Fe/H],[C/Fe],f_[C/Fe],[Na/Fe],f_[Na/Fe],[Mg/Fe],Qual",
     {"Teff": "5600..6000", "[Fe/H]": "-0.40..0.05"}, "Gaia", "Teff", "[Fe/H]", "SNb", [("[C/Fe]", "[C/Fe]"), ("[Na/Fe]", "[Na/Fe]"), ("[Mg/Fe]", "[Mg/Fe]")]),
    ("Li LAMOST LRS (J/ApJS/271/58)", "J/ApJS/271/58/table1", "Gaia,S/N,Teff,logg,[Fe/H],A(Li),Lim,Flag", {"Teff": "5674..6074", "[Fe/H]": "-0.38..0.02"},
     "Gaia", "Teff", "[Fe/H]", "S/N", [("A(Li)", "A(Li)")]),
]
for name, src, cols, cons, idc, tc, fc, sc, qs in tests:
    if ONLY and ONLY not in name:
        continue
    try:
        df = vz(src, cols, cons)
        if "[C/H]" in df.columns:
            df["CFE"] = df["[C/H]"] - df["[Fe/H]"]; df["NFE"] = df["[N/H]"] - df["[Fe/H]"]
            df["OFE"] = df["[O/H]"] - df["[Fe/H]"]; df["MGFE"] = df["[Mg/H]"] - df["[Fe/H]"]
        print(name, "pool rows", len(df), flush=True)
        df = with_gaia(df, idc)
        star = df[df[idc] == SID]
        if len(star) == 0:
            print(name, "star not in pool"); continue
        q0 = df.drop_duplicates(idc).dropna(subset=["MG", "BPRP", fc])
        coef = ridge_fit2(q0.BPRP.values, q0[fc].values, q0.MG.values)
        df = add_dmg(df, coef, fcol=fc)
        star = df[df[idc] == SID]
        res = []
        for _, s in star.iterrows():
            ctl = df[df[idc] != SID].assign(ds=lambda x: np.abs(np.log(x[sc] / s[sc]))).sort_values("ds").drop_duplicates(idc)
            sub, win = select2(ctl, s, tc, fc, sc)
            norm = sub[np.abs(sub.dMG) < 0.3]
            for q, col in qs:
                cc = norm
                if "f_" + col in norm.columns:
                    cc = norm[norm["f_" + col] == 0]
                if col == "A(Li)":
                    cc = norm[norm.Lim == 0] if "Lim" in norm.columns else norm
                r = compare(s[col], np.nan, cc[col].values, qname=q)
                r.update(dict(windows=win, star_flag=(None if "f_" + col not in s else float(s["f_" + col])), star_dMG=float(s.dMG),
                              star_teff=float(s[tc]), star_snr=float(s[sc]), n_norm_all=int(len(norm))))
                if col == "A(Li)":
                    r["star_Lim"] = float(s.get("Lim", np.nan))
                    r["ctl_frac_limits"] = float((norm.Lim == 1).mean()) if "Lim" in norm.columns else None
                res.append(r)
                print(f'  {q:8s} star={r.get("star", np.nan):+.3f} (flag {r["star_flag"]}) med={r.get("median", np.nan):+.3f} [{r.get("p16", np.nan):+.3f},{r.get("p84", np.nan):+.3f}] '
                      f'pct={r.get("pct", np.nan):5.1f} nb={r.get("n_beyond")}/{r["n"]} p={r.get("p_emp", np.nan):.4f} z={r.get("z", np.nan):+.2f} {r["verdict"]} dMG={s.dMG:+.2f} snr={s[sc]}', flush=True)
        out[name] = res
    except Exception as e:
        print(name, "FAILED", repr(e)[:300], flush=True)
        out[name] = {"error": repr(e)[:300]}
json.dump(out, open(f"{B}/q/res_small_S1{'_'+ONLY if ONLY else ''}.json", "w"), indent=1, default=float)
