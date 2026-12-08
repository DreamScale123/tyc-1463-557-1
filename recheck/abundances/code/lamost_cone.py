"""LAMOST VO cone search for the five stars, DR10 v2.0 and DR11 v1.0 (whatever catalogue the
endpoint serves by default), plus a probe of other endpoint names. Saves raw VOTables in dl/lamost
and a parsed CSV in q/."""
import sys, os, io, time, json
sys.path.insert(0, "recheck/abundances/code")
import net
from astropy.io.votable import parse_single_table
import warnings; warnings.filterwarnings("ignore")

STARS = {"T": (206.4468, 18.2512), "S1": (139.6043, 43.5031), "S2": (18.6927, 37.877),
         "S3": (2.8407, -44.6289), "S4": (21.8701, -24.0633)}
BASE = "recheck/abundances"
eps = sys.argv[1:] or ["dr10/v2.0", "dr11/v1.0"]
rows = []
for ep in eps:
    for s, (ra, de) in STARS.items():
        url = f"https://www.lamost.org/{ep}/voservice/conesearch?ra={ra}&dec={de}&sr=0.0011"
        try:
            b = net.get(url, binary=True, timeout=120)
        except Exception as e:
            print(ep, s, "FAIL", e); continue
        try:
            t = parse_single_table(io.BytesIO(b)).to_table(use_names_over_ids=True)
        except Exception as e:
            print(ep, s, "parse fail", e, b[:300]); continue
        print(ep, s, len(t), "rows")
        for r in t:
            d = {"ep": ep, "star": s}
            for c in t.colnames:
                v = r[c]
                try:
                    v = v.item()
                except Exception:
                    pass
                if isinstance(v, bytes):
                    v = v.decode()
                d[c] = v
            rows.append(d)
        time.sleep(1)
import pandas as pd
df = pd.DataFrame(rows)
tag = "_".join(e.replace("/", "") for e in eps)
df.to_csv(f"{BASE}/q/lamost_cone_{tag}.csv", index=False)
print(df.columns.tolist())
cols = [c for c in ["ep", "star", "obsid", "obsdate", "lmjd", "class", "subclass", "snrg", "snrr", "teff", "teff_err", "logg", "logg_err", "feh", "feh_err", "rv", "gaia_source_id", "fibermask"] if c in df.columns]
print(df[cols].to_string())
