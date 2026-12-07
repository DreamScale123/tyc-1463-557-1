"""Build the Gaia DR4 id list for a survey: (a) gate-B pool, (b) target pool (delta >= 0.15, any metal content, any astrometry, colour-sane or not),
(c) random 20k clean single near-solar control dwarfs, (d) named stars. usage: python3 -I dr4_ids.py apogee|lamost"""
import sys, numpy as np, pandas as pd
W = "gravity_census"
S = sys.argv[1]
d = pd.read_csv(f"{W}/data/{S}/{S}_proc.csv", low_memory=False, usecols=lambda c: c in
                ["sid", "qual", "single", "loggL", "ruwe", "nss", "ipd", "delta", "feh", "snr", "r"])
q = d[d.qual]
pool_b = set(q[(q.loggL >= 3.9) & ((q.ruwe >= 1.4) | (q.nss > 0) | (q.ipd > 2))].sid)
pool_t = set(q[q.delta >= 0.15].sid)
ctrl = q[q.single & (q.loggL >= 4.10) & q.feh.ge(-0.3) & q.delta.abs().lt(0.10)].drop_duplicates("sid")
pool_c = set(ctrl.sample(min(20000, len(ctrl)), random_state=2026).sid)
named = {1247688175582546688, 817780125554614912, 369906845803082880, 4991372058087030144, 5040370900425205760}
ids = sorted(pool_b | pool_t | pool_c | named)
pd.DataFrame(dict(sid=sorted(pool_c))).to_csv(f"{W}/data/{S}/dr4_random_controls.csv", index=False)
print(S, "gate-B pool", len(pool_b), "target pool", len(pool_t), "random controls", len(pool_c), "union", len(ids))
pre = S[:2] + "4"
for k, i in enumerate(range(0, len(ids), 20000)):
    np.savetxt(f"{W}/data/gaia/{pre}_ids_{k:02d}.txt", np.array(ids[i:i + 20000], dtype=np.int64), fmt="%d")
print("chunks", k + 1)
