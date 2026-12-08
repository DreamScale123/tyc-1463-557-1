# recheck_abund — blind re-derivation of the abundance / helium / class results for five sub-luminous G dwarfs

Agent: recheck_abund. Start 2026-12-07 23:47 UTC. Part A written 2026-12-08 ~00:15 UTC by the system clock [corrected 00:22 UTC: the
original text said ~02:10, a mis-estimate of elapsed time; see LOG.md], BEFORE opening
`CLAIMS.md` or any first-pass file. Criteria: `CRITERIA.md` (fixed before any query;
one logged change, see its change log). Every number below was fetched and computed by me; scripts in `code/`,
raw query outputs in `q/`, downloads in `dl/` (untrusted data, read with `python3 -I`).

## Prior work and what is new here
I did not search for a paper on these five stars (my task is a re-check, not discovery). SIMBAD/literature
classes are covered in A6. What is new: a matched-control test of every survey abundance of the five stars,
including two LAMOST pipelines and the original SPCANet catalogue that the first pass may not have used.

---------------------------------------------------------------------------------------------------------
# PART A (blind)

## A1. Which surveys hold the five stars (searched by Gaia DR3 ID where possible and by position, 3–4")

| Star | Spectra found | Not found in |
|---|---|---|
| T (1247688175582546688) | LAMOST DR11 MRS: 1 coadd, 2023-06-01, S/N 187 (CNN + LASP); Gaia DR3 GSP-Spec; Gaia DR4 ap_rvs/ap_chem | LAMOST LRS (DR10 v2.0, DR11 v1.0 cone search), SDSS-V DR19 MWM APOGEE and BOSS, APOGEE DR17, GALAH DR4, RAVE DR6 (III/283), all J/ApJS, J/ApJ, J/AJ, J/A+A catalogues with abundances |
| S1 (817780125554614912) | SDSS-V DR19 MWM APOGEE: 1 visit, apo25m, MJD 60013 (2023-03), S/N 124 (ASPCAP, The Payne, AstroNN, APOGEENet, all Astra 0.6.0); LAMOST LRS 2018-01-05, S/N_g 230 (LASP); LAMOST MRS 2019-01-12/26/27/28 (DR11 CNN+LASP, 4 coadds; SPCANet DR7, 6 spectra; DR8-MRS abundance catalogue J/ApJS/266/40, 4 spectra; Ba from MRS DR9 J/ApJS/278/23; Li J/ApJS/271/58 and J/ApJ/914/116); Gaia DR3/DR4 GSP-Spec | APOGEE DR17, MWM BOSS, GALAH DR4, RAVE |
| S2 (369906845803082880) | LAMOST DR11 MRS: 1 coadd, 2020-10-29, S/N 107; Gaia DR3/DR4 GSP-Spec (flagged) | LAMOST LRS, APOGEE (DR17, DR19), BOSS, GALAH DR4, RAVE |
| S3 (4991372058087030144) | Gaia DR3/DR4 GSP-Spec only (flagged) | LAMOST, APOGEE, BOSS, GALAH DR4, RAVE |
| S4 (5040370900425205760) | Gaia DR4 GSP-Spec only (flagged) | same as S3 |

Gaia-ESO: no match in any J/A+A table returned by the position sweep (sweep of J/A+A, J/MNRAS sections
completed for all stars except where noted in LOG.md). Gaia DR4 ap_chem gives no [N/Fe], [C/Fe] or [Ce/Fe]
for any of the five. So: **carbon/nitrogen exist only for S1 (APOGEE + LAMOST MRS), S2 (LAMOST MRS) and T
(LAMOST MRS). S3 and S4 have no C, N, O, Na or s-process measurement in any catalogue I could reach.**

Other per-star quantities (raw values, flags in `q/`):
- Rotation/broadening: S1 ASPCAP vsini 1.5 km/s (31st pct of controls), Gaia DR3 vbroad 9.6±4.5; one LAMOST
  MRS LASP vsini 27±11 km/s (single epoch, J/ApJS/271/4; other epochs give none). T Gaia vbroad 12.8±4.7.
- RV stability: S1 APOGEE −38.13 (2023), Gaia DR3 −38.22±0.26 (30 transits, chi2 p=0.92), MRS −38.3…−41.2
  (2018–2019, 20 exposures); LAMOST LRS −49.5±3.5 (2018, LRS zero-point issues not checked). Gaia DR3 RV
  chi2 p-values: T 0.32, S2 0.33, S3 0.74 (S4 n/a). No RV variability detected.
- Activity: Gaia DR3 Ca-IRT activity index T 0.0219, S1 0.0196, S3 0.0009 nm; LAMOST LRS "Act=N" for S1
  (J/ApJS/271/60). Not control-tested (time).
- Gravity: see A2; pipelines disagree strongly for S1 (SPCANet 4.02–4.24, ASPCAP 4.37, LAMOST LRS 4.47,
  DR11-CNN 4.44–4.57, Gaia GSP-Spec DR3 3.14 flagged).
- S3 is flagged VARIABLE in Gaia DR3 but also appears in the Gaia spurious-signal table (J/A+A/674/A25);
  S4 classed non-variable in ZTF (J/A+A/705/A247).
- Lithium (S1): A(Li)=1.6 flagged as limit (Lim=1) in LRS catalogue; 1.46±0.20 and 1.70±0.21 in MRS
  (J/ApJ/914/116). Not testable against detections-only controls; typical for an old solar-type star.

## A2. Control-sample tests (criteria in CRITERIA.md)
Controls: same catalogue and column; Teff ±100 K, [Fe/H] ±0.15, S/N within ×1.5 of the star's (never widened);
Gaia DR3 parallax/σ>10, parallax>2 mas, RUWE<1.4 (RUWE not available for the APOGEE pools: not applied there);
"normal luminosity" = |M_G − ridge(BP−RP,[Fe/H])| < 0.3 mag, ridge fitted per catalogue (see change log);
one spectrum per control star. Full table: `abundance_tests.csv` (120 tests).

**Trials.** 119 usable tests (+1 Li, not testable; +3 with no controls) [corrected 00:22 UTC: the Li row had been
counted as a test and labelled OUTLIER in the csv; bug fixed in code/compile.py]. Expected chance: 1.2 strict,
6.0 marginal. Observed: 28 strict, 17 marginal. Bonferroni threshold 4.2e-4 is below the smallest p reachable with most control
sets (p_min = 2/(N+1) ≈ 4e-4–1e-3), so "abnormal" must rest on the independent-spectrum rule.

Star dMG relative to the ridge: S1 +0.92 (ASPCAP pool), +0.96–1.08 (MRS pool); S2 +0.88; T +0.89.

### S1 carbon and nitrogen (the core result)
| Spectrum | Pipeline | [C/Fe] star (control median [16,84]) | pct / controls above | [N/Fe] star (median [16,84]) | pct / above |
|---|---|---|---|---|---|
| APOGEE 2023 | ASPCAP | +0.44±0.03 (−0.05 [−0.13,+0.03]) | 100 / 0 of 2869 **OUTLIER** | +0.83±0.02 (+0.10 [+0.02,+0.22]) | 99.6 / 5 of 1297 **OUTLIER** |
| same | AstroNN | +0.24 (−0.06 [−0.11,−0.01]) | 100 / 0 of 4689 **OUTLIER** | +0.46 (+0.03) | 99.2 / 38 of 4689 marginal |
| same | The Payne | +0.11 (−0.03 [−0.15,+0.07]) | 90.5 / 248 normal | +1.13 (−0.30 [−1.01,+0.19]) | 98.4 / 41 marginal |
| LAMOST MRS 2019 ×4 | DR11 CNN (APOGEE labels) | +0.24, +0.24, +0.31, +0.27 (≈0.00 [−0.04,+0.04]) | 100 / 0 in all 4 **OUTLIER** | +0.43, +0.49, +0.34, +0.43 (≈0.00–0.05) | 99.7–99.98 / 1–10 **OUTLIER ×4** |
| same nights ×6 | SPCANet (Wang+2020, APOGEE-Payne labels) | −0.07…+0.02 (+0.13–0.16) | 2–14 (low side) normal/1 marginal LOW | +0.18…+0.25 (+0.18–0.20) | 30–98 normal (1 marginal) |
| same nights ×4 | DR8-MRS catalogue J/ApJS/266/40 | +0.04…+0.14, **flagged** (f=1) | not testable (≤9 unflagged controls) | — | — |

Other S1 elements: [O/Fe] normal in ASPCAP (32 pct), Payne, AstroNN, SPCANet. [Ce/Fe] ASPCAP −0.17 (33 pct,
normal). [Nd/Fe] ASPCAP +0.25 (96 pct, normal). [Ba/Fe] MRS DR9 −0.21 (1.5 pct, **marginal LOW**). [Na/Fe]
ASPCAP +0.70 (99.6 pct, but z=1.85 because the control Na scatter is ±0.36 → normal by criteria), AstroNN 99.2
pct (normal), Payne normal, DR8-MRS +0.01 (normal). Mg/Si high and Ca low appear only in DR11-CNN (Si strict
in 4/4 epochs, Ca strict low in 2) and not in ASPCAP (Mg 84 pct) or SPCANet → a sign that the CNN's whole
label vector moves for this spectrum. Gravity: SPCANet logg is a LOW outlier in 5/6 spectra (4.02–4.17 vs
4.37–4.42), DR11-CNN logg high (89–99.8 pct), ASPCAP normal (73 pct).

Joint rarity: among 17,771 normal-luminosity ASPCAP pool stars (5556–5956 K, −0.43…+0.07) only 1 has
[C/Fe]>+0.4 and [N/Fe]>+0.7 together.

### S2 and T
- S2, DR11 CNN only (1 spectrum): [C/Fe] +0.22 (median +0.01, 1 of 2110 above) **OUTLIER**; [N/Fe] +0.51
  (median −0.01, 0 of 2110) **OUTLIER**; [Ca/Fe] marginal low; logg_cnn 4.60 marginal high. No second spectrum
  or pipeline exists → **not "abnormal" under my pre-set rule** (unconfirmed single-pipeline outlier).
- T, DR11 CNN: [C/Fe] +0.06 (73 pct) normal; [N/Fe] +0.17 (97.6 pct, p=0.051, z=2.86) normal by the rule
  (at the marginal boundary); all other elements normal; logg_cnn 4.60 and logg_lasp 4.66 marginal high.

### Artefact checks
- Trends: after a linear model in Teff, logg, [Fe/H], S/N fitted to controls, S1 residuals stay extreme
  (ASPCAP C +0.50 vs ±0.07; N +0.70 vs ±0.10; DR11-CNN C +0.27…+0.31 vs ±0.03; S2 N +0.55 vs ±0.07).
  Spearman |rho| ≤ 0.2 for C,N against S/N and logg in the ASPCAP pool.
- Flags: S1 ASPCAP element flags all 0; result_flags=1568 with flag_warn=True (I could not decode the bits;
  92% of normal controls also carry flag_warn). DR8-MRS carbon flagged for S1.
- Grid edge: ASPCAP grid apo25m_b_GKd; S1's Teff/logg are interior. Not checked for the CNNs (no grid).
- Sub-MS controls: truly sub-luminous stars (dMG>0.5) are rare in every pool (0–6 in the matched windows).
  ASPCAP: 6 matched sub-MS controls have [C/Fe] −0.38…+0.11; one (Gaia DR3 4266623398067417600, dMG +0.84)
  has [N/Fe] +0.87 with [C/Fe] −0.38; whole-pool sub-MS (61 stars): median [C/Fe] −0.05, [N/Fe] +0.18. So
  sub-luminosity per se does not produce S1's high carbon in ASPCAP. The test has little power (6 stars).
- Independence: see A3. The two "independent spectra" for S1 (APOGEE 2023, LAMOST MRS 2019) do not share a
  spectrum, but the LAMOST CNN labels are trained on APOGEE labels, and a second APOGEE-trained network
  (SPCANet) on the very same LAMOST spectra gives normal carbon and nitrogen.

**Verdict under the pre-set rule:** S1 carbon and nitrogen are "abnormal" (strict outlier in ASPCAP and
DR11-CNN on independent spectra, same sign), with the strong caveat that 2 of 5 testable pipelines (The Payne
for C; SPCANet for C and N) do not reproduce the excess on the same data. S2: single-pipeline C/N outlier,
unconfirmed. T: normal. S3, S4: no data. O, Ce, Nd, Na normal for S1; Ba marginally LOW.

## A3. Features used for C and N, and independence
- APOGEE ASPCAP (H band, 1.51–1.70 µm): C from CO (and atomic C I where present), N from CN, O from OH
  (APOGEE DR16/DR17 ASPCAP papers, Jönsson et al. 2020; Holtzman et al.; I did not re-read them this session —
  stated from knowledge). At 5750 K in a dwarf, CO/CN/OH are weak; ASPCAP fits [C/M] and [N/M] as atmospheric
  dimensions (S1: c_m_atm +0.45, n_m_atm +0.83). The Payne and AstroNN use the same spectrum; AstroNN is
  data-driven, trained on APOGEE labels. They are three readings of ONE spectrum.
- LAMOST DR11 MRS CNN: "label-transfer method based on a convolutional neural network with both B and R band
  spectra … the labels of the training samples were employed from APOGEE … uncertainties … not published …
  results … only statistically significant" (LAMOST DR11 v1.0 MRS data description, read this session). The
  MRS windows are 4950–5350 Å and 6300–6800 Å: they contain the C2 Swan 5165 Å region but no usable CN band at
  R≈7500, so the CNN's [N/Fe] cannot come from N features directly; it is inferred from learned correlations
  with APOGEE labels (my reading of the wavelength coverage, not a statement in the doc).
- SPCANet (Wang et al. 2020, arXiv:2001.03470, read): CNN on LAMOST MRS DR7, trained on APOGEE-Payne
  (Ting et al. 2019) labels, quoting [C/H],[N/H] precision 0.06–0.12 dex.
- Independence summary for S1: spectra independent (APOGEE 2023 vs LAMOST 2019); training labels shared
  (both LAMOST networks learned APOGEE label scales); the LAMOST results conflict with each other on the same
  spectra. Not two independent abundance analyses.

## A4. Radii (own SED integration; `q/radii.json`)
Own colour–Teff relation fitted to 11,454 normal-luminosity APOGEE-DR19 dwarfs within 300 pc
(Teff = 7357.5 − 2462.8 C + 599.8 C² + 951.2 F − 1130.8 F·C, C=BP−RP, F=[Fe/H]; σ=82 K).
F_bol: trapezoid over BP, RP, J, H, Ks, W1–W3 with Planck tails (blue tail ≈24% of F_bol; this is the
largest approximation); cross-check with the Andrae+2018 BC_G polynomial agrees within 2%. Extinction 0
(σ_E(B−V)=0.01; 0.03 for S2), parallax zero point −0.025±0.015 mas, 2% zero-point systematic. Monte Carlo.

| Star | d (pc) | M_G | Teff colour (K) | L (Lsun) | R (Rsun) | R with spectroscopic Teff |
|---|---|---|---|---|---|---|
| T | 98.2 | 5.62 | 5764 [5679,5848] | 0.433±0.012 | 0.660±0.019 | 0.675 (5689 K) |
| S1 | 145.7 | 5.39 | 5820 [5737,5904] | 0.528±0.013 | 0.715±0.020 | 0.720 (5795 K) |
| S2 | 204.2 | 5.67 | 5751 [5664,5842] | 0.412±0.018 | 0.648±0.019 | 0.666 (5663 K) |
| S3 | 199.7 | 5.54 | 5747 [5666,5832] | 0.464±0.012 | 0.687±0.019 | 0.689 (5735 K) |
| S4 | 287.8 | 5.55 | 5817 [5730,5905] | 0.452±0.012 | 0.662±0.019 | 0.721 (5550 K, poor) |

A normal [Fe/H]≈−0.2 dwarf at 5750 K has R≈0.9–1.0 Rsun and L≈0.8–1.0 Lsun; these are ~0.65–0.72 Rsun and
about half that luminosity.

## A5. What each reading predicts for log g (g = G M / R², R from A4)
| Reading | Mass | log g T / S1 / S2 / S3 / S4 |
|---|---|---|
| (a) normal-mass star at this R | 0.90–0.95 | 4.75–4.78 / 4.68–4.71 / 4.77–4.79 / 4.72–4.74 / 4.75–4.77 |
| (b) He-rich low-mass star (Dartmouth fit below) | 0.52–0.70 | 4.51–4.64 / 4.45–4.57 / 4.53–4.66 / 4.48–4.61 / 4.51–4.64 |
| (c) stripped star / proto-He-WD | 0.15–0.30 | 3.98–4.28 / 3.91–4.21 / 3.99–4.29 / 3.94–4.24 / 3.97–4.27 |
| (d) normal star, wrong distance (R≈0.95, needs d ×1.4) | 0.92 | ≈4.45 (excluded: parallax/σ = 300–620, RUWE 0.92–1.13) |
Observed spectroscopic log g: T 4.52 (GSP-Spec), 4.60–4.66 (LAMOST MRS); S1 4.37 ASPCAP, 4.47 LRS, 4.39–4.57
MRS, 4.02–4.24 SPCANet; S2 4.50–4.60 MRS. Spread between pipelines (0.3–0.5 dex for S1) exceeds the
separation between (a), (b) and (d); only (c) at ≤0.2 Msun is disfavoured, and only if SPCANet is ignored.

**Helium.** Grid: Dartmouth isochrones on Zenodo 13810675 (built for ω Cen with a C+N+O–[Fe/H] relation;
[Fe/H]=−0.25 and −0.50; [α/Fe]=+0.2/+0.4; Y=0.309 (0.285 at −0.5) and 0.40; ages 5–15 Gyr). At each star's
Teff and L, linear interpolation in Y between the two files (`q/helium.json`, [α/Fe]=+0.2):
- [Fe/H]=−0.25: Y_req = 0.40–0.43 (5 Gyr), 0.43–0.47 (8 Gyr), 0.45–0.48 (10 Gyr); M = 0.52–0.70 Msun.
  S1 (5 Gyr) is the only case inside the grid (Y=0.400); all others are EXTRAPOLATED beyond Y=0.40
  (by 0.00–0.08). Errors: ±0.01 from L, ±0.03–0.04 from Teff (±85 K).
- [Fe/H]=−0.50 gives Y_req lower by ≈0.02–0.03.
- Caveats (important): (i) the grid's Z is 0.035–0.040 at [Fe/H]=−0.25 because of the ω Cen CNO enhancement,
  3–4× the Z of a normal-CNO star at this [Fe/H] (≈0.010). [CORRECTED 00:28 UTC, after opening the claims — the
  original text said "higher Z already lowers L at fixed Teff, so for normal-CNO stars the required Y is probably
  HIGHER". That sign is contradicted by the grid itself: at 5764 K and 5 Gyr the primordial-Y main sequence has
  logL −0.224 (Z=0.008, [Fe/H]=−1.0), −0.169 (Z=0.024, −0.5), −0.167 (Z=0.040, −0.25), i.e. L at fixed Teff does
  not fall with Z (`code/partB/b_helium_Z.py`, `q/partB_helium_Z.json`). Fe and CNO change together in these files,
  so the CNO-only effect cannot be isolated; the expected sign (metal-rich MS brighter at fixed Teff) would make
  the required Y for a normal-CNO star somewhat LOWER, by an amount this grid cannot give. The empirical-baseline
  scaling in (iv), which uses only the grid's slope dlogL/dY, gives Y≈0.43–0.49 and is the less grid-dependent
  number.] (ii) [α/Fe]=+0.2 vs ≈0 observed; (iii) no ages
  <5 Gyr (younger stars would need less Y); (iv) no second grid reachable in time — the cross-check is only the
  scaling ΔlogL/ΔY ≈ −1.6 to −1.9 dex per unit Y at fixed Teff from this grid, i.e. ≈1 mag below the MS needs
  ΔY ≈ +0.2 relative to a normal star (Y≈0.27) → Y≈0.45–0.5.
- Most helium-rich populations known (read this session): ω Cen blue MS, "greatly enhanced helium", bMS less
  metal-poor by 0.3 dex than rMS (Piotto+2005, astro-ph/0412016; bMS [Fe/H]≈−1.3 from knowledge, Y≈0.38–0.40
  quoted widely, not re-read); metal-rich ω Cen giants Y≈0.375–0.445 from MgH (Hema+2020, arXiv:2005.06807);
  NGC 2808 populations ΔY up to ≈0.13 above primordial (Milone+2015, arXiv:1505.05934), [Fe/H]≈−1.1. All
  are globular-cluster populations at [Fe/H] ≲ −0.7. **The required Y≈0.40–0.48 at [Fe/H]≈−0.2 equals or
  exceeds the most helium-rich populations known, at ~10× higher metallicity than any of them.**

## A6. Classes of star below the MS at F/G/K colours, or products of binary interaction
| Class | Defining observables (citation) | Compatible with the five? |
|---|---|---|
| Metal-poor subdwarfs (sdG) | [Fe/H] ≲ −1, halo/thick-disc kinematics (textbook; not re-read) | No: [Fe/H] −0.3…+0.15, thin-disc orbits (Zmax 0.25–0.85 kpc, e 0.04–0.16; J/A+A/669/A104) |
| ω Cen / NGC 2808-like He-rich MS, GC escapees | He-rich, N-rich, C- and O-poor, Na-rich, metal-poor (Piotto+2005; Milone+2015); N-rich field stars are mostly GC escapees with no [C/Fe] enhancement and no Ce–N correlation (Yang+2026, arXiv:2608.03288) | No: metallicity too high, S1's O normal and C HIGH (GC pattern has C low) |
| Proto-He-WD / pre-ELM ("Birth of the ELMs") | Below MS, Teff 4700–8000 K, P<6 h, large ellipsoidal variability, M≈0.15 Msun, Roche-filling, mostly mass-transferring (El-Badry+2021, arXiv:2108.04255) | No for S1/T (RV constant at ~1 km/s over years; ASPCAP vsini 1.5; log g ≥4.4 in most pipelines); not tested for S3/S4 light curves |
| Barium / CH dwarfs (AGB mass transfer, WD companion) | [s/Fe] ≳ +1 with [C/Fe] +0.3…+0.7 at disc metallicity (arXiv:2402.14709); Gaia astrometric WD+MS binaries at ~1 AU (Rekhi+2026, arXiv:2509.13413; Yamaguchi+, arXiv:2512.07972) | No for S1: Ce normal (33 pct), Ba marginally LOW (1.5 pct); Gaia non_single_star=0 for all five |
| Dwarf carbon stars / CEMP-s | C2/CH bands, mostly metal-poor, s-rich (arXiv:2512.07972 notes CEMP-s link at low [Fe/H]) | No (near-solar [Fe/H], s-process normal) |
| Blue stragglers / blue lurkers / yellow stragglers / sdB / sub-subgiants / red stragglers | Taxonomy of first-stage binary products (Mathieu & Pols 2025 ARAA, arXiv:2509.20531): all lie ON or ABOVE/redward of the MS; sub-subgiants are redder than the MS and fainter than subgiants, ≥58% X-ray active (Geller+2017, arXiv:1703.10167) | No: none of these lies below the MS at G colours |
| Normal star, wrong distance / blend | Parallax error, RUWE>1.4, ipd_frac_multi_peak>0 | No: parallax/σ 300–620, RUWE 0.92–1.13, ipd_frac_multi_peak 0 |
| Normal star, wrong Teff (really a K dwarf) | colour and spectra would disagree | No: colour Teff (own relation) and 6+ spectroscopic Teffs agree at 5650–5850 K |
| Grey circumstellar extinction (edge-on disc, dipper) | Dimming without reddening, IR excess, variability | No IR excess to W3 (K−W3 ≈ 0.0–0.2); S3 Gaia "VARIABLE" flag is in the spurious-signal table; not excluded at the 0.1-mag level for S3/S4 |
| Magnetic/spotted stars | Radius INFLATION (brighter at fixed Teff) | Wrong sign |
| Single star with high-opacity / CNO-rich composition | [CORRECTED 00:28 UTC: original entry claimed "higher Z at fixed Teff lowers L (Dartmouth Z=0.04 baseline sits 0.17 dex below a solar-Z model)". The 0.17-dex offset is the grid at [Fe/H]=−0.25/Y=0.309 vs the Sun, not a Z effect: the lower-Z files of the same grid are fainter still at fixed Teff (see helium caveat (i))] | No: extra CNO does not lower L at fixed Teff in this grid (sign wrong or effect ~0); it cannot produce the 0.3 dex deficit. Original verdict "Partly" withdrawn |
I found no published class matching all observables (near-solar [Fe/H], thin disc, slow rotation, no RV
variability, ~1 mag below the MS at G colours). Not read this session (time): literature on YSOs seen in
scattered light, and any paper specifically on these five stars.

## Limitations of Part A
- VizieR position sweep: J/ApJS, J/ApJ, J/AJ, J/A+A done for all 5; J/MNRAS and later sections were still
  running at write-up (see `q/vz_sweep.log`).
- LAMOST DR8-MRS pool truncated at 200,000 rows (catalogue order). RUWE not available in APOGEE pools.
- Activity indices and Gaia vbroad not control-tested. Li not testable (limit vs detections).
- Helium: one grid only, CNO-enhanced, extrapolated in Y for 4 of 5 stars at ≥8 Gyr.
- Locus definition changed once (logged); ASPCAP verdicts identical under both definitions
  (`q/res_aspcap_S1_oldlocus.json` = first run, C 0/2489 above, N 3/1201 above).

---------------------------------------------------------------------------------------------------------
# PART B — claim-by-claim comparison with `CLAIMS.md` (opened 00:16 UTC)

Rules followed: Part A was not revised except for logged bug fixes (Li test; header time; the sign of the Z
caveat in A5/A6, see LOG.md). Everything in this Part that is new is **non-blind** and labelled "supplementary";
scripts in `code/partB/`, outputs `q/partB_*.json`. First-pass file read only to explain disagreements:
`interaction/RESULTS.md` (control windows for T; definition of "below the line").

| Claim | Verdict | First pass | Mine | Likely reason for any difference |
|---|---|---|---|---|
| A1 S1 LAMOST CNN C | **REPRODUCED** | [C/Fe] +0.268 (4 epochs 0.24–0.31), ctl median +0.026, 100th | +0.268 on 2019-01-12 (epochs +0.238/+0.238/+0.312/+0.268), ctl medians −0.003…+0.009, 100th in all 4 (0 of 2,276–4,805 above) | +0.268 is the 2019-01-12 epoch value; control medians differ by 0.02–0.03 (windows) |
| A1 S1 LAMOST CNN N | **REPRODUCED** | +0.428, 99.5th | +0.428 (2019-01-12; epochs 0.34–0.49), 99.7–99.98th (1–10 above) | — |
| A1 S2 LAMOST CNN C, N | **REPRODUCED** | C +0.219 100th; N +0.513 100th | C +0.219, 99.95th (1 of 2,110 above); N +0.513, 100th (0 of 2,110) | One spectrum, one pipeline in both analyses |
| A1 T LAMOST CNN C, N | **Values REPRODUCED, percentiles NOT REPRODUCED; verdict "normal" agrees** | C +0.059 58th; N +0.170 87th | C +0.059 73rd; N +0.170 97.6th (p=0.051, z=2.9; 16 of 662 above) | First pass widened T's windows to ±200 K, ±0.2 dex, S/N ×2 (interaction/RESULTS.md); mine were not widened (662 controls). With narrow windows T's N sits at the marginal boundary |
| A2 S1 ASPCAP/AstroNN raw values | **REPRODUCED exactly** | C_H +0.256±0.033, N_H +0.651±0.016, Fe_H −0.183, O_H −0.216, Ce_H −0.350, Na_H +0.518; AstroNN C +0.165, N +0.384, Fe −0.075; Teff 5756, logg 4.366, vsini 1.51 | identical (my [X/Fe]: C +0.439, N +0.834, O −0.033, Ce −0.167, Na +0.702; AstroNN C +0.241, N +0.460) | — |
| A2 percentiles | **REPRODUCED** (supplementary: first-pass control definition re-applied to my pool) | C 100.0 (one ctl at/above), N 99.2, Ce 35.7, O ~35, Na 97.0; AstroNN C 99.9, N 99.3 | First-pass definition, apo25m SDSS-V spectra (4,451 stars): C 100.0 (0 at/above), N 99.17, Ce 35.6, O 34.9, Na 98.8. My own criteria: C 100 (0/2,869), N 99.6, O 32, Ce 33, Na 99.6 (normal by z), AstroNN C 100 (0/4,689), N 99.2 | Na 97.0 vs 98.8 and "one control at/above" vs 0: pool/flag details. Telescope/release mixing in my pool does not matter (apo25m-only and SDSS-V-only subsets give the same) |
| A2 wording "S1 reads high in C and N in two independent survey spectra … with O and Ce normal" | **NOT REPRODUCED as worded** | as quoted | Numbers hold, and the two spectra are independent (APOGEE 2023 H band, LAMOST 2019 optical). But the readings are not independent analyses: AstroNN is trained on ASPCAP labels, the LAMOST CNN on APOGEE labels; two analyses not tied to ASPCAP labels do NOT find the carbon excess on the same data (The Payne on the APOGEE spectrum: [C/Fe] +0.11, 90th pct; SPCANet on the same four LAMOST nights, six spectra: [C/Fe] −0.07…+0.02, 2–14th pct; [N/Fe] 30–98th) | First pass did not use SPCANet or The Payne. "some 5,500 comparison dwarfs" applies to C only; N has ~1,300–2,000 unflagged controls |
| A2 wording "S2 reads the same in LAMOST; TYC 1463-557-1 is normal" | **REPRODUCED with qualification** | — | S2: one spectrum, one pipeline, no second check possible. T: normal, but N at 97.6th pct under narrow windows | — |
| A3 trials | **REPRODUCED in substance (different test sets)** | 90 tests, 21 outliers (<1st or >99th), 1.8 expected; unexplained: C and N in S1 and S2 | 119 tests, 28 strict (p≤0.01 & |z|≥3) + 17 marginal, 1.2/6.0 expected. Besides C and N, consistent non-random outliers remain: S1 CNN [Si/Fe] high (4/4 epochs), [Ca/Fe] low (2 strict), SPCANet log g low (5/6) | Different pipelines/criteria; I count 4 LAMOST epochs separately |
| A4 "ordinary sub-luminous (metal-poor) stars read LOWER in C and N in the same LAMOST catalogue" | **PARTLY REPRODUCED** (supplementary) | lower C (−0.02…−0.07) and N (−0.05…−0.07), 0.5–1.3 mag below the pool median | Stars >0.5 mag below a solar-metallicity locus (887 stars, median [Fe/H] −0.33): C median +0.004 vs +0.006 (not lower), N −0.029 vs +0.031 (lower by 0.06). Near-solar ([Fe/H] −0.5…+0.1) stars >0.5 mag below the metallicity-aware ridge: only 5 (3 beyond 0.7 mag): C +0.01, N +0.15 median, none with C>0.2 or N>0.3 | Their "line" has no [Fe/H] term, so their sub-luminous sample is mostly metal-poor stars; the relevant comparison (near-solar, truly sub-luminous) has only 3–5 stars. Among 21,251 normal near-solar dwarfs at 5500–6000 K none has C>0.2 and N>0.3 together; S1 (4 epochs) and S2 do |
| A5 vbroad | **REPRODUCED** (supplementary) | S1 vbroad 9.3 km/s, 37th pct | DR4 vbroad 9.30±1.58 (9 transits); 38.7th pct of 12,353 DR4 normal-luminosity stars of similar colour and G_RVS. DR3 value 9.59±4.47 (66th pct in DR3). ASPCAP vsini 1.5 (31st pct) | DR4 vs DR3. Either way no spin-up |
| A6 radii | **REPRODUCED** (within 1σ–2σ) | T 0.68 (L 0.42, 5640 K); S1 0.72 (0.53, 5807); S2 0.65 (0.39, 5652); S3 0.71 (0.46, 5626); S4 0.74 (0.47, 5548) | With spectroscopic Teff: T 0.675 (0.433, 5689); S1 0.720 (0.528, 5795); S2 0.666 (0.412, 5663); S3 0.689 (0.464, 5735); S4 0.721 (0.452, 5550). With colour Teff: 0.660/0.715/0.648/0.687/0.662 (±0.02) | Teff choice (S3: 5626 K gives 0.716); L differs by 3–5% (S2 0.39 vs 0.41) |
| A7 log g predictions for T | **REPRODUCED** | 4.73 / 4.47–4.52 / 4.25 / 4.03 / 4.35–4.45 | 0.9 Msun at R 0.66–0.68: 4.73–4.75; 0.5–0.55 Msun: 4.47–4.54; 0.3: 4.25–4.28; 0.18: 4.03–4.06; normal R≈0.95–1.05 at 0.9 Msun: 4.35–4.44 | — Note (omitted in my Part A): The Payne gives S1 log g 4.68, the value expected for a normal 0.9 Msun star at S1's radius; pipeline log g for S1 spans 4.02–4.68 |
| A8 helium requirement | **PARTLY REPRODUCED** | Y 0.43–0.52 (extrapolated beyond Y=0.40), M 0.46–0.63 | Same grid: Y 0.40–0.48 ([α/Fe]=+0.2, [Fe/H]=−0.25, 5–10 Gyr), 0.38–0.50 over all [α/Fe], [Fe/H] files; M 0.49–0.70. Empirical-baseline scaling: Y 0.43–0.49 | Range depends on age, α and L; S1 at 5 Gyr needs only Y=0.40 (inside the grid). First pass's upper end 0.52 not reached by me |
| A8 "most He-rich known Y about 0.40"; wording "Y ~0.45–0.5, above any known population" | **NOT REPRODUCED as worded** | above any known | Most He-rich claims: ω Cen blue MS Y≈0.38–0.40; ω Cen metal-rich giants Y≈0.375–0.445 (Hema+2020); my required range 0.40–0.50 overlaps their upper end | Say "as high as or higher than the most helium-rich populations known, all ~10× more metal-poor" |
| A9 excluded classes I tested (pre-ELM/proto-He WD, stripped star, sub-subgiant, blue lurker/blue straggler, Ba/CH/CEMP-s, metal-poor halo subdwarf) | **REPRODUCED** | excluded | excluded on the same or equivalent grounds (A6) | — |
| A9 MS+WD binary; surviving SN Ia donor | **PARTLY CHECKED** | excluded | Gaia non_single_star=0, RUWE 0.92–1.13, RV constant (S1, T, S2, S3); v_tan 17–52 km/s (thin disc) — consistent with exclusion; I did not build mass–period maps or GALEX WD limits, nor read SN Ia donor papers | Outside my scope/time |
| A9 "Disfavoured: merger product; helium-rich star"; wording "no merger channel is known to leave a star below the sequence" | **COULD NOT CHECK** (mergers); helium: consistent | — | I did not search the merger literature. Helium-rich single star: required Y at/above the most He-rich known, at 10× higher [Fe/H]: consistent with "disfavoured" | — |
| A9 "Allowed: pipeline artefact behind C and N" | **REPRODUCED, and strengthened** | allowed | Two non-ASPCAP-label analyses on the same spectra do not find the C excess | — |
| A10 pattern neither carbon-star nor CN-cycled | **REPRODUCED** | — | C and N both up, O normal, Ce normal, Ba marginally low, Nd normal → no s-process enhancement (not AGB transfer); C up rather than down (not CN-cycled). Note: ASPCAP Na +0.70 is at the 99.6th pct (normal only because the Na scatter is large), which would fit hydrogen-burning ash | — |

### Part B supplementary check (non-blind): does S1's APOGEE spectrum itself look carbon- and nitrogen-rich?
`code/partB/b_apogee_get.py`, `code/partB/b_apogee_spec.py`; outputs `q/partB_apogee_spec.json` (labels T, log g,
[Fe/H], C, N) and `q/partB_apogee_spec_nuis.json` (plus ASPCAP v_sini, v_micro as nuisance labels).
Data: DR19 Astra 0.6.0 mwmStar coadds (rest frame, NMF continuum) of S1 and 399 matched normal-luminosity apo25m
dwarfs (Teff ±80 K, log g ±0.15, [Fe/H] ±0.10 of S1's ASPCAP values, S/N 80–400, |dMG|<0.3). A per-pixel linear
model (first-order "Cannon") learns how flux changes with each ASPCAP label among the controls; S1's spectrum is
projected onto the carbon and nitrogen directions with T, log g, [Fe/H] fixed at S1's ASPCAP values; controls get
the same treatment in 10-fold cross-validation. The label scale is ASPCAP's, but ASPCAP's fit of S1 is not used.

| Model | S1 carbon score (pct among controls; controls ≥ S1) | S1 nitrogen score (pct; ≥ S1) | Method power: CV corr. with ASPCAP C / N | Carbon score if log g forced to 4.70 |
|---|---|---|---|---|
| T, g, Fe, C (399) | 95.5 (18 of 398) | — | 0.21 / — | −0.15 (from +0.17) |
| T, g, Fe, C, N (176, N unflagged) | 93.7 (11 of 175) | 90.9 (16 of 175) | 0.40 / 0.23 | −0.11 |
| + v_sini, v_micro (398) | 92.4 (30 of 397) | — | 0.14 / — | −0.01 |
| + v_sini, v_micro, N (175) | 94.8 (9 of 173) | 92.5 (13 of 173) | 0.27 / 0.22 | −0.08 |

Reading: S1's spectrum is mildly high (92nd–95th percentile) in the pixels that track ASPCAP carbon and nitrogen,
NOT the 100th-percentile outlier its ASPCAP labels are. The test has low power (cross-validated correlation with
ASPCAP C only 0.14–0.40, N 0.22–0.23; the most "carbon-sensitive" pixels sit on strong lines in derivative-like
pairs, i.e. the learned direction is partly line-width/shape, not clean CO/C I), so it neither confirms nor refutes
+0.44/+0.83. It does show a strong gravity–carbon degeneracy: if S1's log g is set to 4.70 (the value a normal-
mass star at S1's radius would have; extrapolated beyond the training range), the carbon score drops to ≈0.
Consistent with this, The Payne fits S1 with log g 4.68 (Teff 6076 K) and normal carbon ([C/H] −0.01, [C/Fe]
+0.11), while ASPCAP fits log g 4.37 (raw 4.44) and high carbon. Against it: oxygen (from OH, also gravity-
sensitive) is normal in ASPCAP. ASPCAP's fit of S1 is of normal quality (rchi2 2.34, 52nd pct of controls at
S/N 100–160). One of 401 mwmStar files was missing (404).

Other supplementary items: Gaia DR4 vbroad (A5 row); the J/MNRAS/522/29 TESS phase-curve table gives score 0
for T, S1, S2, S3 (no ellipsoidal/beaming signal flagged; I did not read the paper); J/MNRAS/551/G1593 lists S3
with [M/H] = +0.51 ± 0.14 (input parameters of unknown origin; if right, S3 is metal-rich, which makes its low
luminosity harder, not easier, to explain). VizieR sweep finished for all sections except B/* (no further
C/N/O/s-process tables for any of the five).

---------------------------------------------------------------------------------------------------------
# PART C — sentences for the email (more conservative derivation used throughout)

**C and N.** Only S1 has carbon and nitrogen from more than one survey: ASPCAP on its single SDSS-V APOGEE
spectrum gives [C/Fe] = +0.44 and [N/Fe] = +0.83 (higher than all of ~2,900 and 99.6% of ~1,300 matched
normal-luminosity dwarfs) and the LAMOST medium-resolution neural network gives [C/Fe] = +0.24 to +0.31 and
[N/Fe] = +0.34 to +0.49 on four 2019 spectra (carbon above all, nitrogen above 99.7%, of 2,300–4,800 matched
dwarfs), with O, Ce and Nd normal and Ba slightly low — but the two analyses not tied to ASPCAP's label scale
(The Payne on the same APOGEE spectrum, SPCANet on the same LAMOST spectra) find normal carbon, and a direct
data-driven comparison of the APOGEE spectrum with 400 matched dwarfs places it only at the 92nd–95th percentile,
so the excess depends on the pipeline; S2 shows a similar excess ([C/Fe] +0.22, [N/Fe] +0.51) in one LAMOST spectrum read by one pipeline,
TYC 1463-557-1 reads normal, and S3 and S4 have no carbon or nitrogen measurement.

**Helium.** If they are single stars made small by extra helium, helium-enhanced Dartmouth isochrones
(extrapolated beyond their Y = 0.40) require Y ≈ 0.40–0.50 and masses ≈ 0.5–0.7 Msun, as high as or higher than
the most helium-rich populations known (Y ≈ 0.38–0.44 in ω Centauri and NGC 2808), which are all about ten times
more metal-poor than these stars.

**Classes.** No known class of star fits all five: they are near-solar-metallicity thin-disc dwarfs (so not
metal-poor subdwarfs or ω Cen-like helium-rich stars), the four with repeated velocities show no radial-velocity
variation (ruling out the close companion a pre-ELM proto-white dwarf or recently stripped star would have), S1
is not s-process-rich (so not a barium or CH dwarf), and blue stragglers, blue lurkers and sub-subgiants all lie
on or above the main sequence, not below it.

**One explanation for both?** None that is known. The only single-star route to a G dwarf about half as luminous
as normal at the same temperature is a strongly helium-enriched interior (Y ≈ 0.4–0.5), and helium made by
hydrogen burning arrives with the CN-cycle signature — nitrogen (and sodium) up, carbon down — as in the second
populations of ω Cen and NGC 2808. S1's nitrogen fits, and its ASPCAP sodium is at the 99.6th percentile, but
its carbon reads high in exactly the pipelines that see the nitrogen excess, which is the opposite of that
prediction; carbon-rich transfer from an AGB companion would raise carbon but also the s-process elements, which
are normal, and would not shrink the star. The one thread that does tie radius and abundances together is
mundane: a compact star of near-normal mass has log g ≈ 4.7, and pipelines that fit log g ≈ 4.4 can make up the
stronger molecular (CO, CN) absorption with extra carbon and nitrogen — The Payne, which fits log g 4.68, finds
normal carbon, and in a data-driven model of the APOGEE spectrum the carbon excess vanishes at log g 4.7
(oxygen, which should then also read high, does not). **The test is one high-resolution (R ≳ 40,000), high-S/N
optical spectrum of S1** measuring carbon from atomic C I lines (insensitive to gravity) together with N (CN/NH),
O, Na, ¹²C/¹³C and a spectroscopic log g (Fe I/Fe II balance, Mg b wings): low C with high N and Na would point
to hydrogen-burned, helium-rich material and a compositional cause for the small radius; normal C and N with
log g ≈ 4.7 would mean the abundance anomaly is a gravity artefact and the small radius still needs an
explanation.

---------------------------------------------------------------------------------------------------------
# Limitations (final)
- Part A was written ~29 min after start because I mis-estimated elapsed time; it is thinner than intended
  (no spectral-level checks, no second isochrone grid). The Part B supplementary checks partly make up for this
  and are non-blind.
- C and N exist for only three of the five stars (S3, S4: none). S1's excess rests on one APOGEE visit and one
  4-night LAMOST run; S2's on one LAMOST spectrum.
- Every C/N value used is a pipeline label; I did no line-by-line abundance analysis. The data-driven spectral
  test has low power and inherits ASPCAP's label scale.
- Helium: one grid (ω Cen CNO-enhanced, [α/Fe] ≥ +0.2), linear extrapolation beyond Y = 0.40, ages ≥ 5 Gyr; a
  normal-CNO grid with Y up to 0.5 (DSEP website) was not reachable (proxy 403). The CNO-only effect on the
  baseline could not be isolated (sign corrected in Part A, see LOG.md).
- Population helium values: ω Cen blue-MS Y ≈ 0.38–0.40 and the clusters' [Fe/H] (≈ −1.1 to −1.3) are from
  memory, not re-read; Hema+2020 (Y ≈ 0.375–0.445) and Milone+2015 (ΔY up to 0.13) were read (abstracts).
- Classes not checked by me: merger products, surviving SN Ia donors (only kinematics: v_tan 17–52 km/s), MS+WD
  binaries (only Gaia non_single_star, RUWE, RV constancy); S4's RV variability not tested; no light curves read.
- APOGEE controls are from DR19 Astra (mixed SDSS-IV/SDSS-V spectra); RUWE not applied there. LAMOST DR8-MRS pool
  truncated at 200,000 rows.
