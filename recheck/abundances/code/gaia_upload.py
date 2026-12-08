"""Get Gaia DR3 parallax/photometry/RUWE for a list of source_ids via TAP upload (sync), chunked."""
import sys, io, time
sys.path.insert(0, "recheck/abundances/code")
import net
import numpy as np, pandas as pd


def votable_ids(ids):
    rows = "".join(f"<TR><TD>{int(i)}</TD></TR>" for i in ids)
    return ('<?xml version="1.0"?><VOTABLE version="1.3" xmlns="http://www.ivoa.net/xml/VOTable/v1.3">'
            '<RESOURCE><TABLE name="ids"><FIELD name="sid" datatype="long"/><DATA><TABLEDATA>'
            + rows + '</TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>')


def fetch(ids, chunk=20000, cols="g.source_id, g.parallax, g.parallax_error, g.ruwe, g.phot_g_mean_mag, g.bp_rp"):
    ids = np.unique(np.asarray(ids, dtype=np.int64))
    out = []
    for k in range(0, len(ids), chunk):
        part = ids[k:k + chunk]
        q = f"select {cols} from tap_upload.ids as u join gaiadr3.gaia_source as g on g.source_id = u.sid"
        files = {"ids": ("ids.xml", votable_ids(part), "application/x-votable+xml")}
        data = {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q, "UPLOAD": "ids,param:ids"}
        wait = 30
        for attempt in range(6):
            try:
                r = net.S.post("https://gea.esac.esa.int/tap-server/tap/sync", data=data, files=files, timeout=600)
                if r.status_code in (429, 500, 502, 503, 504):
                    raise RuntimeError(f"HTTP {r.status_code}")
                r.raise_for_status()
                out.append(pd.read_csv(io.StringIO(r.text)))
                print("chunk", k, len(part), "->", len(out[-1]), flush=True)
                break
            except Exception as e:
                print("retry", attempt, e, flush=True)
                time.sleep(wait); wait *= 2
        else:
            raise RuntimeError("gaia upload failed")
    return pd.concat(out, ignore_index=True)


if __name__ == "__main__":
    df = fetch([817780125554614912, 1247688175582546688])
    print(df)
