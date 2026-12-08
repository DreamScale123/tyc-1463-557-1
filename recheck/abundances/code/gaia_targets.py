"""Gaia DR3 / DR4 rows for the five stars (sync TAP, polite retries)."""
import sys, io, json
sys.path.insert(0, "recheck/abundances/code")
import net
import pandas as pd

BASE = "recheck/abundances"
IDS = {"T": 1247688175582546688, "S1": 817780125554614912, "S2": 369906845803082880,
       "S3": 4991372058087030144, "S4": 5040370900425205760}
idl = ",".join(str(v) for v in IDS.values())
which = sys.argv[1]
if which == "dr3src":
    q = f"select * from gaiadr3.gaia_source where source_id in ({idl})"
elif which == "dr3ap":
    q = f"select * from gaiadr3.astrophysical_parameters where source_id in ({idl})"
elif which == "dr3apsupp":
    q = f"select * from gaiadr3.astrophysical_parameters_supp where source_id in ({idl})"
elif which == "dr4tables":
    q = "select table_name, description from tap_schema.tables where schema_name='gaiadr4'"
elif which.startswith("cols:"):
    q = f"select column_name, unit, description from tap_schema.columns where table_name='{which[5:]}'"
elif which.startswith("dr4:"):
    tab = which[4:]
    q = f"select * from gaiadr4.{tab} where source_id in ({idl})"
elif which.startswith("dr4n:"):
    tab = which[5:]
    q = f"select * from gaiadr4.dr3_neighbourhood where dr3_source_id in ({idl})"
else:
    q = which
txt = net.gaia_sync(q, timeout=300)
fn = f"{BASE}/q/gaia_{which.replace(':','_').replace('.','_')[:60]}.csv"
open(fn, "w").write(txt)
df = pd.read_csv(io.StringIO(txt))
print(len(df), "rows ->", fn)
if len(df) <= 10 and len(df.columns) > 6:
    for _, r in df.iterrows():
        print("----")
        print("; ".join(f"{k}={v}" for k, v in r.items() if str(v) not in ("nan", "", "--")))
else:
    pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 120)
    print(df.to_string())
