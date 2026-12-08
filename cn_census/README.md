# First census of the CN band (8 December 2026)

Question: among LAMOST DR10 low-resolution dwarfs with [Fe/H] > −0.4, are the stars that lie far below the main
sequence CN-strong at 3883 Å, and do the CN-strong ones form a class?

Read `RESULTS.md` first. `GATE.md` (prior work and feasibility) and `CRITERIA.md` were written before
measurement; anything decided afterwards is marked post hoc in `RESULTS.md`. In these files "the lead" is the
person directing the project and "bluecheck" and "bluehand" are two smaller earlier looks at the same band.

- `members.csv`: the 27 members and 7 edge cases (0.65–0.75 mag) with every index, Gaia DR3 and DR4 astrometry
  and radial-velocity columns. `residue.csv`: too-faint stars without the band.
- `results.json`: every count quoted in `RESULTS.md`.
- `scripts/`: selection (`select*.py`), band measurement (`cnmeas.py`, `zmodel.py`), the stages of the analysis
  and the figure. `out/`: their small outputs. `figs/cn_vs_D.png`: CN residual against depth below the sequence.

Not included: the spectra and catalogue pulls (about 670 MB). Paths beginning `WORKDIR/` in the scripts point at
them and at tables from earlier steps (`WORKDIR/agents/cnclass` is this folder, `WORKDIR/gravcensus` is
`gravity_census/`). The scripts document what was run; they will not run unchanged from a fresh clone.

This count was then repeated blind: see `../cn_blind/`.
