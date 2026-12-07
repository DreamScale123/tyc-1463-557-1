"""Incremental Gaia DR4 id lists (same pools as dr4_ids.py), skipping ids already listed in data/gaia/<pfx>4s_ids_*.txt.
usage: python3 -I dr4_ids_inc.py <survey> <tag> [poolb_only]
poolb_only: gate-B pool only (does not depend on cell medians, so it can be fetched before the full sample is in).
Otherwise: gate-B pool + target pool (delta >= 0.15) + 20k random clean single near-solar controls + named stars (writes dr4_random_controls.csv)."""
import sys, glob, numpy as np, pandas as pd
W = "gravity_census"
S, tag = sys.argv[1], sys.argv[2]; only_b = "poolb_only" in sys.argv
sel_mode = "sel" in sys.argv[3:]
d = pd.read_csv(f"{W}/data/{S}/{S}_proc.csv", low_memory=False, usecols=lambda c: c in
                ["sid", "qual", "single", "loggL", "ruwe", "nss", "ipd", "delta", "feh", "snr", "r", "D_colour", "dT_colour"])
q = d[d.qual]
pool_b = set(q[(q.loggL >= 3.9) & ((q.ruwe >= 1.4) | (q.nss > 0) | (q.ipd > 2))].sid)
ids = set(pool_b)
named = {1247688175582546688, 817780125554614912, 369906845803082880, 4991372058087030144, 5040370900425205760}
if sel_mode:   # Amendment A3: selected stars (spectrum level, as in stage 3 the star-level medians are used; spectrum-level union is a superset in practice) + 5k controls
    ids = set()
    pool_t = set(q[(q.delta >= 0.18) & (q.D_colour >= 0.35) & (q.dT_colour.abs() <= 200) & (q.feh >= -0.50)].sid)   # loose superset of the star-level selection
    ctrl = q[q.single & (q.loggL >= 4.10) & q.feh.ge(-0.3) & q.delta.abs().lt(0.10)].drop_duplicates("sid")
    pool_c = set(ctrl.sample(min(5000, len(ctrl)), random_state=2026).sid)
    pd.DataFrame(dict(sid=sorted(pool_c))).to_csv(f"{W}/data/{S}/dr4_random_controls.csv", index=False)
    ids |= pool_t | pool_c | named
    print(S, "selected (spectrum level)", len(pool_t), "random controls", len(pool_c))
elif not only_b:
    pool_t = set(q[q.delta >= 0.15].sid)
    ctrl = q[q.single & (q.loggL >= 4.10) & q.feh.ge(-0.3) & q.delta.abs().lt(0.10)].drop_duplicates("sid")
    pool_c = set(ctrl.sample(min(20000, len(ctrl)), random_state=2026).sid)
    pd.DataFrame(dict(sid=sorted(pool_c))).to_csv(f"{W}/data/{S}/dr4_random_controls.csv", index=False)
    ids |= pool_t | pool_c | named
    print(S, "target pool", len(pool_t), "random controls", len(pool_c))
pre = S[:2] + "4s"
have = set()
for f in glob.glob(f"{W}/data/gaia/{pre}_ids_*.txt"):
    have |= set(np.loadtxt(f, dtype=np.int64, ndmin=1).tolist())
new = np.array(sorted(ids - have), dtype=np.int64)
print(S, "gate-B pool", len(pool_b), "union", len(ids), "already listed", len(ids & have), "new", len(new))
k = -1
for k, i in enumerate(range(0, len(new), 10000)):
    np.savetxt(f"{W}/data/gaia/{pre}_ids_{tag}{k:02d}.txt", new[i:i + 10000], fmt="%d")
print("chunks", k + 1)
