import pandas as pd, io
def vzread(f):
    L = [l for l in open(f, encoding='utf8', errors='ignore').read().splitlines() if not l.startswith('#') and l.strip()]
    if len(L) < 3: return pd.DataFrame()
    hdr = L[0].split('\t'); rows = [l.split('\t') for l in L[3:]]
    df = pd.DataFrame(rows, columns=hdr[:len(rows[0])] if rows else hdr)
    for c in df.columns:
        if c in ('GaiaDR3', 'Source', 'source_id', 'GaiaEDR3', 'GaiaDR2'):
            s = df[c].str.strip(); df[c] = pd.array([int(x) if x.isdigit() else pd.NA for x in s], dtype='Int64'); continue
        try: df[c] = pd.to_numeric(df[c].str.strip())
        except Exception: df[c] = df[c].str.strip()
    return df
