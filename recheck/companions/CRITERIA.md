# CRITERIA (fixed before any limit was computed)

Written by recheck_comp at ~25 min into the run (start_time 1796687217 = 2026-12-07 23:46:57 UTC).
At this point I had looked only at: the DR4 epoch-astrometry data model page, the raw epoch file
structure for star T, and catalogue rows (gaia_source, all_source_astrometry, all_source_rvs,
all_source_flags, nss_* = no rows) for the five stars. No limit, no injection, no fit had been run.
Any later change to these criteria is logged in LOG.md and flagged in RESULTS.md.

Stars: T 1247688175582546688, S1 817780125554614912, S2 369906845803082880,
S3 4991372058087030144, S4 5040370900425205760. Primary mass M1 = 0.9 Msun (variant 0.5 Msun).
Distances: from the DR4 parallax (1/parallax; parallax/error > 500 for all, so no prior needed).

## 1. Astrometry

Data: DR4 epoch_astrometry, AF1-AF9 CCDs only (array index 1..9), `used_by_agis_al == true`,
finite `centroid_pos_al` and `centroid_pos_error_al`, |centroid_pos_al| < 1e4 mas. The SM CCD
(index 0) is excluded because the data model says its errors are significantly underestimated.

Model (local plane, along scan): w = sin(theta)*(da* + pmra*tau) + cos(theta)*(dd + pmdec*tau)
+ parallax*f_w, with theta = scan_pos_angle (per CCD), f_w = parallax_factor_al,
tau = barycentric TCB time (obs_time_tcb + obs_time_bary_corr, ns since J2010.0) minus J2017.5
(DR4 ref_epoch), in Julian years. Weights 1/centroid_pos_error_al^2 (source excess noise NOT
added, which is how a unit-weight error is formed). Reproduction check: my parallax and proper
motion must agree with DR4 within max(3 sigma_cat, 0.02 mas or mas/yr) and my chi2 within 15% of
astrometric_chi2_al; if not, I state it and do not rely on the RUWE-emulation test below.

Detection tests applied identically to the real data and to every injected orbit:

A1 (RUWE emulation). UWE = sqrt(chi2_5par / (N - 5)) at CCD level. Emulated
RUWE_inj = UWE_inj * (RUWE_DR4 / UWE_real). DETECTED if RUWE_inj >= 1.4 (the conventional
Gaia non-single-star threshold).

A2 (acceleration). Transit-level data (weighted mean of the AF CCDs of one FoV transit, and the
weighted means of sin theta, cos theta, f_w, tau). Fit 5-, 7- (+ constant acceleration) and
9-parameter (+ jerk) models. F statistic for 7 vs 5 and for 9 vs 5, each with the residual
variance of the larger model (self-normalised). DETECTED if either p-value < 1e-4 (i.e. a
2-trial Bonferroni total false-alarm probability of 2e-4 per star for white transit-level noise).
Null control: 2000 random sign flips of the real 5-par transit residuals per star; I report the
empirical rate of p < 1e-4 from those, and the real-data p-values.

Astrometric detection = A1 OR A2.

Injection: photocentre of a dark companion = orbit of the primary about the barycentre, angular
semi-major axis alpha = a_rel[AU] * M2/(M1+M2) * parallax[mas]; Kepler's third law
a_rel^3 = (M1+M2) P^2 (AU, Msun, yr). Orientation: cos i uniform in [-1,1], node uniform,
mean anomaly at the reference epoch uniform, argument of periastron uniform (for e > 0).
Thiele-Innes projection onto (da*, dd), projected on each CCD's scan direction, evaluated at the
transit's mean time (motion during one 45-s transit is ignored; valid for P >= 0.05 d to < 1e-3
of an orbit). The injected signal is ADDED to the real measurements and the full fit and tests
are rerun (linear least squares, so this is exact, not an analytic approximation).
Grid: M2 = 0.05, 0.08, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.4 Msun;
P = 60 log-spaced values from 0.05 d to 1000 yr; 400 random orientations per cell;
e = 0, 0.3, 0.6, 0.9. Output: fraction detected per cell.

Excluded period range for a given M2: the contiguous range of grid periods (bracketing the
quoted value at the last grid point that passes, never interpolated outward) where the detected
fraction is >= 0.90 (and separately >= 0.50). Combined astrometry+RV maps count an orbit as
detected if either the astrometric OR the RV test fires for that same orbit (same orientation).

## 2. Radial velocities

Preferred: Gaia DR4 epoch RVs (DataLink EPOCH_PARAMETERS_RVS_SINGLE), valid transits only.
RV test (G1): after removing points > 5 robust sigma (1.4826*MAD) from the median (outliers
counted and reported), chi2 of constancy with the per-transit errors; DETECTED if p < 1e-4.
Injection uses the same epochs: the injected RV curve is added to the real velocities, the
same clipping and chi2 are redone.
Fallback if epoch RVs are not obtainable: emulate from DR4 summary statistics: observed
chi2_0 = chi2.isf(rv_chisq_pvalue, N-1); injected chi2 = chi2_0 + sum((v_i - mean v)^2)/sigma^2
with sigma = rv_mean_of_errors and v_i the injected curve at the RVS transit times from
rvs_transit_description (cross term neglected: stated approximation). DETECTED if p < 1e-4.
RV of the primary: K1 = (2 pi G / P)^(1/3) M2 sin i / (M1+M2)^(2/3) / sqrt(1-e^2).
Second epochs (LAMOST MRS / SDSS-V): a difference with Gaia counts as significant only if
|dv| > 3*sqrt(err1^2 + err2^2 + sigma_zp^2), with the zero-point offset and its scatter
sigma_zp measured on my own control sample of stars observed by both surveys. These are used
only as a qualitative extension to long periods unless they can be put into the injection
(two-epoch test with the same threshold).

## 3. Hidden white dwarf (GALEX)

Detection of excess: observed NUV (and FUV) flux exceeds the expected G-dwarf photosphere by
> 3 sigma (sigma = measurement error and photospheric-prediction scatter in quadrature), where
the photospheric expectation comes from a control sample of Gaia stars with GALEX detections
and similar BP-RP (+-0.05) and absolute G (+-0.5). For a non-detection the limit is the
tile's own 5-sigma limiting magnitude computed from its exposure time if obtainable; otherwise
I say a typical value was used. Hottest hidden WD = highest Teff for which a 0.6 Msun WD
(radius 0.0125 Rsun, log g ~ 8) added to the observed/limit flux stays below the 3-sigma excess
threshold. WD fluxes: Koester DA models (SVO) if reachable, otherwise blackbody (stated).

## 4. Hidden main-sequence companion (2MASS/WISE)

Statistic: colour residuals (G-Ks, G-W1, G-W2; and J-Ks) of each star relative to a control
sample of single-looking stars (RUWE < 1.2, same BP-RP +-0.03, parallax/err > 20, AllWISE and
2MASS good quality). A companion is EXCLUDED if adding its flux would shift any one residual by
more than 3 x the control-sample robust scatter (in quadrature with the star's photometric error).
Companion fluxes from a main-sequence mass-absolute-magnitude relation (source stated in
RESULTS). The unresolved companion also changes G; I compute the colour change self-consistently
(G, Ks, W1, W2 of the combined light). Also report the brightness test (M_G excess vs the
control main sequence at fixed colour) the same way.

## 5. Neighbours / image quality

Any DR4 gaia_source within 10 arcsec reported with separation and magnitude difference.
Image flags: ruwe, ipd_frac_multi_peak, ipd_gof_harmonic_amplitude, ipd_frac_odd_win,
blended_transits, multipeak transits in the epoch file. Flag if ipd_frac_multi_peak > 2,
ipd_gof_harmonic_amplitude > 0.1 together with RUWE > 1.4 (Gaia-collaboration convention).

## 6. X-rays

VizieR (Harvard mirror) cone of 30 arcsec (ROSAT 2RXS), 15 arcsec (eRASS1), 10 arcsec (4XMM),
5 arcsec (CSC 2). Detection = catalogued source within the radius. Limits only if obtainable
for the position; otherwise the survey's nominal limit, labelled as nominal.
