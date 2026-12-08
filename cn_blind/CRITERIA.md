# CRITERIA (agent cnblind) - fixed before any too-faint star's spectrum is downloaded or measured

Written ~16:55 UTC 8 Dec 2026. Only Gaia astrometry/photometry and LAMOST catalogue rows have been looked at so far
(no spectrum of any too-faint star, no CN index of any star). The sha256 of this file is recorded in LOG.md.

## 1. Inputs
- Star list: agents/gravcensus/out/lamost_stars.csv, columns sid, ra, dec, b, G, BP, RP, bprp, plx, plx_err, ruwe,
  ipd, nss, feh, teff, logg_spec, snr, n_spec only (20 random rows verified exactly against gaiadr3.gaia_source).
  `plx4` is filled for only 43,516 rows (unknown selection), so it is NOT used; Gaia DR4 was fetched by me
  (gaiadr4.dr3_neighbourhood probable_match, smallest angular distance -> gaiadr4.gaia_source).
- LAMOST: DR10 v2.0 LRS `catalogue` joined to `stellar` (public SQL interface), all spectra of each star.
  Chosen spectrum per star = the one with the highest snru (blue S/N). Its DR10 teff, logg, feh, rv, snru, snrg,
  planid, spid are the values used everywhere below. Other spectra are kept for the repeat test.
- Spectra: https://www.lamost.org/dr10/v2.0/spectrum/fits/<obsid> (vacuum, heliocentric wavelengths).

## 2. Dwarf sample cuts (both groups identically)
- 4400 K <= teff <= 6500 K; [Fe/H] > -0.4; logg >= 3.8 (DR10 values of the chosen spectrum; the input-table
  values were used only for a wide pre-selection with the same numbers).
- 0.55 <= BP-RP (DR3) <= 1.40.
- DR3: parallax/error >= 10, ruwe < 1.4, ipd_frac_multi_peak <= 2, non_single_star == 0.
- Blue S/N floor: snru >= 10 and snrg >= 30 for the chosen spectrum.
- Usable blue spectrum (checked on the downloaded file, same rule for all stars): >= 90% of pixels with ivar > 0
  in each CN window, and median per-pixel S/N >= 5 in the CN continuum window.
- Known binaries: excluded if DR3 non_single_star > 0. For stars with DR4 values (all too-faint stars), also
  excluded if DR4 astrometry_origin != all_source_astrometry, or the DR4 source appears in nss_two_body_orbit,
  nss_non_linear_spectro or nss_acceleration_astro, or rv_assumed_sb2 is true, or unreliable_astrometry is true.
  (Normal stars mostly lack DR4 values; they have the DR3 cuts only. This asymmetry is reported.)

## 3. Ridge line and depth
- Ridge: M_G(DR3) = G + 5 log10(plx[mas]) - 10 against BP-RP, from ALL base-sample stars (810,351): median in
  0.02-mag colour bins (0.55-1.40), iterated 8 times with +-0.5 mag clipping about the previous value, then a 5-bin
  running mean. Table: work/ridge.txt (fixed). No extinction correction (reddening moves stars ABOVE a colour ridge).
- depth3 = M_G(DR3 parallax) - ridge(BP-RP). Positive = fainter = below the main sequence.
- depth4 = M_G(DR4 parallax, DR3 G) - [ridge(BP-RP) + c4], where c4 = -0.031 mag is the median of
  M_G(DR4) - M_G(DR3) for 4,603 random normal stars with DR4 values (the DR4 ridge built from normal stars;
  removes the DR3/DR4 parallax zero-point difference). The count without c4 is also reported for information.
- Too-faint: depth3 >= 0.75 AND depth4 >= 0.75 AND DR4 parallax/error >= 10, DR4 ruwe < 1.4, DR4
  ipd_frac_multi_peak <= 2, plus the binary exclusions above.
- Normal: |depth3| < 0.25.

## 4. Comparison samples (two matching choices, both reported)
- Pool: normal stars (random 40,000 of the 333,283 normals, looked up in LAMOST) passing all cuts of section 2.
- Teff matching: for each too-faint star (fixed random order, seed 1), take the M nearest unused normals in
  d^2 = (dTeff/100 K)^2 + (d[Fe/H]/0.1)^2 + (dlog10 snru/0.1)^2, requiring |dTeff| <= 150 K,
  |d[Fe/H]| <= 0.15, |dlog10 snru| <= 0.2.
- Colour matching: same with dBP-RP/0.02 (|dBP-RP| <= 0.03) in place of dTeff.
- M = 20 if n <= 150, else ceil(3000/n). Comparison stars need >= 2,000 per choice (feasibility gate).

## 5. CN 3883 index and the other indices
- Rest frame: lambda_rest = lambda_obs / (1 + rv/c) with the DR10 rv of that spectrum (0 if missing).
  Window edges below are AIR wavelengths, converted to vacuum (Morton 2000 / IAU formula) before use.
- CN3883 (Harbeck et al. 2003 S(3839) style): band 3861-3884 A, continuum 3894-3910 A;
  S = -2.5 log10( <F>_band / <F>_cont ), straight means of flux over good pixels (no slope term). Larger = stronger CN.
- Error from ivar propagation.
- Control indices (same S formula): "false band" = CN windows shifted by +140 A (band 4001-4024, cont 4034-4050);
  Ca II K: band 3926-3941, cont 3894-3910.
- Lick definitions (pseudo-continuum line through side-band means, Worthey et al. 1994 windows): CN1 (mag, the
  second CN band 4142-4177), G4300 (CH), Mg b, Fe5270, Fe5335, Na D (equivalent widths, A).

## 6. Removing the temperature, metallicity and gravity dependence (normal stars only)
- For each index and each matching choice, fit on all measured normal stars of that choice (comparison + dose-bin
  normals): I = cubic polynomial in x + a[Fe/H] + b[Fe/H]^2 + c(logg - 4.4) + d x[Fe/H],
  with x = (teff - 5500)/1000 (teff choice) or x = (BP-RP - 0.85)/0.2 (colour choice). Least squares, 5 iterations
  of 3-sigma clipping. Residual = I - model.
- Scatter sigma(snru): 1.4826 x MAD of normal-star residuals in 5 quantile bins of snru, interpolated linearly in
  log10 snru (clamped at the ends). z = residual / sigma(snru).

## 7. "CN-strong" (fixed from normal stars alone)
- PRIMARY: z(CN3883) > 4.
- SECONDARY (reported too): residual above the 99.5th percentile of the normal-star residuals.
- Main count: k of n too-faint, K of N comparison stars, Fisher exact test (one-sided "greater" and two-sided).
- Grade: A = excess at p < 1e-6 surviving every break test; B = excess but a break test leaves doubt;
  C = not reproduced (p >= 0.01 one-sided on the primary rule, or excess explained by a break test).

## 8. Dose and direction
- DR3 depth bins: [-1.0,-0.5), [-0.5,-0.25), [-0.25,0.25), [0.25,0.5), [0.5,0.75), >= 0.75 (the last also given
  for DR4-confirmed). Up to 300 random stars per bin passing section 2 cuts (all stars if fewer), teff-choice model.
  CN-strong fraction (primary rule) and median z per bin.

## 9. Break tests (all reported as numbers)
- Same plate: up to 8 LAMOST stellar-catalogue stars on the same planid + spid, |dTeff| <= 300 K, logg >= 3.8,
  [Fe/H] > -0.4, snru >= 10; too-faint residual minus their median residual, in sigma units.
- Repeat: too-faint stars with a 2nd spectrum of snru >= 5: z of both spectra.
- False band and Ca II K; CN1, G4300, Na D, Mg b, Fe5270, Fe5335 group-median offsets (too-faint minus normal,
  in units of the normal robust scatter) with Mann-Whitney p.
- Temperature consistency: teff(spec) minus teff predicted from BP-RP and [Fe/H] (fit on normals); DR4 GSP-Phot
  teff and E(BP-RP) for too-faint vs random normals.
- CN-strong normal stars: their logg, [Fe/H], snru, subclass, and a look at the spectra.
- Others: LAMOST fibre position vs Gaia position, LAMOST class, DR4 RV vs LAMOST RV.
