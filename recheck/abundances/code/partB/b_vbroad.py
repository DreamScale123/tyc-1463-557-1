"""Part B (non-blind): Gaia vbroad for S1 and T in DR3 and DR4, and S1's DR3 vbroad percentile among
normal-luminosity stars of similar colour and G_RVS (claim A5: 9.3 km/s, 37th percentile)."""
import sys, io, json
sys.path.insert(0, "recheck/abundances/code")
import net
import numpy as np, pandas as pd
B = "recheck/abundances"
out = {}
def tap(q):
    r = net.S.post("https://gea.esac.esa.int/tap-server/tap/sync", data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=900)
    r.raise_for_status(); return pd.read_csv(io.StringIO(r.text))
ids = "817780125554614912,1247688175582546688,369906845803082880,4991372058087030144,5040370900425205760"
try:
    d4 = tap(f"select * from gaiadr4.gaia_source where source_id in ({ids})")
    cols = [c for c in d4.columns if "vbroad" in c or c in ("source_id",)]
    print("DR4 vbroad columns:", cols); print(d4[cols].to_string()); out["dr4"] = d4[cols].to_dict("records")
except Exception as e:
    print("DR4 query failed", repr(e)[:300]); out["dr4_error"] = repr(e)[:300]
# controls (DR3): S1 bp_rp 0.768, grvs 10.58; ridge from ASPCAP pool (MG = a + b*BPRP + c*[Fe/H]) at [Fe/H]=-0.2
a, b, c = 0.7081522715232534, 4.769653108390093, -0.5870017977890266
q = ("select source_id, bp_rp, phot_g_mean_mag, parallax, grvs_mag, vbroad, vbroad_error, vbroad_nb_transits from gaiadr3.gaia_source "
     "where vbroad is not null and bp_rp between 0.738 and 0.798 and grvs_mag between 10.08 and 11.08 "
     "and parallax > 2 and parallax_over_error > 10 and ruwe < 1.4")
ctl = tap(q)
ctl["MG"] = ctl.phot_g_mean_mag + 5 * np.log10(ctl.parallax) - 10
ctl["dMG"] = ctl.MG - (a + b * ctl.bp_rp + c * (-0.2))
norm = ctl[np.abs(ctl.dMG) < 0.3]
S1 = 9.594969
for lab, d in [("all", ctl), ("normal |dMG|<0.3", norm), ("normal, >=15 transits", norm[norm.vbroad_nb_transits >= 15])]:
    x = d.vbroad.values
    r = dict(n=int(len(x)), median=float(np.median(x)), p16=float(np.percentile(x, 16)), p84=float(np.percentile(x, 84)), pct_S1=float(100 * np.mean(x < S1)))
    out[lab] = r; print(lab, r)
json.dump(out, open(f"{B}/q/partB_vbroad.json", "w"), indent=1, default=str)
