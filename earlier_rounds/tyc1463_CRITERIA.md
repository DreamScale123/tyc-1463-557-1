# CRITERIA (pre-registered) for agent "tyc1463"

Written 2026-12-07 ~06:55 UTC, after the T6 literature check and BEFORE running T1-T5, T3, T4, T7.
Disclosure: before writing this I had seen (a) everything in BRIEF.md, (b) the lead's update message with
first-pass LAMOST numbers on 103 stars within 100 pc (LASP logg = 4.464 + 0.358*Delta, scatter 0.147;
CNN 4.460 + 0.257*Delta, scatter 0.102; target 4.657 / 4.603), and (c) the target's row in the lead's bulk
LAMOST file (alphalasp +0.15). I had not looked at any new data.

Symbols. Delta = grey deficit in magnitudes from the 8-band fit (agent "dim", fit.pkl); positive = too faint.
Target: Gaia DR3 1247688175582546688 (TYC 1463-557-1), Delta = 0.83.
H1 = genuinely small star (R ~ 0.63-0.67 Rsun). H2 = normal-size star (R ~ 0.90-0.95 Rsun) with ~53% of its
light removed grey.

## T1. Gravity, calibrated

- Calibration set: LAMOST DR11 MRS stars from the lead's bulk file (Teff 5450-6000, logglasp > 4.0, snr > 60),
  joined by Gaia DR3 source_id to Gaia DR3 astrometry/photometry. Cuts: parallax_over_error > 20, RUWE < 1.2,
  distance < 300 pc, |b| > 20 deg (keeps A_G small; if fewer than 500 stars survive, relax to |b| > 10 and say so),
  duplicated_source false, one value per star (median over visits). Target excluded from the fit.
- "Luminosity logg" (independent of the spectrum's gravity): logg_L = 4.438 + log10(M) + 4 log10(Teff/5772) - log10(L),
  L from G, parallax and the Andrae+2018 G-band bolometric correction at the LAMOST LASP Teff, no extinction
  correction (|b| > 20 deg, d < 300 pc); M from a smooth dwarf mass-Teff-[Fe/H] relation
  M = 1.0 + 0.00037 (Teff - 5772) + 0.30 [Fe/H] (Msun), clipped to 0.6-1.3. Mass errors enter as log M (~0.04 dex).
- Fit: LAMOST logg (LASP and CNN separately) = a + b (logg_L - 4.45) [+ c [Fe/H] if significant], iterative 3-sigma
  clipping, robust scatter s = 1.4826 MAD of residuals. Report a, b, s, and the residual scatter in bins of logg_L.
- Responsiveness check (must pass for T1 to be usable): (i) slope b > 0.5 with b/sigma_b > 5; (ii) stars with
  logg_L >= 4.60 (genuinely compact for their Teff) read higher, by at least half of the expected amount, than stars at
  logg_L 4.40-4.50; (iii) metal-poor compact stars ([Fe/H] < -0.7 with logg_L > 4.55) read high in LAMOST (median
  residual within 1 s of zero). If (i)-(ii) fail, T1 is declared "not discriminating" for the failing pipeline.
- Target predictions: logg_L(H1) using the observed L and M = 0.70 and 0.90 Msun (two cases, the more H1-friendly
  one is used for exclusion); logg_L(H2) using L x 10^(0.4 x 0.83) and M = 0.93 Msun. Predicted LAMOST reading
  y_pred = a + b (logg_L - 4.45) [+ c [Fe/H]]. z = (y_obs - y_pred) / sqrt(s^2 + e_obs^2), e_obs = pipeline error.
- Decision: a hypothesis is excluded by T1 only if |z| >= 3 in BOTH LASP and CNN (they are not independent: same
  spectrum). Discriminating power D = |y_pred(H1) - y_pred(H2)| / s; if D < 3 state that T1 cannot exclude either
  hypothesis at 3 sigma even in principle.
- Line-wing comparison (Mg b, Ca II triplet): only if spectra are retrievable from allowed hosts. Rule fixed now:
  equivalent-width ratio of the wings (5167-5184 A core excluded +-0.4 A) relative to 20+ stars matched in Teff +-100 K
  and [Fe/H] +-0.15; a hypothesis excluded if the target differs from the matched-star gravity trend by >= 3 sigma
  (scatter from the matched stars). If not retrievable: "not done".

## T2. Radius from rotation

- Period: TESS light curves (SPOC 2-min if present, else FFI cut-outs via MAST TESScut) and any other reachable
  survey (Gaia DR4 vari_rotation_modulation / epoch photometry, ZTF if not saturated, NEOWISE not used for periods).
  Detection rule: Lomb-Scargle peak with false-alarm probability < 1e-3, amplitude > 3x the median periodogram
  noise, present (same period within 10%) in at least two independent data sets (two sectors, or two halves of one
  sector if P < 4 d), not within 5% of 13.7 d, 27.4 d, 1 d or their harmonics, and not produced by a neighbour
  (check the TESS aperture for Gaia stars within 60 arcsec brighter than G+5 mag).
- v sin i: Gaia DR3 (and DR4 if present) vbroad with its error. Because vbroad includes macroturbulence and
  is biased high below ~10 km/s, compare with vbroad of ordinary stars of the same Teff and G_RVS (+-0.5 mag)
  from Gaia; the target's v sin i is quoted as "consistent with slow rotation" if its vbroad is within the 84th
  percentile of those comparison stars. LAMOST MRS (R ~ 7500) cannot measure v sin i < ~20 km/s.
- R sin i = P v sin i / (2 pi), with Monte-Carlo errors. H1 excluded if the 3-sigma lower bound of R sin i > 0.75
  Rsun. Both hypotheses in trouble if the 3-sigma lower bound > 1.10 Rsun (would point to a wrong P or v sin i).
- If no period: give the amplitude limit (injected sinusoids recovered at 3x noise) and the range of P allowed by
  v sin i for each hypothesis.

## T3. Brightness history

- Epochs: Tycho-2 (1991, BT/VT -> V), APASS V, Gaia DR3 G (2014-2017) vs DR4 G (2014-2019) with the DR4-DR3 offset
  measured on comparison stars of similar G and colour, TESS within-sector trends, NEOWISE W1/W2 (2014-2024),
  GALEX (if multi-visit). DASCH only if the host is reachable.
- "Changed" = difference > 3 sigma (combined, including the transformation scatter measured on comparison stars)
  and > 0.03 mag. Sensitivity quoted as the smallest step/trend that would exceed this rule.

## T4. Cold dust

- IRAS (PSC/FSC), AKARI FIS, Herschel, Planck: detections or 3-sigma limits at 60-850 micron from IRSA.
- Translate with blackbody energy balance: a screen absorbing fraction f_abs of the true luminosity (L_true =
  2.15 x L_obs under H2) re-emits f_abs L_true. Two geometries: (a) isotropic partial shell with f_abs = 0.5;
  (b) thin edge-on ring that covers our line of sight only (f_abs set by its height ~ R_star). Report the maximum
  temperature allowed by the limits and the minimum distance (equilibrium blackbody T = 278 K (L/Lsun)^0.25 (r/au)^-0.5).

## T5. Is it alone?

- Sample: fit.pkl (agent "dim"), 0.60 < BP-RP < 1.00, the dim quality cuts (S0), RUWE < 1.4, chi2nu <= q95 of its
  t bin, parallax_over_error >= 20, not at the locus edge. GALEX GUVcat AIS (VizieR II/335 via the Harvard mirror),
  positions moved to epoch 2008.0, match radius 3 arcsec, nearest match. GALEX quality: e_NUV < 0.05, NUV > 13.0,
  Nafl = 0. Queried: every star with Delta >= 0.3, plus a random control of at least 3,000 stars with Delta < 0.3.
- UV excess uvx = ridge(BP-RP) - (NUV - G), ridge fitted on the random control per colour (linear in BP-RP over
  0.6-1.0, iterative 3-sigma clipping), positive = brighter in UV than typical.
- The natural sequence: metal-poor stars are both UV-bright and under-luminous. Fit Delta = c0 + c1 uvx on the
  random control plus every star with Delta >= 0.3 (robust, iteratively clipped), per colour bin
  (0.60-0.74, 0.74-0.88, 0.88-1.00) if each has >= 100 stars, otherwise one fit with a colour term.
  Residual r = Delta - (c0 + c1 uvx); sigma_r = robust scatter of r on the random control.
- FLAG ("faint without being UV-bright") = Delta >= 0.5 AND r >= 3 sigma_r AND passes the quality cuts.
  The target must be flagged (positive control); if it is not, report that and the reason.
- Control (false alarms): the sign flip, Delta <= -0.5 and r <= -3 sigma_r (over-luminous for the UV colour), counted the
  same way; and the expected Gaussian tail count N x 0.00135.
- Injection: 2,000 control stars with good NUV; add delta = 0.3, 0.5, 0.75, 1.0 mag to every band including NUV
  (Delta increases by delta, uvx unchanged; NUV error grown with the empirical e_NUV(NUV) relation, stars that
  become fainter than the GALEX AIS limit 20.5 or fail e_NUV < 0.05 are lost); recovered = flagged. Report recovered
  fraction per delta.
- Each flagged star climbs the ladder: data quality (RUWE, ipd, DR4 parallax), binarity (Gaia NSS, RV scatter),
  SIMBAD/literature, kinematics, spectroscopic [Fe/H] (APOGEE, LAMOST, GALAH, GSP-Spec) and graded A/B/C as below.
- Limit: 95% Poisson upper limit on the number of stars like the target (k flagged and not graded C) divided by
  N_tested x recovery(delta = 0.83 interpolated).

## T7. Adversarial

Tested where possible: LAMOST fibre on the right star (coordinates, Gaia neighbours within 5 arcsec and their
brightness); composite spectrum (Gaia RV scatter, ipd_frac_multi_peak, RUWE, NSS, LAMOST RV vs Gaia RV, SED
residuals); colour-temperature scale (photometric Teff from BP-RP, V-Ks, J-Ks vs LAMOST Teff); shared calibration fault
(independent photometric systems Tycho, APASS, 2MASS, WISE, GALEX all agree?); catalogue mismatch (cross-match
separations at the right epoch). Any confirmed fault => grade C.

## Grades (from the brief, unchanged)

- A: H2 survives every test, H1 excluded by T1 or T2 at >= 3 sigma, and T5 finds no natural class.
- B: neither reading excluded; name exactly which observation would settle it.
- C: H1 confirmed (H2 excluded at >= 3 sigma by T1 or T2, or a published class identified), or a data fault found.

## Amendments made after data were seen (all disclosed in RESULTS.md)

1. T1 reddening cut (added after the first fit). The |b| > 20 deg cut did not remove dust: calibration stars with
   luminosity logg > 4.68 had median E(BP-RP) 0.19-0.35 (Taurus/Orion directions). I added E(BP-RP) < 0.04, with E
   from LAMOST Teff vs Gaia BP-RP (intrinsic colour fitted on |b| > 45 deg, d < 200 pc stars, scatter 0.020).
   The target's z values changed by < 0.1 (LASP H2: +3.01 -> +3.06; CNN H2: +2.46 -> +2.44).
2. T1 extended to Gaia DR4 GSP-Spec gravities (RVS spectra), which the brief named but CRITERIA did not. The same fit
   and z rule were applied. logg_gspspec_calib was then found to depend on absolute magnitude (not independent)
   and was dropped; logg_gspspec (raw) carries no gravity information; logg_gspspec_ann is used.
3. T1 circularity test (not pre-registered): 829 dust-reddened stars used to check that each gravity follows the
   dereddened (true) luminosity rather than the observed one.
4. T5: per-bin sequence fits were not possible (only 17 good-NUV stars in 0.60-0.74), so the pre-registered fallback
   (one fit with a colour term) was used. A first run accidentally omitted the colour term; it was corrected before
   any star was graded (the flag list did not change).
