"""RV test inputs, summary-statistics fallback (CRITERIA section 2): chi2_0 from rv_chisq_pvalue."""
import json, numpy as np, pandas as pd
from scipy import stats
NM = {1247688175582546688:'T',817780125554614912:'S1',369906845803082880:'S2',4991372058087030144:'S3',5040370900425205760:'S4'}
d = pd.read_csv("dl/gaia/dr4_all_source_rvs.csv").set_index("source_id")
out = {}
for sid, nm in NM.items():
    r = d.loc[sid]; n = int(r.rv_nb_transits); dof = n - 1
    chi2_0 = float(stats.chi2.isf(r.rv_chisq_pvalue, dof))
    out[nm] = dict(n=n, dof=dof, chi2_0=chi2_0, sigma=float(r.rv_mean_of_errors), pvalue=float(r.rv_chisq_pvalue),
                   chi2_crit=float(stats.chi2.isf(1e-4, dof)), mode="summary")
    print(nm, out[nm])
json.dump(out, open("out/rv_inputs.json", "w"), indent=1)
