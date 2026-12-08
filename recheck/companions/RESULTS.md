# recheck_comp — independent companion re-derivation (blind)

Stars: T = 1247688175582546688, S1 = 817780125554614912, S2 = 369906845803082880, S3 = 4991372058087030144,
S4 = 5040370900425205760. Primary mass 0.9 Msun (0.5 Msun variant). Criteria fixed beforehand in CRITERIA.md;
every deviation is in LOG.md and repeated in "Deviations" below. Machine-readable numbers: results.json.

# PART A (written before opening any claims file)

## A.1 Astrometry: own fit of DR4 epoch astrometry

Data: Gaia DR4 epoch astrometry (AF1-AF9 CCD rows, used_by_agis_al = true), raw `ea_<id>.csv`; my own
5-parameter WLS fit in the local plane (scripts/astro.py, fit_real.py). The fit reproduces the catalogue parallax and
proper motions to <0.001 mas and the catalogue chi2 to <0.3% (T, S1, S2, S4) / 0.3% (S3).

| star | transits used (CCD obs) | DR4 astrometric_excess_noise [mas] | own unscaled excess noise [mas] | RUWE (DR4) | own UWE | acceleration (7-par) F, p | jerk (9-par) F, p |
|---|---|---|---|---|---|---|---|
| T  | 54 (482) | 0.023 | 0.032 | 1.049 | 1.167 | 1.05, p = 0.36 | 1.01, p = 0.41 |
| S1 | 84 (737) | 0.000 | 0.058 | 0.988 | 1.389 | 3.44, p = 0.037 | 2.13, p = 0.086 |
| S2 | 95 (834) | 0.000 | 0.000 | 1.033 | 1.071 | 0.30, p = 0.74 | 0.16, p = 0.96 |
| S3 | 91 (797) | 0.0085 | 0.014 | 1.021 | 1.098 | 0.50, p = 0.61 | 0.87, p = 0.48 |
| S4 | 76 (666) | 0.0086 | 0.011 | 1.028 | 1.057 | 3.77, p = 0.028 | 2.41, p = 0.058 |

Acceleration terms: none significant (threshold p < 1e-4; smallest p = 0.028 among 10 tests, unremarkable).
Null control (sign-flipped real residuals, 2000 per star): 0/2000 false alarms of test A2 for every star.
No DR4 non-single-star solution exists for any star (nss tables empty; non_single_star = 0).
Transit-level reduced chi2 with formal errors = 1.16-2.36, so an extra per-transit jitter s_extra (0.011-0.029 mas)
fitted on the real data is added in quadrature in test A2 (this makes A2 conservative).

## A.2 Radial velocities

Gaia DR4 epoch RVs (DataLink EPOCH_PARAMETERS_RVS_SINGLE, obtained on the 3rd data-server attempt; valid transits).
Test G1 (pre-set): 5x robust-sigma clipping, chi2 of constancy, detected if p < 1e-4.

| star | valid RVS transits | clipped | robust sigma [km/s] | median epoch error [km/s] | chi2/dof | p | DR4 summary rv_chisq_pvalue |
|---|---|---|---|---|---|---|---|
| T  | 29 | 0 | 0.74 | 1.09 | 16.6/28 | 0.956 | 0.956 |
| S1 | 32 | 0 | 0.75 | 1.56 | 11.5/31 | 0.9994 | 0.999 |
| S2 | 49 | 0 | 3.21 | 2.55 | 79.5/48 | 0.0029 | 0.0036 |
| S3 | 47 | 1 (-51.5 +- 9.8 km/s) | 1.60 | 2.03 | 43.4/45 | 0.54 | 0.061 |
| S4 | 38 | 1 (-132.9 +- 20.8 km/s) | 5.13 | 4.93 | 38.8/36 | 0.35 | 1.2e-4 |

No star is RV-variable by the pre-set test. S2 is mildly over-dispersed (p = 0.003; not significant after 5 trials,
not a detection). The S4 summary p-value (1.2e-4) is driven by the single -133 km/s point; clipped, S4 is constant.
S3 is flagged photometrically VARIABLE in DR4 (score 0.58), but its RVs are constant.

Second epochs with my own zero-point control (stars observed by both surveys):
- S1: LAMOST MRS DR9, 4 nights Jan 2019: z = -0.9 to -1.5 against Gaia (ZP -0.23 km/s, scatter 1.10 km/s, 488 control stars).
- S1: SDSS-V/APOGEE MJD 60013, v = -38.13: dv = -0.49 km/s, z = -1.11 (ZP +0.09, scatter 0.44 km/s, 268 control stars).
- S2: LAMOST MRS 2020-10-29: dv = +1.00 km/s, z = +0.99 (ZP -0.17, scatter 1.01 km/s, 498 control stars).
- T, S3, S4: no LAMOST MRS or SDSS spectrum found. SDSS BOSS: none for any star.
All second epochs agree with Gaia within 1.5 sigma. The S1 APOGEE and S2 LAMOST epochs are included in the injection
(two-epoch test, |dv| > 3 sigma); the extra S1 LAMOST nights are used only qualitatively.

## A.3 Injection-recovery: excluded period ranges

Grid: M2 = 0.05, 0.08, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2, 1.4 Msun; 81 log-spaced periods from 0.05 d to
1000 yr (step x1.218); 2000 random orientations per cell (isotropic cos i, uniform Omega, omega and phase); e = 0, 0.3,
0.6, 0.9. Post-injection statistics are exact (the linear fit makes chi2 and RSS quadratic in the photocentre amplitude;
checked against brute-force refits). A dark companion is assumed (photocentre = primary). A companion counts as
detected if ANY of: A1 (emulated RUWE >= 1.4), A2 (transit-level 7- or 9-par F-test p < 1e-4), RV G1 (p < 1e-4), or
the two-epoch test (S1, S2). Same orientations are used for all tests. Ranges are the longest contiguous run of grid
periods at or above the fraction threshold, quoted at the last passing grid point (true edge within x1.22 outward).

M2 = 0.6 Msun, M1 = 0.9 Msun, combined test (days; years in brackets):

| star | e | >=90% of orientations | >=50% of orientations | astrometry alone, 90% | RV alone, 90% |
|---|---|---|---|---|---|
| T  | 0   | 0.05 - 111,600 (306 yr) | 0.05 - 165,700 (454 yr) | 4.7 - 111,600 | 0.05 - 3,188 |
| T  | 0.3 | 0.05 - 91,630 (251 yr) | 0.05 - 165,700 | 4.7 - 91,630 | 0.05 - 2,616 |
| T  | 0.6 | 0.05 - 61,720 (169 yr) | 0.05 - 136,000 | 5.7 - 61,720 | 0.05 - 2,147 |
| T  | 0.9 | 0.05 - 50,660 (139 yr) | 0.05 - 91,630 | 10.4 - 50,660 | 0.05 - 201 |
| S1 | 0   | 0.05 - 91,630 (251 yr) | 0.05 - 165,700 | 10.4 - 91,630 | 0.05 - 1,762 |
| S1 | 0.3 | 0.05 - 75,200 (206 yr) | 0.05 - 165,700 | 10.4 - 75,200 | 0.05 - 298 |
| S1 | 0.6 | 0.05 - 50,660 (139 yr) | 0.05 - 136,000 | 12.6 - 50,660 | 0.05 - 111 |
| S1 | 0.9 | 0.05 - 41,580 (114 yr) | 0.05 - 91,630 | 22.8 - 41,580 | 0.05 - 41 |
| S2 | 0   | 0.05 - 75,200 (206 yr) | 0.05 - 136,000 | 10.4 - 75,200 | 0.05 - 1,187 |
| S2 | 0.3 | 0.05 - 75,200 (206 yr) | 0.05 - 111,600 | 10.4 - 75,200 | 0.05 - 1,447 |
| S2 | 0.6 | 0.05 - 50,660 (139 yr) | 0.05 - 91,630 | 12.6 - 50,660 | 0.05 - 1,187 |
| S2 | 0.9 | 0.05 - 41,580 (114 yr) | 0.05 - 61,720 | 27.8 - 41,580 | 0.05 - 244 |
| S3 | 0   | 0.05 - 91,630 (251 yr) | 0.05 - 165,700 | 8.5 - 91,630 | 0.05 - 2,147 |
| S3 | 0.3 | 0.05 - 75,200 (206 yr) | 0.05 - 136,000 | 8.5 - 75,200 | 0.05 - 2,147 |
| S3 | 0.6 | 0.05 - 61,720 (169 yr) | 0.05 - 111,600 | 10.4 - 61,720 | 0.05 - 1,762 |
| S3 | 0.9 | 0.05 - 50,660 (139 yr) | 0.05 - 75,200 | 22.8 - 50,660 | 0.05 - 165 |
| S4 | 0   | 0.05 - 50,660 (139 yr) | 0.05 - 91,630 | 22.8 - 50,660 | 0.05 - 201 |
| S4 | 0.3 | 0.05 - 41,580 (114 yr) | 0.05 - 91,630 | 22.8 - 41,580 | 0.05 - 201 |
| S4 | 0.6 | 0.05 - 34,120 (93 yr) | 0.05 - 75,200 | 27.8 - 34,120 | 0.05 - 41 |
| S4 | 0.9 | 0.05 - 22,990 (63 yr) | 0.05 - 50,660 | 61.3 - 22,990 | 0.05 - 23 |

(For S4 at e = 0.9 the 23-61 d gap between the single-test ranges is covered >= 90% by the per-orientation OR.)

How much eccentricity shrinks the 90% range (0.6 Msun, M1 = 0.9): the lower edge stays at 0.05 d for every star
(RV); the upper edge falls from e = 0 to e = 0.9 by a factor 2.2 (T: 306 -> 139 yr; S1: 251 -> 114 yr; S4: 139 ->
63 yr) or 1.8 (S2: 206 -> 114 yr; S3: 251 -> 139 yr). At e = 0.3 the loss is one grid step or none.

"1 day to at least a century" for 0.6 Msun at >= 90% (checked on bracketing grid points 0.95 d and 113.8 yr):
holds for T, S1, S2, S3 at every e (0-0.9); holds for S4 at e = 0 and 0.3 but NOT at e = 0.6 (93 yr) or e = 0.9
(63 yr; worst cell 69% at 114 yr). In the 0.5 Msun primary variant: S4 reaches 169/139/93/77 yr for e = 0/0.3/0.6/0.9;
the other four are equal or wider than for 0.9 Msun.

Smallest companion mass excluded at >= 90% over every grid period from ~1 d to 113.8 yr (all heavier grid masses too),
M1 = 0.9:

| e | T | S1 | S2 | S3 | S4 |
|---|---|---|---|---|---|
| 0   | 0.15 | 0.2 | 0.2 | 0.15 | 0.4 |
| 0.3 | 0.2 | 0.3 | 0.3 | 0.2 | 0.5 |
| 0.6 | 0.3 | 0.4 | 0.4 | 0.3 | 1.0 |
| 0.9 | 0.4 | 0.5 | 0.6 | 0.5 | none <= 1.4 |

(M1 = 0.5: e = 0: 0.1, 0.15, 0.15, 0.1, 0.3; e = 0.9: 0.3, 0.4, 0.4, 0.3, 1.2.) Brown dwarfs (0.05-0.08 Msun) are
excluded only below ~3-30 d (RV), except T at 0.05 Msun where the astrometric range is 111-18,900 d (e = 0).

RV fallback (summary-statistics emulation, pre-set fallback; kept for comparison in out/fractions_summary.json): same
upper edges; the S4 RV test is off there (logged rule), so S4's range starts only at 22.8 d in that mode.

## A.4 Hidden white dwarf (GALEX)

Photosphere prediction: NUV-G vs BP-RP from Gaia DR3 stars in the same GALEX fields (my own 3" cross-match, AIS rows,
reddening term 4.9 E(B-V)); control scatter 0.26-0.34 mag (24-83 stars). WD fluxes for 0.6 Msun (R = 0.0128 Rsun): at
each Teff the faintest of (a) an empirical relation from 49 real 0.55-0.65 Msun WDs (Gentile Fusillo+2021 Teff, GALEX
AIS; 9-24 kK only), (b) Tlusty NLTE DA model spectra (WDmodel grid from Zenodo, >= 16 kK, normalised to sigma T^4),
(c) blackbody. Real WD model fluxes therefore enter; band passes are top-hat approximations (SVO filter service blocked).
Hidden-WD condition: WD flux <= max(observed - predicted, 0) + 3 sigma in NUV; <= tile 5-sigma limit (or measured flux
+ 3 sigma if detected) in FUV. Tile limits are empirical: the magnitude at which the median catalogue error in that
same tile and exposure reaches 0.217 mag.

| star | NUV obs (survey) | NUV predicted | excess z | FUV | hottest 0.6 Msun WD that can hide: NUV only | NUV+FUV |
|---|---|---|---|---|---|---|
| T  | 15.79 +- 0.01 (AIS) | 15.78 | -0.02 | not detected, tile limit 20.17 (AIS 110 s) | 18,000 K | 10,000 K |
| S1 | 16.15 +- 0.004 (MIS) | 16.19 | +0.14 | not detected, tile limit 22.85 (MIS 1399 s) | 19,750 K | 8,250 K |
| S2 | no GALEX coverage | - | - | - | unconstrained | unconstrained |
| S3 | 17.93 +- 0.01 (MIS) | 17.49 | -1.34 | not detected, tile limit 21.12 (AIS 322 s) | 18,500 K | 10,750 K |
| S4 | 17.97 +- 0.03 (AIS) | 18.00 | +0.12 | detected 21.78 +- 0.30 (AIS) | 17,500 K | 12,000 K |

No UV excess for any star. A 0.6 Msun WD hotter than 8,250-12,000 K is excluded for T, S1, S3, S4 (i.e. cooling
ages below roughly 0.35 Gyr for S4 to ~1 Gyr for S1, from standard 0.6 Msun cooling tracks, quoted from memory); cooler WDs cannot be excluded by GALEX. S2 has no UV constraint at all.

## A.5 Hidden main-sequence companion (Gaia + AllWISE colours)

Control: Gaia DR3 x AllWISE stars (clean photometry) within +-0.03 mag of the target BP-RP; companion SEDs from an
empirical 40-pc main sequence; masses from Mann+2019 M_Ks (Ks-W1 approximated). Tests G-W1, G-W2, W1-W2: (a) shift of
the colour residual, (b) colours of the primary alone (observed minus companion), each |z| <= 3.

| star | observed residual z (G-W1, G-W2, W1-W2) | most massive hidden companion (shift / primary-alone) | excluded MS companions |
|---|---|---|---|
| T  | -0.16, -0.14, +0.02 | 0.34 / 0.33 Msun | 0.34 - 0.68 Msun |
| S1 | -0.82, -1.21, -0.51 | 0.34 / 0.26 | 0.35 - 0.68 |
| S2 | +0.23, +0.23, +0.02 | 0.34 / 0.36 | 0.36 - 0.68 |
| S3 | -1.00, -1.11, -0.19 | 0.35 / 0.27 | 0.36 - 0.69 |
| S4 | -1.35, -0.61, +0.73 | 0.34 / 0.27 | 0.34 - 0.67 |

Conservative statement (the more permissive test): an M dwarf up to ~0.35 Msun (0.36 for S2) can hide; ~0.36-0.68 Msun is
excluded; > ~0.68 Msun (near twins) is not testable with colours (primary-alone colour leaves the calibrated range).
Note: all five lie 0.8-1.0 mag (2.5-3.1 sigma of the control) BELOW the main sequence in M_G at their colour. That is
the opposite of what a luminous twin would do, but I did not use M_G for the limit (metallicity not matched, logged).

## A.6 Neighbours and image flags

DR3: no source within 10" of any star (S2 has a real G = 16.7 star at 12"). DR4: every source within 10" is outside
gaia_source, has spurious_class 16/20/21 and 1-4 transits, i.e. spurious detections around the bright star (closest:
T, G = 17.5 at 1.26", 1 transit). DR4 RUWE 0.99-1.05; ipd_frac_multi_peak 0 (S4: 1%); ipd_frac_odd_win 0;
ipd_gof_harmonic_amplitude 0.08-0.31; ipd_frac_high_gof 16% (T), 4% (S1), 0 otherwise; duplicated_source false.
My own CCD-level data: no blended rows; 1 multi-peak row (S4).

## A.7 X-rays (VizieR)

No counterpart in 2RXS / 1RXS (30"), eRASS1 main (15"; only S3 and S4 are in the eROSITA-DE sky), 4XMM-DR13 (10"),
CSC 2.0 / 2.1 (5"). Limits are nominal only (assumed typical survey flux limits, not position-specific upper limits): RASS
~2e-13 erg/s/cm2 and eRASS1 ~5e-14 erg/s/cm2 (0.2-2.3 keV) give L_X < ~3e29 (T) to ~2e30 (S4) erg/s for RASS and
< ~3e29-5e29 erg/s from eRASS1 for S3/S4. This rules out an accreting companion at a typical CV level, nothing more.

## A.8 Approximations and deviations (all logged in LOG.md)

- Dark companion: photocentre = primary orbit. A luminous companion reduces the photocentre signal (not modelled).
- Test A1 emulates DR4 RUWE as UWE_injected x (RUWE_DR4 / UWE_own) - a constant normalisation per star.
- Only CCD observations used by AGIS are fitted; per-transit jitter from the real fit added in test A2.
- Within-transit orbital smearing ignored (irrelevant at the amplitudes concerned).
- RV epoch test: 5-sigma MAD clipping also clips periastron spikes, which is why the epoch-mode RV range shrinks with e.
- Grid: 81 periods (CRITERIA said 60), 2000 orientations (CRITERIA said 400): denser than pre-set, same tests.
- IR control: 2MASS colours dropped from the control test (query failed); G-W1, G-W2, W1-W2 used. M_G test not used.
- GALEX: top-hat NUV/FUV bands; empirical WD relation is valid 9-24 kK only; FUV limit of S3 taken from the AIS visit.
- WD criterion: both sign conventions of (observed - predicted) evaluated, larger allowed WD flux adopted.
- Periods below ~0.3 d are physically excluded for a 0.9 Msun main-sequence star (Roche-lobe overflow); the grid
  starts at 0.05 d only as requested.
- Trial count on real data: 5 stars x (A1, A2[7-par, 9-par], G1) = 20 tests at 1e-4, plus 3 second-epoch comparisons
  at 3 sigma; no detection.

# PART B — claim-by-claim comparison with CLAIMS.md (opened only after Part A was saved)

No bug was found in Part A; Part A is unchanged. Extra checks done for Part B only (LOG.md): LAMOST DR9 LRS and DR11 MRS
(VizieR V/162/dr11sm) cones, the nominal L_X/L_bol limits (scripts/xray_ratio.py), and re-reading my own maps.
I read interaction/scripts/companion.py, short_period.py, uv_limit.py, partC_lamost.py and lam_ctrl.sh, only to
explain the disagreements in C1, C2, C3, C6 and C7.

| claim | first pass | this re-derivation | verdict |
|---|---|---|---|
| C1 0.6 Msun, circular, >= 90%: upper edge | T 443, S1 241, S2 362, S3 362, S4 131 yr | T 306, S1 251, S2 206, S3 251, S4 139 yr (true edge at most x1.22 higher: T <= 373, S2 <= 251, S3 <= 306) | NOT REPRODUCED for T, S2, S3: the claims lie beyond even my grid bracket. S1 and S4 agree within one grid step (the claims are slightly lower). "1 d to at least a century, all five, circular" IS reproduced: my worst case is S4 at 139 yr. |
| C1 >= 50% upper edge | T 666, S1 443, S2 666, S3 666, S4 241 yr | 454, 454, 372, 454, 251 yr | NOT REPRODUCED for T, S2, S3; S1 and S4 agree. |
| C1 minimum fraction below 100 yr | 99.9, 99.7, 100, 100, 97.7% | 99.6, 99.8, 99.1, 99.4, 97.5% (grid points up to 93 yr) | REPRODUCED, within 0.9 percentage points. |
| C2 0.05-1 d, companions >= 0.05 Msun excluded (T, S1, S2, S3) | yes | yes: worst-case fraction for 0.05 Msun is 98, 97, 98, 96% | REPRODUCED |
| C2 S4 | >= 0.13-0.36 Msun | >= 0.05-0.1 Msun (all >= 0.1 Msun excluded; 0.08 Msun reaches 89.8% at its worst grid period) | NOT REPRODUCED; mine is stronger. Cause: the first pass used the unclipped RV standard deviation of S4 (21.7 km/s) as its noise. That value comes from one epoch at -132.9 +- 20.8 km/s, which the Gaia pipeline flags (outlier_status 8). My pre-set 5-sigma MAD clip removes it, leaving a robust sigma of 5.1 km/s. |
| C3 0.08 Msun, >= 90% | T 1 d-107 yr; S1 1 d-71 yr; S2, S3 1 d-107 yr; S4 21 d-39 yr | T 0.05 d-77 yr (contiguous). S1: 0.05-28 d and 111 d-63 yr. S2: 0.05-19 d and 75 d-63 yr. S3: 0.05-15 d and 91 d-77 yr. S4: 442 d-35 yr. Gaps fall to 70-79% excluded. | NOT REPRODUCED. Cause: the first pass fits sinusoids at each trial period up to 4000 d, which closes the 15-110 d gap. My pre-set tests (RUWE, polynomial acceleration, RV) do not do this. It also uses an exclusion statistic, explained under C1. |
| C4 transits | 54/84/95/91/76 | 54/84/95/91/76 | REPRODUCED |
| C4 fitted excess noise | 0.020/0.029/0.020/0.011/0.024 mas | per-transit jitter 0.0197/0.0293/0.0204/0.0107/0.0238 mas | REPRODUCED |
| C4 acceleration delta-chi2 | 2.09, 6.48 (p~0.04), 0.59, 1.02, 6.99 (p~0.03) | 2.09, 6.48 (p = 0.039), 0.60, 1.02, 6.99 (p = 0.030) | REPRODUCED |
| C5 RV standard deviation | 0.94, 1.08, 4.38, 2.05, 21.7 km/s | 0.94, 1.08, 4.38 (ddof 0; 4.42 with ddof 1), 6.45, 21.7 km/s, over all valid epochs | REPRODUCED for T, S1, S2, S4. NOT REPRODUCED for S3: 2.05 km/s is the DR4 vari_rad_vel_statistics std_dev_rv over 44 selected transits; all 47 valid epochs give 6.45 km/s (2.14 after clipping the -51.5 km/s point). The S3 and S4 numbers were therefore computed inconsistently (S3 effectively clipped, S4 not). |
| C6 LAMOST shifts | T +0.61, S1 -0.94, S2 +0.68 sigma | T +0.62 (LAMOST DR11, 2023-06-01, not in DR9; my zero-point = mean of the S1 and S2 controls, an assumption). S1 -1.01 (same S/N-169 epoch; range -0.9 to -1.5 over 4 nights). S2 +0.99 sigma. | NOT REPRODUCED, for S2 only: +0.99 against +0.68 sigma. My control scatter is 1.01 km/s from 498 region stars; theirs, from Teff/[Fe/H]-matched controls, is about 1.4 km/s. T and S1 are reproduced. Every shift is below 1.5 sigma, so the conclusion is unchanged. |
| C7 hottest hidden WD | NUV: T 13.5k, S1 14.7k, S3 12.1k, S4 14.1k K. With FUV: T 10.4k, S1 11.5k, S4 11.8k K. Wording "<= ~15,000 K". | NUV only: 18.0k, 19.75k, 18.5k, 17.5k K. With FUV: T 10.0k, S1 8.25k, S3 10.75k, S4 12.0k K. | NOT REPRODUCED (numbers). Their NUV limits are about 4.5 kK colder because they allow a WD only 0.43 x the star's NUV flux (3 x 0.13 mag). My empirical photosphere prediction scatter is 0.26-0.34 mag, so I allow about 0.8-0.9 x. My FUV limits come from measured tile depths: S1 MIS 1399 s gives 22.85, where they used the 125 s exposure; S3 AIS 322 s gives 21.12, where they used a nominal 19.9. The wording "no WD hotter than about 15,000 K (four of five covered)" holds under both derivations once FUV is included; the conservative combined limit is about 12,000 K. With NUV alone it would NOT hold under mine (17.5-19.75 kK). |
| C8 MS companion | <= 0.32-0.35 Msun (G-Ks; 2,285 controls, 0.026 mag) | <= 0.34-0.36 Msun (G-W1, G-W2, W1-W2); 0.36-0.68 Msun excluded; > 0.68 Msun not testable | REPRODUCED for the hidden-mass limit (0.34-0.36 against 0.32-0.35 Msun; agreement within 0.02-0.03 Msun). COULD NOT CHECK the G-Ks control numbers, because my 2MASS control query failed. The wording "no MS companion above 0.35 Msun" overstates: near-equal-mass companions (> ~0.68 Msun) are not tested by colours, and S2 allows 0.36 Msun. |
| C9 X-rays | none; L_X/L_bol < 1.4e-4 to 9e-4 | none in 2RXS, 1RXS, eRASS1, 4XMM-DR13, CSC 2.0/2.1. Nominal L_X/L_bol < 1.4e-4 (S3, eRASS1) to 7e-4 (S2, RASS) | REPRODUCED. Both sets of limits are nominal survey depths, not position-specific. |
| C10 RUWE and neighbours | RUWE 0.99-1.05; no Gaia source within 10" | RUWE 0.988-1.049; DR3 has none within 10". DR4 has only spurious, non-gaia_source detections (spurious_class 16/20/21). | REPRODUCED |
| C11 eccentric orbits not done | - | Done here. At e = 0.9 the 90% upper edge for 0.6 Msun shrinks by x1.8-2.2: T 139, S1 114, S2 114, S3 139, S4 63 yr. S4 falls below a century from e = 0.6 (93 yr). | REPRODUCED, as a statement of scope; the gap is filled by Part A. |
| C12 internal injection check | agrees with analytic maps within 0.15 Msun at 1-3 d | my own injection is exact (brute-force refits match); I have no access to the first-pass maps to repeat its check | COULD NOT CHECK |

Why C1 and C3 differ: companion.py "rejects" an injected companion when the noncentral chi2 CDF of its signal, evaluated
at the OBSERVED delta-chi2 of the real data, is below 0.025. That is an exclusion at 97.5% confidence per test, with
four tests combined. Mine is a detection requirement at p < 1e-4 (null control: 0/2000 false alarms). The exclusion form
gains most where the observed statistic fluctuated low, and the three stars where the claims exceed mine are exactly
those: observed delta-chi2 2.09 (T), 0.59 (S2) and 1.02 (S3). For S1 and S4 (6.48 and 6.99) the two methods agree.
Both statements are legitimate, but they are different statements. Following the brief, I use the more conservative one
per star: T 306, S1 241, S2 206, S3 251, S4 131 yr (e = 0).

# PART C — email-ready sentences (most conservative of the two derivations)

1. Gaia DR4 epoch astrometry and epoch radial velocities rule out an unseen 0.6-solar-mass companion, for at least
   90% of random orbital orientations, at every period from 0.05 days to more than 130 years for all five stars on circular
   orbits. For T, S1, S2 and S3 this holds beyond a century even for eccentricities up to 0.9. For S4 it holds beyond a
   century up to eccentricity 0.3, but only to about 90 and 60 years at eccentricities 0.6 and 0.9.
   (Numbers: my e > 0 edges, scaled down by the first-pass/mine ratio where the first pass was lower: S1 x0.96, S4 x0.94.)
2. GALEX ultraviolet photometry shows no excess for T, S1, S3 or S4, which excludes a hidden 0.6-solar-mass white dwarf
   hotter than about 12,000 K in those four stars (S2 has no GALEX coverage).
3. Gaia and AllWISE colours exclude a main-sequence companion between about 0.36 and 0.68 solar masses for all five
   stars, so any hidden main-sequence companion must be an M dwarf below about 0.36 solar masses or a near-equal-mass twin.

# LIMITATIONS

- S2 has no UV data, so it has no white-dwarf temperature limit.
- The S4 exclusion range shrinks fastest with eccentricity: below a century at e >= 0.6.
- Brown dwarfs and low-mass stars (0.05-0.1 Msun) have period gaps in my maps (C3).
- Dark companion assumed: a luminous companion moves the photocentre less, so for MS companions the astrometric limits
  are optimistic. The colour test covers 0.36-0.68 Msun instead.
- Near-twins (> ~0.68 Msun MS) are not tested by colours. All five stars are 0.8-1.0 mag below the main sequence in M_G,
  which argues against, but does not exclude, a luminous twin (metallicity unknown).
- Periods below ~0.3 d are physically impossible for a 0.9 Msun dwarf (Roche lobe); the grid goes to 0.05 d only on request.
- Range edges are quoted at the last passing grid point (step x1.22), so they are conservative by up to one step.
- GALEX bands are top-hats. The empirical WD calibration covers 9-24 kK. The Tlusty fluxes are normalised to sigma T^4.
  At each Teff the faintest of the three WD predictions is used.
- The X-ray limits are nominal survey depths.
- The S1/S2 second-epoch zero points come from region controls, not Teff/[Fe/H]-matched controls.
- The RVS epoch RVs come from the Gaia data server (DR4 DataLink). Three probes were needed, at least 20 min apart.
