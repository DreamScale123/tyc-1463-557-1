"""Stage 1 (+ Stage 2 comparison) sample selection. Written before any new spectrum was downloaded or measured.
Reads bluecheck/data/pool.pkl (read-only). Writes data/sample.csv (one row per spectrum to measure) and data/obsids_todo.txt."""
import pandas as pd, numpy as np, os
B = "WORKDIR/agents"
p = pd.read_pickle(f"{B}/bluecheck/data/pool.pkl")
rng = np.random.default_rng(20261208)
p["clean_row"] = p.qual & p.single & (p.feh > -0.4) & (p.dT_colour.abs() < 150)
c = p[p.clean_row].copy()
# star-level luminosity offset: median D_colour over the star's clean spectra
Dstar = c.groupby("sid").D_colour.median().rename("D_star")
c = c.join(Dstar, on="sid")
best = c.sort_values("snr", ascending=False).drop_duplicates("sid")    # highest-S/N clean spectrum per star
rows = []
def add(df, tag):
    d = df.copy(); d["set"] = tag; rows.append(d)
# F: too faint, every clean spectrum of every clean star with median D in [0.75, 3)
F_ids = set(best[(best.D_star >= 0.75) & (best.D_star < 3)].sid)
add(c[c.sid.isin(F_ids)], "F")
# A: every clean star with ANY clean spectrum in [0.65, 0.75), not in F; all its clean spectra
A_ids = set(c[(c.D_colour >= 0.65) & (c.D_colour < 0.75)].sid) - F_ids
add(c[c.sid.isin(A_ids)], "A")
# B, Cc: random stars (by median D), highest-S/N spectrum
excl = F_ids | A_ids
bB = best[(best.D_star >= 0.55) & (best.D_star < 0.65) & ~best.sid.isin(excl)]
add(bB.sample(400, random_state=rng.integers(1e9)), "B")
bC = best[(best.D_star >= 0.45) & (best.D_star < 0.55) & ~best.sid.isin(excl)]
add(bC.sample(300, random_state=rng.integers(1e9)), "Cc")
# N: 2,500 normal-luminosity (|D_star| < 0.3) stars matched to the too-faint stars (F + A) in Teff, [Fe/H], S/N
tf = best[best.sid.isin(F_ids | A_ids)]
nrm = best[best.D_star.abs() < 0.3].copy()
chosen = set(); picks = []
order = np.arange(2500) % len(tf); rng.shuffle(order)
for k in order:
    t = tf.iloc[k]
    for tol in [(100, 0.10, 1.25), (150, 0.15, 1.5), (250, 0.25, 2.0)]:
        m = ((nrm.teff - t.teff).abs() <= tol[0]) & ((nrm.feh - t.feh).abs() <= tol[1]) & (nrm.snr >= t.snr / tol[2]) & (nrm.snr <= t.snr * tol[2])
        cand = nrm[m & ~nrm.sid.isin(chosen)]
        if len(cand): break
    if len(cand) == 0: continue
    r = cand.sample(1, random_state=rng.integers(1e9)); chosen.add(int(r.sid.iloc[0])); picks.append(r)
add(pd.concat(picks), "N")
# U: unclean near-solar too-faint stars: [Fe/H] > -0.4, D >= 0.75 (row level), no clean spectrum, S/N > 50; random 150 stars, best spectrum
u = p[(p.feh > -0.4) & (p.D_colour >= 0.75) & (p.snr > 50) & ~p.sid.isin(set(c.sid))].sort_values("snr", ascending=False).drop_duplicates("sid")
uu = u.sample(150, random_state=rng.integers(1e9)).copy(); uu["D_star"] = uu.D_colour
add(uu, "U")
# MP: metal-poor normal-luminosity comparison (Stage 2): qual, single, -0.8 < [Fe/H] <= -0.45, |dT| < 150, |D| < 0.3, S/N > 50
mp = p[p.qual & p.single & (p.feh <= -0.45) & (p.dT_colour.abs() < 150) & (p.D_colour.abs() < 0.3) & (p.snr > 50)]
mp = mp.sort_values("snr", ascending=False).drop_duplicates("sid").sample(200, random_state=rng.integers(1e9)).copy(); mp["D_star"] = mp.D_colour
add(mp, "MP")
s = pd.concat(rows)
cols = ["set", "sid", "spec", "mjd", "teff", "logg_spec", "feh", "alpha", "snr", "plx", "plx_err", "G", "BP", "RP", "ruwe", "nss", "dup", "excess",
        "b", "ra", "dec", "qual", "single", "D_colour", "D_star", "dT_colour", "planid", "spid"]
s[cols].to_csv("data/sample.csv", index=False)
print(s.groupby("set").agg(spectra=("spec", "size"), stars=("sid", "nunique")))
on = set()
for d in (f"{B}/bluecheck/data/raw/lrs", f"{B}/_lead/bluehand/raw"):
    on |= set(int(f.split(".")[0]) for f in os.listdir(d) if f.endswith(".fits.gz"))
todo = sorted(set(int(x) for x in s.spec) - on)
print("unique spectra", s.spec.nunique(), "already on disk", s.spec.nunique() - len(todo), "to fetch", len(todo))
# fetch order: small sets first so partial downloads are still useful
pri = {"F": 0, "A": 1, "U": 2, "B": 3, "Cc": 4, "MP": 5, "N": 6}
s["pri"] = s.set.map(pri)
o = s[s.spec.isin(todo)].sort_values("pri").drop_duplicates("spec")
# interleave N with the rest is not needed; N last but in random order
open("data/obsids_todo.txt", "w").write("\n".join(str(int(x)) for x in o.spec) + "\n")
