"""Stream the LAMOST DR10 v2.0 LRS AFGK catalogue (CSV on stdin, possibly a truncated partial download) and keep FGK dwarf/subgiant-like spectra
with S/N >= 30, a Gaia id and |b| >= 10 deg. usage: zcat file | python3 -I filter_lamost.py <part tag>
Writes data/lamost/lamost_sel_<tag>.csv and Gaia id chunks data/gaia/la_ids_<tag>NNN.txt (20k each), skipping ids already listed in earlier chunks."""
import sys, glob, io, numpy as np, pandas as pd
from astropy.coordinates import SkyCoord
import astropy.units as u
W = "gravity_census"
tag = sys.argv[1]
use = ["obsid", "uid", "obsdate", "mjd", "planid", "spid", "fiberid", "snrg", "snri", "class", "subclass", "gaia_source_id", "gaia_g_mean_mag", "offsets",
       "ra", "dec", "teff", "teff_err", "logg", "logg_err", "feh", "feh_err", "rv", "rv_err", "alpha_m", "alpha_m_err"]
hdr = sys.stdin.readline()
cols = hdr.strip().split(",")
out = []; n = 0; buf = []
NAMED_IDS = [1247688175582546688, 817780125554614912, 369906845803082880, 4991372058087030144, 5040370900425205760]
def proc(lines):
    ch = pd.read_csv(io.StringIO(hdr + "".join(lines)), usecols=use, low_memory=False)
    m = ch.teff.between(3900, 6600) & (ch.logg >= 3.2) & (ch.snrg >= 30) & (ch.gaia_source_id > 0) & (ch.feh > -9) & ch.logg.notna()
    nm = ch.gaia_source_id.isin(NAMED_IDS)          # named stars: keep every spectrum, whatever its quality (labelled later)
    ch = ch[m | nm].copy()
    b = SkyCoord(ra=ch.ra.values * u.deg, dec=ch.dec.values * u.deg).galactic.b.deg
    ch["b_deg"] = b
    return ch[(np.abs(b) >= 10) | ch.gaia_source_id.isin(NAMED_IDS)]
for line in sys.stdin:
    if not line.endswith("\n"): break            # truncated last line of a partial download
    if line.count(",") != len(cols) - 1: continue
    buf.append(line); n += 1
    if len(buf) >= 500000:
        out.append(proc(buf)); buf = []; print(n, sum(len(x) for x in out), flush=True)
if buf: out.append(proc(buf))
d = pd.concat(out, ignore_index=True)
d.to_csv(f"{W}/data/lamost/lamost_sel_{tag}.csv", index=False)
have = set()
for fpath in glob.glob(f"{W}/data/gaia/la_ids_*.txt"):
    have |= set(np.loadtxt(fpath, dtype=np.int64, ndmin=1).tolist())
ids = np.sort(d.gaia_source_id.astype(np.int64).unique())
named = [1247688175582546688, 817780125554614912, 369906845803082880, 4991372058087030144, 5040370900425205760]
print("named present in this part:", [x for x in named if x in set(ids.tolist())])
ids = np.array(sorted((set(ids.tolist()) | set(named)) - have), dtype=np.int64)
k = -1
for k, i in enumerate(range(0, len(ids), 20000)):
    np.savetxt(f"{W}/data/gaia/la_ids_{tag}{k:03d}.txt", ids[i:i + 20000], fmt="%d")
print("rows read", n, "kept spectra", len(d), "new Gaia ids", len(ids), "chunks", k + 1)
