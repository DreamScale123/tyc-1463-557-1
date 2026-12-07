"""Id lists for the separate DR4 NSS-table jobs (Amendment A1).
usage: python3 -I nss_lists.py <survey> <tag>
 - <pfx>4n_ids_<tag>NN.txt: ids whose DR4 astrometry_origin is an astrometric NSS solution (parallax lives in that NSS table), not yet listed (6000 per chunk)
 - <pfx>4c_ids_00.txt: random 5,000 of the 20,000 DR4 random controls (same seed as used for APOGEE), if not already written"""
import sys, glob, os, numpy as np, pandas as pd
W = "gravity_census"
S, tag = sys.argv[1], sys.argv[2]; pfx = S[:2]
g = pd.concat([pd.read_csv(f, usecols=["source_id", "astrometry_origin"]) for f in sorted(glob.glob(f"{W}/data/gaia/{pfx}4s_dr4_*.csv"))])
ids = set(g[g.astrometry_origin.isin(["nss_two_body_orbit", "nss_acceleration_astro", "nss_multiple_orbits"])].source_id.astype(np.int64))
have = set()
for f in glob.glob(f"{W}/data/gaia/{pfx}4n_ids_*.txt"):
    have |= set(np.loadtxt(f, dtype=np.int64, ndmin=1).tolist())
new = np.array(sorted(ids - have), dtype=np.int64)
k = -1
for k, i in enumerate(range(0, len(new), 6000)):
    np.savetxt(f"{W}/data/gaia/{pfx}4n_ids_{tag}{k:02d}.txt", new[i:i + 6000], fmt="%d")
print(S, "NSS-origin ids", len(ids), "new", len(new), "chunks", k + 1)
cf = f"{W}/data/gaia/{pfx}4c_ids_00.txt"
if not os.path.exists(cf):
    rc = pd.read_csv(f"{W}/data/{S}/dr4_random_controls.csv")
    np.savetxt(cf, np.sort(rc.sid.sample(min(5000, len(rc)), random_state=11).values.astype(np.int64)), fmt="%d")
    print("wrote", cf)
