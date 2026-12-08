"""Part B: S1 DR4 vbroad (9.30) percentile among DR4 stars of similar colour/G_RVS with normal luminosity."""
import sys, io, json
sys.path.insert(0, "recheck/abundances/code")
import net
import numpy as np, pandas as pd
B = "recheck/abundances"
a, b, c = 0.7081522715232534, 4.769653108390093, -0.5870017977890266
q = ("select source_id, bp_rp, phot_g_mean_mag, parallax, grvs_mag, vbroad, vbroad_nb_transits from gaiadr4.gaia_source "
     "where vbroad is not null and bp_rp between 0.738 and 0.798 and grvs_mag between 10.08 and 11.08 "
     "and parallax > 2 and parallax_over_error > 10 and ruwe < 1.4")
r = net.S.post("https://gea.esac.esa.int/tap-server/tap/sync", data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, timeout=900)
print(r.status_code, r.text[:300] if r.status_code != 200 else "")
r.raise_for_status()
ctl = pd.read_csv(io.StringIO(r.text))
ctl["MG"] = ctl.phot_g_mean_mag + 5 * np.log10(ctl.parallax) - 10
ctl["dMG"] = ctl.MG - (a + b * ctl.bp_rp + c * (-0.2))
out = {}
for lab, d in [("dr4 all", ctl), ("dr4 normal |dMG|<0.3", ctl[np.abs(ctl.dMG) < 0.3])]:
    x = d.vbroad.values
    out[lab] = dict(n=int(len(x)), median=float(np.median(x)), p16=float(np.percentile(x, 16)), p84=float(np.percentile(x, 84)), pct_S1=float(100 * np.mean(x < 9.30408)))
    print(lab, out[lab])
json.dump(out, open(f"{B}/q/partB_vbroad_dr4.json", "w"), indent=1)
