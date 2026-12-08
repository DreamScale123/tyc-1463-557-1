# Second, blind count of the CN band (8 December 2026)

A second analysis was given the question in `../cn_census/` and nothing else: not its numbers, its star list or
its band definition. `CRITERIA.md` was fixed before any too-faint spectrum was downloaded (hash and time in
`LOG.md`) and was not changed afterwards.

Read `RESULTS.md` first (five-line answer at the top). `members.csv` has every too-faint star with all
measurements and flags; `normals.csv` the matched dwarfs of normal luminosity; `results.json` every count;
`scripts/` the code in the order it was run; `figs/look.png` the strongest spectra against matched medians.

`lead_check/` is a third measurement of the band on the same spectra (different windows, medians, no model)
and the star-by-star comparison with the first census. It explains why this count gives 13 of 129 where the
first gave 19 of 22: this count's main-sequence line has no metallicity term, so most of its too-faint stars
are ordinary mildly metal-poor dwarfs.

Not included: the LAMOST spectra and catalogue pulls (about 1.1 GB). Paths beginning `WORKDIR/` in the scripts
point at them. Both counts use the same survey spectra and the same Gaia parallaxes, so this is a test of the
selection and the measurement, not a second data set.
