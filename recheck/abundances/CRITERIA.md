# CRITERIA (fixed before any abundance value was fetched)

Written 2026-12-07 ~23:50 UTC, before any query. Changes after this point are logged at the
bottom with time and reason.

## Stars
T  = 1247688175582546688 (206.4468, +18.2512)
S1 = 817780125554614912  (139.6043, +43.5031)
S2 = 369906845803082880  (18.6927, +37.877)
S3 = 4991372058087030144 (2.8407, -44.6289)
S4 = 5040370900425205760 (21.8701, -24.0633)

## 1. Survey search
- Match by Gaia DR3 source_id where the catalogue carries it; otherwise by position,
  radius 3 arcsec (epoch differences are < 0.5 arcsec for these stars' proper motions;
  checked after the fact). A positional match counts only if the catalogue magnitude/Teff is
  consistent with the star (no brighter neighbour within 5 arcsec in Gaia).
- Every row is kept (all epochs/visits), with flags and quoted errors.

## 2. Controls (per catalogue/pipeline, per quantity)
- Same catalogue, same pipeline version, same column.
- Matched windows (primary): |Teff - Teff_star| <= 100 K (survey Teff of the star in that
  catalogue), |[Fe/H] - [Fe/H]_star| <= 0.15 dex (survey metallicity), S/N within a factor
  1.5 of the star's S/N (both directions). If fewer than 50 controls survive, widen once to
  Teff +-150 K, [Fe/H] +-0.2, S/N factor 2, and say so.
- Dwarf, normal luminosity: Gaia DR3 parallax_over_error > 10, parallax > 2 mas (d < 500 pc),
  RUWE < 1.4, and |M_G - locus(BP-RP)| < 0.3 mag where the locus is a robust (iterative
  3-sigma-clipped) linear fit of M_G vs BP-RP to the Teff/[Fe/H]-matched pool itself, with
  M_G uncorrected for extinction (all stars < 500 pc). Stars with residual > +0.5 mag
  (fainter than the locus, i.e. below the MS like the targets) form a separate
  "sub-MS control" group, used only for the artefact test.
- Pipeline flags: controls must have the element flag "good"/0 (or the catalogue's
  equivalent); the star's flagged values are reported but marked.

## 3. Outlier definition (two-sided, per test)
- Statistics reported: control median, 16th/84th percentiles, the star's percentile,
  number of controls beyond the star (same side), and
  z = (x - median) / sqrt(err_star^2 + ((p84-p16)/2)^2).
- "Outlier" (strict): empirical two-sided tail fraction p <= 0.01 AND |z| >= 3.
- "Marginal": p <= 0.05 AND |z| >= 2, not strict.
- Otherwise "normal".
- Empirical p = 2 * min(n_beyond_high+1, n_beyond_low+1) / (N_controls+1), capped at 1.
- A value with a bad pipeline flag can never be an outlier, only "flagged".

## 4. Trials
- N_tests = number of (star, catalogue/pipeline, spectrum-epoch, quantity) combinations with
  a usable value. I will report N_tests and the expected number of chance outliers:
  0.01*N_tests (strict) and 0.05*N_tests (marginal). An element is called "abnormal" for
  a star only if (a) strict outlier in at least one pipeline AND (b) the same sign is seen
  (at least marginal) in an independent spectrum, OR the strict outlier also survives a
  Bonferroni threshold p_bonf = 0.05/N_tests (limited by control-sample size; stated).
- Primary quantities (stated in advance): [C/Fe], [N/Fe], [O/Fe], [Na/Fe], [Ba/Fe],
  [Ce/Fe], [Y/Fe], [Zr/Fe], [Nd/Fe], [Sr/Fe], Li (A(Li) or [Li/Fe]); also log g,
  vsini/vbroad, activity index (e.g. LAMOST S-index/H-alpha), [alpha/M].
  Other elements are reported but counted in N_tests too.

## 5. Artefact checks for each outlier
- Trend of the quantity with S/N, Teff and log g in the control pool (Spearman rho and the
  slope); does the star's offset survive after removing the trend (residual vs the local
  linear model)?
- Pipeline flags; whether the star's labels sit near the edge of the training/grid range.
- Sub-MS control: do Teff/[Fe/H]-matched stars that lie > 0.5 mag below the locus show the
  same offset? If their median is shifted in the same direction by >= half the star's
  offset, the outlier is labelled "shared by sub-MS stars (possible luminosity/gravity
  artefact)".

## 6. Independence
- Two measurements are "independent spectra" if from different instruments or different
  observation epochs; "independent pipelines" only if no shared training labels. I state
  both separately for every pair I use.

## 7. Radii
- Teff from survey spectroscopy (median over surveys) and from colour (own relation, stated).
- Bolometric flux: own integration of the observed SED (Gaia G/BP/RP, 2MASS JHKs, AllWISE
  W1-W3 where clean) with blackbody tails at the adopted Teff; cross-check with a published
  BC_G(Teff) polynomial. Extinction assumed 0 within 100-300 pc unless a 3-D map value is
  reachable; stated.
- L = 4 pi d^2 F_bol with d = 1/parallax (zero-point corrected, Lindegren+2021 recipe if
  computable, else -0.017 mas global); R from Stefan-Boltzmann. Errors by Monte Carlo.

## 8. Helium/mass
- Use reachable published helium-enhanced isochrones/tracks (Dartmouth, Zenodo 13810675;
  others if reachable). Report Y and mass that reproduce (Teff, L) at the star's [Fe/H];
  flag any extrapolation beyond the grid in Y, [Fe/H] or age.

## 9. Time budget
- Start 23:47:26 UTC; stop collecting 02:17 UTC; hand in by 02:47 UTC.

## Change log
(none yet)
- 2026-12-08 00:55 UTC (before any verdict was written to RESULTS.md, but AFTER I had seen the
  first ASPCAP S1 numbers): the "normal luminosity" locus is changed from a symmetric 3-sigma-
  clipped linear fit on the Teff/[Fe/H]-matched pool to a main-sequence RIDGE fit (iterated
  linear fit on stars within -0.35..+0.5 mag of the current fit, started on the faint half)
  over the whole parallax-quality pool of each catalogue (BP-RP ~0.6-1.0). Reason: histograms
  showed the symmetric fit sat ~0.25 mag above the MS ridge (pulled by subgiants/binaries), so
  "dMG > 0.5" selected ordinary lower-MS stars, not sub-luminous ones. Both versions are
  reported for ASPCAP to show the effect. Windows, outlier rules and trial counting unchanged.
