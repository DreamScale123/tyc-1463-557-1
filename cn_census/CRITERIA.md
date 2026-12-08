# CRITERIA — cnclass. Stages 1-3 written 08:57-09:05 UTC 8 Dec 2026, after the gate (GATE.md) and BEFORE any Stage 1
spectrum was measured (downloads were running; no index of any new spectrum had been computed).
Anything decided later is marked POST HOC where it appears.

## Samples (`scripts/select.py`, seed 20261208; pool = bluecheck/data/pool.pkl)
"Clean row" = qual & single & [Fe/H] > -0.4 & |dT_colour| < 150 K (the project's definition). A star's offset D_star =
median D_colour over its clean rows. One spectrum per star (highest S/N) except where stated.

| set | definition | stars / spectra |
|---|---|---|
| F | clean stars with 0.75 <= D_star < 3; ALL clean spectra | 44 / 56 |
| A | clean stars with any clean row at 0.65 <= D_colour < 0.75, not in F; ALL clean spectra | 101 / 213 |
| B | random 400 clean stars, 0.55 <= D_star < 0.65 | 400 |
| Cc | random 300 clean stars, 0.45 <= D_star < 0.55 | 300 |
| N | 2,500 clean stars with |D_star| < 0.3, each matched to a randomly chosen F or A star within 100 K, 0.10 dex, S/N x/1.25 (relaxed to 150 K/0.15/1.5, then 250 K/0.25/2 if empty) | 2,500 |
| U | random 150 stars with [Fe/H] > -0.4, a row with D_colour >= 0.75, S/N > 50 and NO clean row ("unclean") | 150 |
| MP | random 200 normal-luminosity (|D| < 0.3) qual & single stars with -0.8 < [Fe/H] <= -0.45, S/N > 50 (Stage 2 comparison) | 200 |

The mission's counts (45 / 87 / 2,752 / 13,863) differ from mine (44 / 101 by "any row" or 80 by median / 3,014 / 15,480
rows-by-star) because the counting convention differs (rows vs stars, median vs any). I use star medians for binning; A uses
"any row" so that no 0.65-0.75 star is missed. Stars of A whose D_star falls below 0.65 are binned by D_star.

## Measurement (frozen: `scripts/cnmeas.py`, `scripts/zmodel.py`, unchanged since G3)
- Indices as in `cnmeas.IDX`; primary CN = CN3883 (3861-3884 / 3894-3910). Band-head step CN3883head (3872-3882 / 3885-3893).
- Reference model for EVERY index: fitted on set N (one spectrum per star) as cubic in Teff, quadratic in [Fe/H], x*m, and
  50/(S/N_g) terms; robust 4-sigma clipping; N's own residuals are out-of-fold (5-fold). Total sigma per spectrum
  sqrt(s0^2 + (k err)^2), with (s0, k) calibrated on N so that the robust sd of z is 1 in each S/N quintile.
- Stars outside the N support (Teff, [Fe/H] or S/N_g outside N's 1st-99th percentile) are flagged; they are reported but
  not counted in fractions.
- Star level: Delta = inverse-variance mean residual over the star's spectra; sigma_star = sqrt(s0^2 + (k err_comb)^2) with
  err_comb the combined measurement error (s0 is not averaged down over epochs).

## Stage 1 rules
- **CN-strong star:** Delta_CN >= +0.15 mag AND Delta_CN / sigma_star >= 3.
- **Decidable star:** sigma_star <= 0.05 mag (so +0.15 is >= 3 sigma). If the calibrated s0 on N exceeds 0.045 mag, the
  threshold becomes s0 + 0.01. Fractions use decidable stars only; the all-star z >= 3 rate is also reported.
- **CN-normal star:** Delta_CN < +0.05 and sigma_star < 0.05 (the mission's residue definition).
- Bins in D_star: |D| < 0.3 (N), 0.45-0.55, 0.55-0.65, 0.65-0.70, 0.70-0.75, 0.75-0.85, 0.85-1.00, 1.00-3.00. Per bin:
  n decidable, n CN-strong, fraction with Wilson 95% interval, median Delta and its 90th percentile.
- **Sharp onset** is declared if the CN-strong fraction rises from <= 5% to >= 30% between two adjacent bins and both
  intervals exclude each other. A logistic P(D) = f0 + (f1 - f0) / (1 + exp(-(D - D0)/w)) is fitted to decidable stars
  (D >= 0.45 plus N) and D0, w reported with bootstrap errors (descriptive only).
- **Reverse direction:** CN-strong rate among decidable N stars (Wilson interval). Each such star is listed with D_star,
  and CH, Ba, Sr, C2 z-values. "Different thing" = CH4300 z >= 3 or BaII/SrII z >= 3 or C2 z >= 3 in the majority.
- **Unclean set U:** CN-strong fraction among decidable U stars, split by each failed rule: parallax_over_error < 20;
  |b| < 10; duplicated_source; |C*| >= 3 sigma; RUWE >= 1.2; ipd_frac_multi_peak > 2; non_single_star != 0;
  |dT_colour| >= 150 K (columns joined from gravcensus lamost_proc.csv). Stars failing only |dT_colour| are reported
  separately (their spectroscopic and colour temperatures disagree).

## Stage 2 rules
- **Members:** F stars (D_star >= 0.75) that are CN-strong. A-set CN-strong stars are listed separately as "edge members".
- For each member, every index's Delta and z against the N model; RV from the header redshift of each epoch (LAMOST LRS
  precision taken as 5 km/s per epoch; spread > 15 km/s flagged); RUWE, Gaia RV, its error and amplitude (from
  gravcensus lamost_proc.csv where present); space velocity from LAMOST RV + Gaia DR3 proper motion (VizieR Harvard
  mirror, I/355) and 1/parallax; Toomre speed |v - v_LSR| < 70 km/s thin disc, 70-180 thick disc, > 180 halo. GALEX/WISE
  only if time permits.
- **What distinguishes members:** compare members with CN-normal F stars (non-members) in every quantity; a difference is
  noted only if a Mann-Whitney p < 0.01 (counting the trials).
- **Metal-poor misread test:** for Fe5270, Fe5335, Mgb, CaK the members' median z against the N model at their LAMOST
  [Fe/H]. The MP set run through the same N model with [Fe/H] set to (their [Fe/H] + 0.5) shows what a 0.5 dex misread
  looks like. Members are "not metal-poor" if their median z in Fe5270 and Fe5335 is > -1 and differs from the MP
  misread signature by > 3 standard errors.

## Stage 3: predictions, written before any Stage 2 number was seen
Quantities: CN (3883, 4216), CH, C2, Ba II, Sr II, Na D, Mg b, Fe, Ca K, H-alpha; RV spread; RUWE; kinematics; CMD offset.

| hypothesis | predicts | decisive failure |
|---|---|---|
| (a) Ba / CH dwarf (AGB mass transfer) | CH z >= 3, Ba II and/or Sr II z >= 3, CN raised; long-period SB1 (RV spread, RUWE); on or above the MS (Escorza+2019) | Ba and Sr normal AND CH normal in most members |
| (b) dwarf carbon star | C2 (4668 and/or 5165) z >= 3, CH strongly raised; metal-poor, halo/thick-disc kinematics; mostly < 5000 K | C2 and CH normal |
| (c) He- and N-rich (H-burning ashes) | CN strong, CH normal or weak (C converted to N), Na D raised (Ne-Na), Mg normal or low; Ba/Sr normal; under-luminosity ~0.24 mag per +0.1 in Y at fixed Teff (homology, Portinari+2010 eq. 1), so 1 mag needs Y ~ 0.6. Surface pollution alone (diluted) gives no luminosity change | Na normal AND CH raised; or required Y unphysical |
| (d) stripped / partly stripped star, merger product | CNO-processed surface (CN up, CH down), Na up (El-Badry+2021), very low mass for Teff; close binary: RV spread, ellipsoidal variation, high logg_spec | no close-binary signs AND CH not weak |
| (e) metal-poor star misread as near-solar | Fe5270, Fe5335, Mg b, Ca K weaker than matched normals at the LAMOST [Fe/H] (like the MP misread signature); CH weaker; hotter kinematics | Fe/Mg indices normal |
| (f) LAMOST instrumental / calibration | excess clusters by plate/spectrograph/date; repeat epochs disagree; no sharp band head (step index not raised in proportion); same-plate normals show it; tied to blue S/N | sharp heads present, repeat epochs agree, no plate clustering |
| (g) none of these | every hypothesis above fails at least one decisive test | |

A hypothesis "fits" if none of its decisive failures occurs; "partial" if some predictions hold and one fails.

## Stage 4 (written later, before its measurements; see the Stage 4 section appended below)

## Stage 4 rules (written 09:03 UTC, before any Stage 4 quantity was computed for any star; Stage 1 not yet analysed)
Question: can T, S2, S3, S4 (no blue spectrum) be classed as CN-strong / not CN-strong from other data?
A proxy is only used if it is calibrated on my own Stage 1 classification (LRS CN-strong vs CN-normal stars) and shows a
separation. For each proxy I report: member mean and scatter, non-member (CN-normal, normal-luminosity N) mean and scatter,
the separation in units of the pooled scatter, the classification accuracy (leave-one-out, members vs N), and then the
value for each of the five (S1 as a check: it must come out member-like for the proxy to be trusted).
- **P1 Gaia XP synthetic photometry** (VizieR I/360, U, B, V, I JKC; u, g SDSS). Two residuals, each fitted on decidable
  CN-normal N stars with flag = 1 and G < 15.5: (i) U-B at fixed BP-RP and [Fe/H] (quadratic in BP-RP, linear [Fe/H] and
  product); (ii) reddening-free Q = (U-B) - 0.72 (B-V) at fixed spectroscopic Teff and [Fe/H]. Members expected red
  (positive). For T and S2 LAMOST MRS [Fe/H] (-0.20, -0.25) and Teff are used; for S3/S4 (no LAMOST) the GALEX-based [Fe/H]
  of metalcheck (+0.28, -0.15) and colour Teff, with the residual reported as a function of [Fe/H] because their [Fe/H] is
  uncertain.
- **P2 Gaia DR3 GSP-Spec** (I/355/paramp): [N/Fe] where present; and the logg_GSPSpec - logg_LAMOST offset (a strong CN
  red system in the RVS window could drag the fit to giant-like gravity; this is a hypothesis to test, not assumed).
- **P3 LAMOST DR11 MRS CNN** [N/Fe], [C/Fe] (VizieR V/162/dr11sm via recheck_abund's pool and, if needed, my own query):
  member vs non-member values, then T (+0.17) and S2 (+0.51) placed on that calibration.
- A star is called "CN-strong-like" by a proxy only if the proxy separates members from N at >= 2 pooled sigma AND the
  star's value is closer to the member mean than to the N mean by >= 2 sigma of its own error. Otherwise "undetermined".

## Residue (Stage 4b)
Every F star (D_star >= 0.75, clean, near-solar) that is CN-normal (Delta_CN < +0.05, sigma < 0.05). For each: parallax/error,
RUWE, ipd, Gaia DR3 vs DR4 parallax only if obtainable without the ESA archive (else "not checked"), [Fe/H] consistency across
LAMOST epochs and Fe5270/Fe5335 z, any |z| >= 3 index, RV spread, kinematics.

## Stage 3(f) plate control (declared 09:07 UTC, before Stage 1 analysis)
For every F spectrum, up to 15 random same-plate, same-spectrograph, same-night pool spectra (qual, single, |D_colour| < 0.3,
any pool [Fe/H]); 588 spectra for 55 of 56 F spectra (`data/plate_ctrl.csv`). Measured with the identical pipeline against
the N model. (f) is supported if the same-plate controls of CN-strong F spectra have a median CN residual > +0.05 mag or
>= 20% of them are CN-strong, or if members' CN excess correlates with their plate's control median (Spearman p < 0.01).
Gaia DR4 parallax/RUWE/RV for 42 of 44 F stars and the five are on disk from gravcensus (gaiadr4.gaia_source rows,
`data/dr4_rows.csv`): used for the residue and for member RV checks. No ESA archive connection is made by this agent.

## POST HOC decisions (all made after the Stage 1-2 numbers were seen; listed in the order made)
1. **DR4 luminosity re-check** (`scripts/stage1_dr4.py`, 09:30 UTC; `scripts/stage1_dr4b.py`, 09:49 UTC). Prompted by
   seeing that CN-normal too-faint stars had large DR3 -> DR4 parallax changes. D4 = D_star + 5 log10(plx_DR4 / plx_DR3),
   with the DR4 NSS parallax used for stars whose DR4 astrometry is an NSS solution (dr4b). The CN-strong fraction is
   recomputed in D4 bins. This is a re-binning by a better distance, not a change to the CN measurement or thresholds.
2. **Gravity check of Na D / Mg b** (Stage 2, ~09:30): the slope of the Na D and Mg b residuals against LAMOST logg in N was
   used to ask how much of the members' Na/Mg excess their higher LAMOST logg could explain.
3. **Stage 4 P1 likelihood ratio** (09:45): beyond the pre-registered 2-sigma rule (which P1 fails), a Gaussian likelihood
   ratio member/N is reported per star. Descriptive only; the pre-registered verdict stays "undetermined".
4. **Stage 4 P3**: my own VizieR V/162/dr11sm query added to recheck_abund's MRS pool (allowed by the Stage 4 rule "if
   needed"), and P3 evaluated with the same 2-sigma rule as P1/P2 (members n = 5, so the separation is itself uncertain).
5. **Residue grading** (`scripts/residue_dr4.py`, 09:48): DR4 columns added to residue.csv; grade A = all_source DR4 and
   D4 >= 0.75 and inside the N support; B = survives with a caveat; X = D4 < 0.75.
6. **GALEX / WISE** (`scripts/fetch_viz2.py`, `scripts/uvir.py`): NUV - G and W1 - W2 residuals at fixed BP-RP fitted on N
   stars; members vs N compared with Mann-Whitney. Planned in Stage 2 "if time permits" but the residual model was chosen
   after Stage 2 results were known.

## Stage 1 extension N2 (written 09:56 UTC, before any N2 spectrum was selected or fetched; motivation is post hoc)
Why: with 2,225 decidable N stars the normal-luminosity CN-strong rate (2/2225) scaled to the 167k clean normal-luminosity
stars in the pool allows 41-550 such stars, i.e. as many as or more than the 27 too-faint members, and the Delta >= +0.25
rate (0/2225) allows up to ~290. So the data so far cannot say whether strong CN implies under-luminosity.
- **N2:** 6,000 random clean stars with |D_star| < 0.3, not in any other set, inside the N support (Teff 5363-6330 K,
  -0.39 <= [Fe/H] <= 0.33) and best-spectrum S/N_g >= 40 (so most are decidable); seed 20261209; highest-S/N spectrum.
- Measured with the frozen pipeline against the frozen N model (`out/calib.json`, not refitted).
- Report: decidable n; CN-strong (Delta >= 0.15, z >= 3) rate; Delta >= 0.25 rate; Wilson intervals; N + N2 combined; each
  CN-strong star with D_star, CN4216, CN head, CH, Ba, Sr, C2, Na, Mg z; scaled to the pool with the pool's S/N mix noted.
- Interpretation fixed now: if the Delta >= 0.25 rate in N+N2 has a 95% upper bound that, scaled to the pool, is below the
  number of too-faint members with Delta >= 0.25, strong CN is "mostly confined to under-luminous stars"; otherwise
  "CN-strong stars at normal luminosity may be as numerous as the under-luminous ones" and the class is defined by both.
- Stops at 12:00 UTC whatever has been fetched; the partial sample is then used as is.
7. **Within-member correlations** (10:02 UTC): Spearman of CN excess against CH, Na, Mg, D, D4, Teff, [Fe/H] among the 34
   members; the CN-CH correlation (+0.68) and the C/N budget for S1 are interpretive remarks, not tests.
8. **GSP-Spec fraction fix** (10:04 UTC): `stage4.py` computed frac(dlogg < -0.5) with stars lacking GSP-Spec in the
   denominator; fixed to stars with values (members 4/6, N CN-normal 10/212). No other Stage 4 number changed.
9. **Kinematic clustering check** (10:05 UTC): KS tests of U, V, W members vs N and the closest member pair in velocity vs
   300 random draws of N; descriptive.
10. **Normal-luminosity CN-strong stars vs members** (`scripts/compare_normal_strong.py`, 10:30 UTC): Mann-Whitney of every
    index z between the CN-strong stars of N + N2 and the 34 members, and against the members in the same CN-excess range.
    Decided after seeing (interim N2) that those stars are Na-normal.

## Lead request: two widefaint stars (POST HOC, requested by the lead; written 10:36 UTC, before fetching or measuring)
661531620508355712 (obsids 523212090, 733812090, 980008237) and 1921656402176704512 (obsid 270910180). Fetched only after the
N2 download ends (two LAMOST connections in total). Frozen pipeline (`cnmeas.py`). For each star and each assumed parameter set,
the comparison is with already-measured normal-luminosity stars of my samples (N, N2, MP; |D| < 0.3) lying within +-120 K
in Teff and +-0.15 dex in [Fe/H] of the assumed values: Delta = star's index minus the neighbours' median; sigma =
sqrt(sd_nb^2 + (k err)^2) with sd_nb the neighbours' robust scatter (1.4826 MAD) and k from `out/calib.json`; several spectra are
inverse-variance averaged first. CN-strong if Delta >= +0.15 and Delta/sigma >= 3, as in Stage 1. CN 3883 and CH 4300 reported.
- 661531620508355712: LAMOST Teff and [Fe/H] (outside the N model support, so MP neighbours carry it).
- 1921656402176704512: (i) LAMOST Teff 6364 K and [Fe/H] -0.23; (ii) its colour Teff (LAMOST Teff - 420 K), same [Fe/H];
  both reported, because the 420 K disagreement is itself unusual (it fails the project's |dT_colour| < 150 K rule).
11. **Neighbour re-check of the residue star and hot-star CH test** (10:56-10:58 UTC): 673111951850020352 (6393 K, outside the
    N support) re-measured with the lead-request neighbour method; and 21 normal reference stars at 6330-6460 K run through the
    same local-linear neighbour comparison (leave-one-out) to see whether a CH deficit of ~-0.1 mag at ~6400 K is a method
    artefact. Residue grade C added post hoc: "survives DR4 but the spectrum is not ordinary (an index at |z| >= 5 confirmed
    against same-Teff neighbours)".
