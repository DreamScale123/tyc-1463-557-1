# Criteria, fixed before any new result for the five stars was opened

Written 2026-12-07, about 10 minutes after start (start_time 1796677751). Before writing this I read the
prior work listed in the task. From that prior work I had ALREADY SEEN, for the five stars: Gaia DR3/DR4 RV
summary statistics (T, S1, S2, S3), the LAMOST MRS and SDSS-V values for S1 (including SDSS-V AstroNN
[C/H] +0.165, [N/H] +0.384, [Fe/H] -0.075), GALEX NUV/FUV, 2MASS/WISE photometry, and the DR4 epoch-astrometry
refit summaries (parallax, subset tests, acceleration sigma, median wobble limit). Everything below that is
"new" (control percentiles, the companion-exclusion maps, Gaia DR3 GSP-Spec element abundances and activity
index, X-ray catalogues, DR4 RV columns for S4) was not opened before this file was written.

Stars: T = Gaia DR3 1247688175582546688, S1 = 817780125554614912, S2 = 369906845803082880,
S3 = 4991372058087030144, S4 = 5040370900425205760.

## Part B: companion limits

Grid: companion mass M2 = 0.05-1.4 Msun (log-spaced, 28 values) and period P = 1 d - 1000 yr (log-spaced,
64 values). Circular orbits (eccentric orbits stated as a limitation). Primary mass M1 = 0.9 Msun (baseline,
normal-size reading; it gives the SMALLER signal of the two readings, so it is the conservative choice);
M1 = 0.45 Msun (stripped/pre-ELM reading) reported as a variant. The companion is DARK in the optical
(white dwarf, neutron star, brown dwarf). A luminous main-sequence companion shrinks the photocentre wobble
and adds light; it is treated separately with photometry (B5).

Orientation: isotropic (cos i uniform in [0,1]), node and orbital phase uniform. 300 orientation draws per
grid cell. For each cell I report the FRACTION OF RANDOM ORIENTATIONS EXCLUDED, where one orientation is
"excluded" if at least one test below rejects it at the per-test level stated. This fraction is the
probability that a companion of that mass and period, randomly oriented, would have been caught.

Tests (each per star, using only data that exist):
- B1 Astrometry, Gaia DR4 epoch astrometry (on disk in the repository, census/epoch/data). CCD measurements
  averaged per transit; per-transit noise = formal error of the mean plus an excess term epsilon fitted so that
  the 5-parameter reduced chi2 = 1 (if already below 1, epsilon = 0). Because epsilon can absorb part of a real
  signal, this is conservative. Two nested tests: (a) 4 extra sinusoid terms at the trial period (P <= 4,000 d);
  (b) 2 extra acceleration terms (all P). The injected along-scan photocentre signal s gives a noncentrality
  lambda = |projection of s, orthogonal to the 5-parameter model, onto the extra columns|^2 / sigma^2. An
  orientation is rejected by a test if P(noncentral chi2(k, lambda) <= observed delta-chi2 of that test in the
  real data at that period) < 0.025 (k = 4 or 2). Two tests at 0.025 each: combined false exclusion <= 5%.
- B2 Gaia RV scatter. DR4 per-transit RV summary (N, standard deviation, median error) where it exists
  (T, S1, S2 from the DataLink hand-back; S3 from gaiadr4.vari_rad_vel_statistics); otherwise DR4/DR3
  gaia_source RV columns. RV epochs: N transit times drawn from that star's astrometric transit times (same
  scanning law). Noise per epoch = observed standard deviation (all observed scatter attributed to noise).
  Rejected if P(simulated sample std <= observed std) < 0.025 (100 noise draws per orientation).
- B3 Second-epoch RV. Gaia DR4 mean RV (mean epoch ~2017.3) against LAMOST MRS (T 2023, S1 2018-2021,
  S2 2020) and SDSS-V (S1 2023). Zero-point offset and scatter taken from at least 200 control stars observed
  by both (LAMOST MRS minus Gaia); the allowed |delta RV| is the control 97.5% two-sided range plus the
  target's own errors. If no control can be built for a survey, that survey is NOT used in the map.
  Rejected if the simulated RV change between the Gaia window mean and the second epoch exceeds the allowed
  |delta RV|. B2 and B3 together count as one test at 0.025 each (so the union of B1a, B1b, B2, B3 is quoted
  as ">= 90% confidence" overall, not 95%; stated with every number).
- B4 RUWE and image-shape flags (DR3 and DR4 RUWE, ipd_frac_multi_peak, ipd_gof_harmonic_amplitude): reported,
  not modelled (B1 uses the same data more directly).
- B5 Photometry. UV: the hottest white dwarf that could hide = the WD whose GALEX NUV (and FUV where FUV
  was observed) flux would exceed the allowed excess: NUV excess allowed = 3x the 0.13 mag control scatter of
  the NUV-metallicity calibration (`recheck/external_catalogues.md`, A6), i.e. +43% of the photospheric NUV; FUV: catalogue
  non-detection at the survey limit, or the measured FUV flux as an upper bound. WD spectra approximated as
  blackbodies with the Nauenberg mass-radius relation (stated as approximate: DA Balmer/Lyman opacity makes real
  WDs fainter in the FUV, so the limits are slightly optimistic for T < 12,000 K). Infrared: the brightest
  main-sequence companion that could hide = companion Ks flux <= 10% of the system (Ks excess <= 0.10 mag,
  from the flat-deficit tests already done), converted to mass with the Mann et al. 2019 M_Ks-mass relation.
- B6 Resolved neighbours: Gaia DR3/DR4 sources within 10 arcsec; translated to projected separation.
Bottom-line sentence per star: "a 0.6 Msun white dwarf (dark) companion is excluded between P = a and
P = b for >= 90% of random orientations (combined tests at >= 90% confidence)", plus the interval where the
fraction excluded is >= 50%.

## Part C: traces of past mass transfer

For every quantity with a value for one of the five: controls from the SAME catalogue, at least 200 stars,
matched |dTeff| <= 150 K, |d[Fe/H] or [M/H]| <= 0.15 dex (same catalogue's own values), and G within
+-0.5 mag (or S/N within a factor 1.5 where S/N is the natural variable), same pipeline, with normal
luminosity for their colour (Gaia M_G within 0.5 mag of the median for their BP-RP where parallax is
available, plx/err > 10). If fewer than 200 controls exist, the window is widened in steps (Teff 200 K,
[Fe/H] 0.2, G 1.0 mag) and the widening is reported. Percentile = fraction of controls with a value <= the
target's. A target value is an OUTLIER if its percentile is < 1% or > 99%; expected number of chance
outliers = 0.02 x (number of star-quantity tests). Low-quality values (catalogue flag says unreliable, or
quoted uncertainty larger than the control interquartile range) are listed but not interpreted alone.

Pre-set thresholds for mass-transfer signatures (a signature counts as PRESENT only if the value is an
outlier in the stated direction AND of good quality; as ABSENT if a good-quality value lies below the
threshold):
- s-process (barium/CH dwarf from an AGB donor): [Ce/Fe], [Nd/Fe], [Zr/Fe] or [Ba/Fe] >= +0.25 dex above the
  control median. Known barium dwarfs have [s/Fe] about +0.3 to +1.5.
- carbon (CH/CEMP-s): [C/Fe] >= +0.3 above the control median.
- CN-cycled material (accreted from an RGB/AGB donor, or exposed by stripping): [N/Fe] >= +0.3 above the
  control median together with [C/Fe] at or below the control median.
- spin-up / activity (accretion of angular momentum): v sin i or vbroad above the 97.5th control percentile
  at good quality, or chromospheric activity index above the 97.5th percentile, or an X-ray detection with
  L_X/L_bol > 1e-5.
- helium enrichment: no line in the existing spectra measures helium (He I 587.6 nm and 1083 nm are not in
  LAMOST MRS bands or RVS; APOGEE H band has no usable He line in a 5,700 K star). Recorded as untested.

## Part D: models

A model "places" a star if it gives Teff = 5,700 +- 100 K and L = 0.40 +- 0.05 Lsun (T; for the others their own
Gaia luminosity) at an age between 0.1 and 13.5 Gyr. Only grids or relations actually reached are used; if a
grid host is blocked, published values are quoted with arXiv number and marked "literature value, not
recomputed".

## Part E: verdicts

- EXCLUDED: a signature the class requires in essentially all members is ruled out by a good-quality datum
  (>= 95% for a measured quantity; >= 90% of orientations for a companion requirement).
- DISFAVOURED: the required signature is absent where it would be expected in most members, or a required
  companion is excluded for 50-90% of orientations, or the class needs a rare sub-case.
- ALLOWED: consistent with every datum.
- UNTESTED: no existing datum bears on the deciding signature.
The deciding datum is named for every verdict. No verdict is upgraded because it is interesting.
