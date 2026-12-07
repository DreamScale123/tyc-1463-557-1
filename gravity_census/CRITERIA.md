# gravcensus — pre-registration (written 2026-12-07, file time recorded below; before any residual r of any target was computed)

## What I have already seen (cannot be un-seen)
- The lead's GALAH DR4 results (RESULTS.md, CRITERIA.md, t6.py, out_t6.txt) and the sibs RESULTS.md (T, S1, S2 gravities on four pipelines).
- Summary statistics (min/median/max) of the APOGEE DR17 pull (Teff, logg, S/N, parallax). No residual, no deficit, no target value.
- T, S1, S2, 4991372058087030144, 5040370900425205760 are NOT in my APOGEE DR17 pull (presence check only). S1's earlier "APOGEE" value is from SDSS-V (2023), not DR17.
- Nothing from LAMOST except 2,000 header rows used to test a download.

## Surveys and the spectrum-only gravity
- LAMOST DR10 v2.0 LRS AFGK stellar-parameter catalogue (www.lamost.org; per spectrum): LASP `teff`, `logg`, `feh`, `rv`, `snrg`, `gaia_source_id`.
  LASP fits ELODIE-based templates to the spectrum (ULySS); it does not use parallax. Spectrum-only gravity = `logg`.
- APOGEE DR17 allStar (VizieR III/286 copy; per star, combined spectrum). Primary spectrum-only gravity = `loggSp` (LOGG_SPEC = FPARAM[1], the raw FERRE fit,
  per the SDSS datamodel on data.sdss.org). Secondary = `logg` (LOGG, "empirically calibrated" PARAM; a smooth calibration relation, not a per-star parallax).
  Teff = `TeffSp` (FPARAM[0], same fit). Metal content = calibrated `[Fe/H]` (falls back to `[M/H]` when null).
  I could not read the DR17 ASPCAP calibration page (www.sdss4.org refused by the proxy), so I treat the calibrated value only as a secondary check.

## Luminosity-based gravity (both surveys)
logg_L = 4.438 + log10(M) + 4 log10(Teff/5772) - log10(L),  L = 10^(-0.4 (M_bol - 4.74)).
- M_bol from 2MASS Ks: M_bol = Ks + 5 log10(plx_mas/100) + BC_Ks. (APOGEE Ks from the allStar; LAMOST Ks from the Gaia DR3 -> 2MASS best-neighbour tables if the
  join works for >= 90% of the stars; otherwise LAMOST uses G with the Andrae+2018 BC_G(Teff) polynomial; whichever is used is stated in RESULTS.)
  BC_Ks(Teff, [Fe/H], logg) = smooth polynomial fitted to GALAH DR4 `bc_ks` (Casagrande & VandenBerg tables). No extinction correction (A_Ks ~ 0.36 E(B-V)).
- Mass M(Teff, [Fe/H], logL) = smooth polynomial fitted to GALAH DR4 isochrone masses (stars 3800-6800 K, logg >= 3.3), evaluated at max(logL, logL_ridge(Teff,[Fe/H]))
  so that stars below the dwarf ridge get the ridge mass (no extrapolation below the main sequence).
- Verification (step 1): apply my formula to GALAH stars (their parallax, Ks, Teff, [Fe/H]) and compare with GALAH `logg`: report median offset and robust scatter;
  also compare my logg_L for APOGEE/LAMOST stars that are in GALAH. Within-cell quantities (delta, r) are insensitive to BC and mass zero-points by construction.

## Sample (per survey)
Quality cuts for every star used anywhere (controls, gates, targets), unless a step says otherwise:
- Teff_spec: LAMOST 4000-6500 K; APOGEE 3800-6500 K. Teff ranges for reporting/gates: [3800,4200) (APOGEE only), [4200,4600), [4600,5000), [5000,5500), [5500,6000), [6000,6500).
- S/N >= 30 (LAMOST `snrg`; APOGEE `SNR`). S/N bands: LAMOST [30,50) [50,80) [80,130) [130,inf); APOGEE [30,70) [70,150) [150,300) [300,inf).
- Gaia DR3: parallax/error >= 20, |b| >= 10 deg, duplicated_source false, |C*| < 3 sigma (Riello+2021), Ks present (if Ks is used).
- APOGEE: EXTRATARG bit 4 (duplicate) not set; ASPCAPFLAG STAR_BAD (bit 23) not set; Ncomp <= 1; Vsini < 15 km/s or null; one row per Gaia id (highest S/N).
- LAMOST: one row per spectrum; logg, teff, feh not null (not -9999).
"Clean single" (controls, gate A): additionally DR3 RUWE < 1.2, ipd_frac_multi_peak <= 2, non_single_star = 0; APOGEE also s_HRV <= 1 km/s when Nvis >= 2.
Dwarfs: logg_L >= 4.10. Subgiants (gate A only): 3.50 <= logg_L < 3.95.

## Quantities
- Cells: Teff 100 K x [Fe/H] 0.2 dex (x S/N band for r). Cell medians from clean single dwarfs, using one spectrum per star (highest S/N); a cell needs >= 30 stars;
  if a (Teff, [Fe/H], S/N) cell has < 30, use the (Teff, [Fe/H]) cell over all S/N bands; if that has < 30, the star gets no r/delta.
- r = (logg_spec - logg_L) - median_cell(logg_spec - logg_L).
- delta = logg_L - median_cell(logg_L) (Teff x [Fe/H] cell, all S/N): the luminosity deficit in dex (delta = 0.20 means 37% less luminous).
- sigma_r per (S/N band x Teff range): 1.4826 x MAD of r over clean single dwarfs. For a star with n independent spectra (LAMOST repeats; APOGEE n = 1):
  sigma_star^2 = sigma_sys^2 + sigma_rand^2/n, where sigma_rand^2 = var of (r_i - r_j)/2 over repeat pairs of control stars in the same S/N band and
  sigma_sys^2 = max(0, sigma_r^2 - sigma_rand^2). Combined r = inverse-variance mean of the per-spectrum r.
- D_colour = M_G - ridge(BP-RP, [Fe/H]) (mag; ridge = quintic in BP-RP + [Fe/H] + [Fe/H]^2, robust fit to the survey's clean single dwarfs, no extinction correction).
- Teff_colour = colour-temperature relation (cubic in BP-RP + [Fe/H] terms) fitted to the survey's clean single dwarfs at |b| >= 30 deg and d <= 300 pc.

## Gate A (power): does logg_spec follow real gravity?
Per Teff range, clean single stars with -0.5 <= [Fe/H] <= +0.4: per 100 K cell compare median logg_spec and median logg_L of subgiants vs dwarfs;
s_A = sum_w (dmedian logg_spec) / sum_w (dmedian logg_L), w = harmonic mean of the two counts; needs >= 3 cells with >= 15 subgiants and >= 30 dwarfs,
else "not measurable". Bootstrap error. If s_A < 0.4 or not measurable, that Teff range is declared without power and NOT used for classification
(r is still reported there, labelled). s_A is capped at 1 when used in predictions.

## Gate B (positive control): does a false luminosity deficit show up?
Fetch Gaia DR4 (gaia_source + the 7 NSS tables) for all quality-cut dwarfs-or-near (logg_L >= 3.9 with DR3 parallax) that have DR3 RUWE >= 1.4 or
non_single_star > 0 or ipd_frac_multi_peak > 2 (Teff in range, S/N >= 30). delta_fake = 2 log10(plx_DR3/plx_DR4) (positive = DR3 made the star look too faint).
Positive-control set = DR4 NSS entry OR plx_DR4/plx_DR3 < 0.92, with plx_DR4/err >= 10.
Report: mean r of the plx_DR4/plx_DR3 < 0.92 group with its standard error; slope b_B of r on delta_fake (OLS with 3-sigma clipping, |delta_fake| < 1, all signs),
with bootstrap error. Pass = slope b_B <= -0.4 at >= 5 sigma from zero AND the mean r of the < 0.92 group negative at >= 5 sigma. Otherwise "not feasible" for that survey.

## Feasibility gate (per survey)
>= 200,000 dwarfs with spectrum-only gravity, Teff, [Fe/H], S/N and Gaia match after the quality cuts; s_A >= 0.4 in at least one Teff range; gate B passes.

## Targets
- Near-solar: [Fe/H]_survey >= -0.30 (primary); >= -0.40 (looser tier).
- Deficit: delta >= +0.20 (primary). Colour cross-check: D_colour >= +0.40 mag AND |Teff_spec - Teff_colour| <= 150 K.
- Clean astrometry: DR3 RUWE < 1.2, DR4 RUWE < 1.25, |plx_DR4/plx_DR3 - 1| < 0.02, no entry in any DR4 NSS table, DR3 non_single_star = 0, ipd_frac_multi_peak <= 2,
  no other Gaia DR3 source within 2" with G < G_star + 5.
- RV: Gaia DR3 not variable (rv_chisq_pvalue >= 0.01 or rv_renormalised_gof <= 4 or not available); survey-vs-Gaia |dRV - median offset| <= max(5 km/s, 3 sigma_comb);
  APOGEE s_HRV <= 1 km/s if Nvis >= 2, Ncomp <= 1; LAMOST: scatter of repeat LAMOST RVs <= 3 x their errors.
- Teff range must have passed gate A.

## Predictions and decision rule (primary = calibrated)
P_C (really compact star) = -(1 - s_A) delta.   P_LM (normal size, light missing / distance wrong) = b_B delta.
- light-missing-like: r <= (P_C + P_LM)/2 AND r <= P_C - 3 sigma_star.
- compact: |r - P_C| <= 2 sigma_star AND r >= P_LM + 2 sigma_star.
- undecided otherwise.
Secondary (the brief's literal rule, reported alongside): LM-like if r <= -0.5 delta s_A and r <= -3 sigma; compact if |r| <= 2 sigma and r >= -delta s_A + 2 sigma.
(The literal rule takes the compact prediction as r = 0; for s_A < 1 a really compact star sits at -(1 - s_A) delta, so the literal rule is biased toward LM-like.)

## Multiple testing
Expected number of noise-only LM-like flags = N_targets x f3, f3 = empirical fraction of clean single control dwarfs (delta within +/-0.05) with r <= -3 sigma_r.
Also report the Gaussian expectation N x 0.00135. Noise-selection of targets: per star sigma_delta from parallax, Ks/G and Teff errors; expected number of
pure-noise stars passing delta >= 0.20 = sum_i P(N(0, sigma_delta_i) >= 0.20) over clean near-solar dwarfs.

## Population test (as in GALAH)
Over clean near-solar targets (primary tier): mean r with s.e. = sqrt(sum sigma_star^2)/N; mean P_C and P_LM.
"Supports missing light" if mean r < mean P_C - 3 s.e. and closer to P_LM; "supports compact" if mean r > mean P_LM + 3 s.e. and closer to P_C; else undecided.

## Injection test
20,000 random clean single near-solar control dwarfs with |delta| < 0.10 (per survey). Light-missing: L x f with f = 0.7, 0.5, 0.3 (logg_L += -log10 f,
G and Ks += -2.5 log10 f), logg_spec unchanged; rerun target selection (delta, D_colour, Teff-colour) and classification with fixed cell medians; recovery = fraction
classified LM-like, per S/N band. Compact: same luminosity drops, logg_spec += s_A x (-log10 f) (and the s = 1 variant): fraction classified LM-like must be small (report it).

## DR4 random sample (for limits)
Fetch DR4 for a random 20,000 clean single near-solar control dwarfs per survey: fraction passing the DR4 cleanliness cuts (RUWE4 < 1.25, |plx ratio - 1| < 2%, no NSS).
Search volume N_search = clean single near-solar dwarfs in gate-A-passing ranges x DR4 pass fraction. Limit: 95% Poisson upper limit on k LM-like stars / (N_search x recovery(f)).

## Follow-up of any LM-like star (step 8)
Gaia DR4 epoch astrometry refit (coordinator's refit.py, run on my own downloaded files), AllWISE W1-W4 (IRSA or VizieR II/328) vs matched normal stars, GALEX NUV
(VizieR II/335) if covered, any second spectroscopic survey (GALAH DR4, APOGEE/LAMOST cross, Gaia RVS GSP-Spec [M/H] and logg). Independent metal content >= -0.5 required
to keep the star (else grade C, "metal-poor with overestimated metals").

## Grades
A = survives every test I could run and no natural or instrumental cause fits; B = unexplained but with an untested natural cause; C = explained
(compact/small star, binary, wrong parallax, wrong metal content, fit fault). "Unexplained" is the strongest word used.

## Named stars (step 9)
T = 1247688175582546688, S1 = 817780125554614912, S2 = 369906845803082880, N1 = 4991372058087030144, N2 = 5040370900425205760:
r, sigma, delta, P_C, P_LM per survey and per spectrum wherever they have a usable spectrum, even if they fail a quality cut (labelled).

File time of the pre-registration above: 2026-12-07 16:49:04 UTC (written before any residual was computed).

## Amendment A1 (2026-12-07T17:12Z) — logistics only; made after seeing APOGEE controls' sigma_r and gate A, before any gate-B or target residual
1. LAMOST luminosities use Gaia G with the Andrae+2018 BC_G (the pre-registered fallback): the Gaia DR3 -> 2MASS join exceeded the archive's 60 s anonymous
   execution limit even for 20k ids. 2MASS Ks will be fetched only for LAMOST target candidates, as a cross-check of the deficit.
2. Gaia DR4 gaia_source has no parallax for stars whose astrometry comes from an NSS solution (astrometry_origin = nss_two_body_orbit / nss_acceleration_astro /
   nss_multiple_orbits). For these the DR4 parallax is taken from that NSS table. In gate B, "DR4 NSS entry" means astrometry_origin starting with "nss"
   (an astrometric NSS solution, the kind that moves the parallax).
3. The full 7-table DR4 NSS check (any entry -> not clean) is run for target candidates and the named stars, and for a random 5,000-star subsample of the
   random controls (not 20,000) to estimate the NSS-table rejection rate; the 20,000 random controls get gaia_source (RUWE, parallax, astrometry_origin).
   Reason: multi-table joins abort at the 60 s limit; each NSS table must be a separate job.
4. A DR4 astrometry_origin value "gaia_source_environment" exists (178 of 45,711 APOGEE DR4 rows). Clean targets require astrometry_origin = all_source_astrometry.

## Amendment A2 (2026-12-07T17:19Z) — gate B second criterion; post hoc for APOGEE, pre-registered for LAMOST
As pre-registered, APOGEE gate B gives slope b_B = -0.83 +/- 0.03 (passes) but the mean r of the plx_DR4/plx_DR3 < 0.92 group is -0.004 +/- 0.004 (fails).
Reason: the gate-B pool is binaries whose companion light makes them look over-luminous on average (mean delta -0.11 even in the < 0.92 group;
regression intercept +0.047 at delta_fake = 0), which cancels the fake deficit in a plain mean. The criterion was mis-specified, not the test.
Replacement criterion 2: the mean r of positive-control stars with delta_fake >= 0.15 must be negative at >= 5 sigma (as in the GALAH lead's version,
which used stars that look too faint). APOGEE: -0.068 +/- 0.0085 (8 sigma) -> pass under A2. This is post hoc for APOGEE and carries less weight;
for LAMOST it is fixed now, before LAMOST gate B is computed. The light-missing prediction P_LM = b_B x delta is unchanged (it uses the slope, which
already separates the companion-light offset from the fake-deficit response).

## Amendment A3 (2026-12-07T18:57Z) — LAMOST logistics under the coordinator's time limit; written before any LAMOST gate-B residual or target residual was computed
(Seen so far from LAMOST: part-A pipeline test summaries only — control counts, sigma_r, gate A, ridge scatter, f3 — and counts of stars above delta 0.15/0.20; no target r.)
1. Sample: LAMOST rows 1-6,133,387 of 7,450,303 (82%). Stars whose first spectrum is in rows 6,133,388+ (267,664 Gaia ids) are not matched to Gaia DR3
   (their ids are set aside in cache/la_ids_C_not_fetched/). Later spectra of stars already matched are included.
2. Gate B: the gate-B pool is the pre-registered one restricted to the stars from the first 1.64M catalogue rows (37,774 stars; their DR4 gaia_source and
   NSS parallaxes were fetched 17:58-18:05). Criterion 2 is A2 (pre-registered for LAMOST).
3. DR4 gaia_source is fetched for the selected stars (delta >= 0.20, D_colour >= 0.40 mag, |Teff_spec - Teff_colour| <= 150 K, [Fe/H] >= -0.40),
   the named stars, and a random 5,000 (not 20,000) clean single near-solar control dwarfs; the same 5,000 get the 7-table NSS check.
4. Neighbour check (VizieR cones, one at a time) for pre-clean candidates (all other cleanliness tests passed) in the order LM-like, undecided, compact,
   capped in time. A candidate whose neighbour check was not done is not counted as clean; the population result is also given for "pre-clean"
   (every test except the neighbour check), labelled.
