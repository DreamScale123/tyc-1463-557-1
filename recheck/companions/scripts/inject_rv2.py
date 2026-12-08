"""Second-epoch RV test for the SAME injected orbits as inject.py (same seeds): unit-K velocity at the
second epoch minus the mean over the Gaia RVS epochs. S1: SDSS-V/APOGEE MJD 60013; S2: LAMOST MRS 2020-10-29."""
import sys, json, numpy as np
sys.path.insert(0, "recheck/companions/scripts")
from inject import PGRID, NOR, orient, rvshape
D = "recheck/companions/"
MJD_REF = 57936.375  # J2017.5
EP = {"S1": (60013 + 0.3 - MJD_REF) / 365.25, "S2": (59151 + 0.6 - MJD_REF) / 365.25}
for nm, t2 in EP.items():
    rvt = np.array(json.load(open(D + "out/rvs_times.json"))[nm]["tau_valid"])
    for e in [0.0, 0.3, 0.6, 0.9]:
        out = np.zeros((len(PGRID), NOR))
        for ip, P in enumerate(PGRID):
            seed = (ip * 1000003 + int(e * 10) * 7919 + sum(map(ord, nm)) * 104729) % (2 ** 32)
            cosi, Om, om, M0 = orient(seed, NOR)
            u = rvshape(np.append(rvt, t2), P, e, cosi, om, M0)
            out[ip] = u[:, -1] - u[:, :-1].mean(1)
        np.save(D + f"out/rv2_{nm}_e{e:.1f}.npy", out)
    print(nm, "t2 =", round(t2 + 2017.5, 3))
