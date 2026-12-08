"""Part B (non-blind) supplementary: (1) replicate the first pass's ASPCAP control definition
(Teff 5600-5900, logg 4.1-4.6, [M/H] -0.35..0, S/N>80, not flag_bad, same telescope; no luminosity cut),
(2) my own criteria restricted to apo25m / to SDSS-V (release sdss5) spectra only, to test telescope/release mixing."""
import sys, json
sys.path.insert(0, "recheck/abundances/code")
import numpy as np, pandas as pd
from ctl import absmag, ridge_fit2, add_dmg, select2, compare
B = "recheck/abundances"
SID = 817780125554614912
pool = pd.read_csv(f"{B}/q/ctl_aspcap_pool.csv", skiprows=1)
for c in pool.columns:
    if pool[c].dtype == object and c not in ("telescope", "release", "short_grid_name"):
        pool[c] = pd.to_numeric(pool[c], errors="coerce")
pool = pool.replace(-9999, np.nan)
pool["MG"] = absmag(pool.g_mag, pool.plx); pool["BPRP"] = pool.bp_mag - pool.rp_mag
s = pool[pool.gaia_dr3_source_id == SID].iloc[0]
print("S1 telescope/release:", s.telescope, s.release, "snr", s.snr, "m_h_atm", s.m_h_atm)
ctl = pool[pool.gaia_dr3_source_id != SID]
Q = {"[C/Fe]": ("c_h", "c_h_flags"), "[N/Fe]": ("n_h", "n_h_flags"), "[O/Fe]": ("o_h", "o_h_flags"),
     "[Na/Fe]": ("na_h", "na_h_flags"), "[Ce/Fe]": ("ce_h", "ce_h_flags")}
out = {}

def run(label, c, use_flags=True):
    res = {"n_stars": int(c.gaia_dr3_source_id.nunique()), "n_rows": int(len(c))}
    for q, (col, fc) in Q.items():
        cc = c[c[fc] == 0] if use_flags else c
        x = (cc[col] - cc.fe_h).dropna().values
        xs = s[col] - s.fe_h
        res[q] = dict(star=float(xs), n=int(len(x)), median=float(np.median(x)), pct=float(100 * np.mean(x < xs)),
                      n_at_or_above=int(np.sum(x >= xs)))
    out[label] = res
    print(f"== {label}: {res['n_stars']} stars / {res['n_rows']} rows")
    for q in Q:
        r = res[q]; print(f"   {q:8s} star {r['star']:+.3f} median {r['median']:+.3f} pct {r['pct']:6.2f} n>= {r['n_at_or_above']}/{r['n']}")

# (1) first-pass definition, several readings of "same release and telescope"
fp = ctl[(ctl.teff.between(5600, 5900)) & (ctl.logg.between(4.1, 4.6)) & (ctl.m_h_atm.between(-0.35, 0)) & (ctl.snr > 80)
         & ((ctl.flag_bad == 0) | (ctl.flag_bad == False))]
run("firstpass_def_all_telescopes", fp)
run("firstpass_def_apo25m", fp[fp.telescope == "apo25m"])
run("firstpass_def_apo25m_sdss5", fp[(fp.telescope == "apo25m") & (fp.release == "sdss5")])
run("firstpass_def_apo25m_no_elementflags", fp[fp.telescope == "apo25m"], use_flags=False)
# (2) my criteria, restricted subsets
ctl1 = ctl.sort_values("snr", ascending=False).drop_duplicates("gaia_dr3_source_id")
q0 = ctl1.dropna(subset=["MG", "BPRP", "fe_h"])
coef = ridge_fit2(q0.BPRP.values, q0.fe_h.values, q0.MG.values)
ctl1 = add_dmg(ctl1, coef, fcol="fe_h")
for lab, m in [("mycrit_apo25m", ctl1.telescope == "apo25m"), ("mycrit_sdss5_only", ctl1.release == "sdss5")]:
    sub, win = select2(ctl1[m], s, "teff", "fe_h", "snr")
    good = sub[((sub.flag_bad == 0) | (sub.flag_bad == False)) & (np.abs(sub.dMG) < 0.3)]
    run(lab + f" (win {win})", good)
json.dump(out, open(f"{B}/q/partB_aspcap_firstpassdef.json", "w"), indent=1)
