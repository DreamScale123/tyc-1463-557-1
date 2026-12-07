# CRITERIA (agent "sibs") - written before the results they govern were looked at

Written 2026-12-07 07:53Z, before any sibling photometry, spectrum, census run or kill test was computed by me.
What I had already seen: the lead's summary table in BRIEF.md and the lead's candidate list
(`_lead/tyc1463/sib_candidates.csv`, top 20 rows). Amendments, if any, go at the bottom with time and reason.

Names: T = TYC 1463-557-1 (DR3 1247688175582546688); S1 = DR3 817780125554614912; S2 = DR3 369906845803082880.
"Deficit" D = M_G(observed) - M_G(ridge at the star's BP-RP and [Fe/H]); positive = too faint.

## T1. Are T, S1, S2 one kind of object?

For each star, per test, a pass/fail against matched normal stars (same BP-RP +-0.03, LASP [Fe/H] +-0.15,
normal luminosity gravity 4.35-4.55, RUWE < 1.2) drawn from the LAMOST 100-300 pc sample:

1. **Grey deficit.** Deficit in band X = (star's G - X colour minus the matched-normal median G - X colour) + D_G.
   Bands: BP, RP, J, H, Ks, W1, W2 (and NUV, reported separately because it measures metal content).
   "Grey like T" if every optical/IR band deficit lies within max(0.15 mag, 3 x combined error) of the G deficit.
2. **UV excess.** NUV - (matched normal NUV at the same colour); "normal" if within 0.3 mag of the matched median
   (metal-poor subdwarfs sit at +1.0 to +1.4). No NUV -> "not tested", never "pass".
3. **IR excess.** W1 - W3 (and W4 if detected) more than 3 sigma above matched normals = excess.
4. **RV stability.** Gaia DR3 rv_chisq_pvalue < 0.01 or rv_amplitude_robust above the 99th percentile of matched
   normals, or LAMOST epochs inconsistent at > 3 sigma after zero-point, = variable.
5. **Kinematics.** UVW from Gaia astrometry + Gaia RV; thin disc / thick disc / halo by the Toomre speed
   (< 50, 50-180, > 180 km/s, relative to the LSR). Reported, not pass/fail.
6. **Neighbours and companions.** Gaia DR3 sources within 10" (any G); co-moving companions within 300" with
   parallax consistent within 3 sigma (combined) or within 0.5 mas, and proper motion within 3 mas/yr x (1 + 1 mas/yr
   tolerance scaled by distance) - a candidate wide companion. A companion's own parallax and its position on the
   colour-magnitude diagram are an independent distance/luminosity test: if the companion sits on the normal main
   sequence at the shared parallax, the parallax is confirmed.
7. **Spectra (LAMOST MRS).** (a) Lead's line-shape gravity (copied script) with a comparison set matched to each
   star (BP-RP +-0.035, [Fe/H] +-0.15, S/N > 80, RUWE < 1.2, the lead's gate: CV scatter <= 0.08 dex and slope >= 0.6;
   if the gate fails, no verdict). Same rule as the lead: z2 = (g - g_H2)/scatter, z1 = (g - g_H1,0.7)/scatter;
   "small" if z2 >= +3 and z1 > -2; "normal size" if |z2| < 2 and z1 <= -3; else undecided.
   H2 prediction = luminosity gravity of the star made 10^(0.4 D) brighter; H1 at 0.7 and 0.9 Msun.
   (b) Features: equivalent-width residuals relative to a data-driven model of matched normal stars at H-alpha core
   (6562.8, +-1.5 A), Li I 6707.8 (+-0.6 A), Ba II 6496.9 (+-0.5 A), Mg b triplet; "anomalous" if outside the central 99%
   of the matched stars' leave-one-out residuals. Shared anomaly = anomalous in the same sense in >= 2 of 3 stars.
   Trials: 4 features x 3 stars = 12; one anomaly at the 1% level is expected about 0.1 times.

**Verdict rule for "same kind":** "same phenomenology" if S1 and S2 each are grey (1), not UV-bright or UV-faint
beyond (2) where tested, no IR excess (3), RV-stable (4), and have D within 0.3 mag of T's. "Differ" if either sibling
fails (1), (3) or (4), or its spectrum is anomalous where T's is not. Otherwise "consistent, partly tested".

## T2. Census

Sample: LAMOST DR11 MRS parameter table (V/162/dr11sm), blue band, S/N > 60, LASP Teff 4900-6400 K (wider than the
lead's 5450-6000), cross-matched by Gaia DR3 source_id; per star the median of its visits.
Quality cuts (all before the flag is computed): parallax_over_error > 20; 1000/parallax < 300 pc (and a variant to
500 pc if the Gaia fetch completes); |b| > 20 deg; RUWE < 1.2; duplicated_source false; corrected BP/RP excess
C* within 3 sigma_C*(G) of zero (Riello et al. 2021, eqs. 6 and 18); ipd_frac_multi_peak <= 2; reddening estimate
E(BP-RP) < 0.04 (from LASP Teff and [Fe/H], the tyc1463 intrinsic-colour relation re-fitted on this sample);
LAMOST [Fe/H] error < 0.1; luminosity gravity not below 4.0 (removes subgiants, which are on the bright side anyway).
Ridge: M_G = 5th-order polynomial in BP-RP + a [Fe/H] + b [Fe/H]^2 + c [alpha/M], fitted iteratively with 2.5-sigma
clipping on the sample itself. sigma = 1.4826 x MAD of the residuals.
**Flag:** residual D >= +0.50 mag AND D >= 4 sigma. "Near-normal metal" subset: LASP [Fe/H] >= -0.6 and CNN [Fe/H]
>= -0.6 (where CNN exists). Rate per 10,000 with a Poisson 95% interval (Garwood). Also reported at D >= 0.62 mag
(the lead's threshold) for comparison.
**Injection:** 2,000 random stars passing all cuts, made fainter in G, BP, RP equally by 0.5, 0.6, 0.7, 0.8, 0.9, 1.0 mag;
same ridge and rule; recovery = fraction flagged. (Cuts do not depend on brightness except the C* expectation,
which is re-evaluated at the new G.)
**Fault controls:** flagged fraction (all flags, and near-normal-metal flags) in bins of ecliptic latitude (0-15,
15-25, 25-30, 30-40, 40-90 deg, absolute), visibility_periods_used (tertiles), G (tertiles), LAMOST spectrograph spID,
LAMOST plan (field), distance (tertiles). A fault is indicated if any bin's count is improbable at p < 0.01
(binomial, against the sample-wide rate), after a Bonferroni factor for the number of bins examined.
Ecliptic-latitude clustering of T, S1, S2 is also tested directly: probability that 3 random sample stars all fall
within +-1 deg of 27 deg given the sample's distribution (accounting for the fact that 27 deg is the sample median).
**External check:** flagged stars cross-matched with APOGEE DR17 (III/286) and GALAH DR3/DR4 (VizieR) within 3".
**Grade each flagged star:** C if metal-poor (LASP or CNN [Fe/H] < -0.6, or NUV excess > +0.6), or photometry/
astrometry flagged (C* > 3 sigma, RUWE > 1.2 in DR4, neighbour within 10" with G < G_star + 3, no DR4 parallax and
DR3/DR4 discrepant), or APOGEE/GALAH logg+[Fe/H] place it on the metal-poor or normal sequence; B otherwise.

## T3. Kill tests

**F-parallax (one-year binary).** Compute the photocentre orbit needed to inflate the parallax by the observed
factor (true distance = 10^(0.2 D) x parallax distance), the companion mass for a dark companion at P = 1 yr, the
inclination needed to mimic the parallactic ellipse at the star's ecliptic latitude, and the RV semi-amplitude K.
Killed if the observed RV scatter/amplitude (Gaia + LAMOST) is below K/3 for every star, or if RUWE ~ 1 requires a
match of the orbit to the parallax ellipse better than 5% in axis ratio and orientation (estimate the probability).
Also: DR3 vs DR4 parallax differ by < 3 sigma combined; TGAS where available.
**F-photometry.** Killed if independent surveys (2MASS, APASS or Tycho, WISE) give the same deficit within 0.15 mag.
**F-metal content.** Killed for a star if LASP and CNN agree within 0.2 dex and the NUV excess is normal; unresolved
otherwise (S2 has no GALEX).
**F-wrong star / blend.** Killed if no Gaia source within 10" with G < G_star + 4 and LAMOST and Gaia RVs agree
within 3 km/s.
**N classes.** Each candidate class gets a prediction table (gravity, RV variability, UV, kinematics, abundances);
"identified" only if all three stars fit and the class has independent literature support.
**H2 band.** Order-of-magnitude geometry and thermal emission; reported as numbers, not pass/fail.

## Grades (from BRIEF): A, B, C as defined there. Nothing is called artificial.

## Amendments
(none yet)

### Amendment 1 (about 07:56Z) - Gaia DR4 RVS ANN gravity for S1 and S2 (test added; raw values already seen)
While fetching per-star Gaia data I saw the raw DR4 GSP-Spec ANN logg: S1 4.08, S2 4.04 (T 4.34). Not yet
compared with anything. Rule, fixed now: compare each with calibration stars from the same LAMOST sample
(tyc1463 `t1gsp` cache, flags_gspspec_ann == 0) matched in grvs_mag (+-0.4), LASP Teff (+-150 K) and luminosity
gravity near the H2 prediction (+-0.04) and near H1 (0.7 Msun, +-0.05). Report z = (obs - median)/robust sd for each
and the fraction of matched normal stars reading as low. "RVS says normal size" if |z_H2| < 2; "RVS says lower
gravity than any normal star" if z_H2 <= -3 and fewer than 1% of matched stars read as low; "compact" if z_H2 >= 3.

### Amendment 2 (about 08:07Z) - after a machine restart; before any census result was computed
1. The wide LAMOST query did not include e_[Fe/H]; the "[Fe/H] error < 0.1" cut is dropped (S/N > 60 keeps LASP
   [Fe/H] errors near 0.02 dex; the lead's bulk file shows a median of 0.019).
2. Cross-match sanity (lead's warning about wrong Gaia matches in survey catalogues): every tested star must have
   Gaia G < 14.0 (LAMOST MRS S/N > 60 is not reachable for fainter stars) and a Gaia colour consistent with the LAMOST
   temperature on BOTH sides: -0.10 < E(BP-RP) < 0.04. Every FLAGGED star must also pass a 2MASS test: its G - Ks and
   G - H must lie within 0.15 mag of the value predicted from BP-RP by matched normal stars (a wrong Gaia match makes
   G disagree with the 2MASS magnitudes of the star LAMOST actually observed). A flagged star failing it is graded C
   ("wrong match"), not counted as a sibling, and the count of such stars is reported.
3. The 2MASS/AllWISE photometry for T1 is fetched from VizieR (II/246, II/328), not through the Gaia archive join
   (that query was lost in the restart and loads the overloaded Gaia server).

### Amendment 3 (about 08:08Z) - declared variants, written after a dry run on 41 of 115 Gaia chunks that printed only
### pipeline counts and the global ridge scatter (0.178 mag, so the 4-sigma condition makes the effective threshold
### about 0.71 mag, not 0.50); no flagged star was listed or looked at.
Baseline rule unchanged. Two variants, reported whichever way they point:
- V1: LASP Teff 5450-6000 K only (the lead's range; G dwarfs like T, S1, S2), ridge re-fitted, same rule.
- V2: sigma computed locally (1.4826 x MAD in BP-RP bins 0.05 wide, full sample); flag D >= 0.5 and D >= 4 sigma_local.
The injection recovery is reported for the baseline and for V1, V2.

### Amendment 4 (about 08:09Z) - lead's APOGEE control and request; tests added before running them
- Every census flag must also pass, before it is counted: DR4 RUWE < 1.4, DR4 parallax present and within 2% (or 3 sigma)
  of DR3, non_single_star = 0 in DR3. Flags failing these are graded C ("orbit-biased parallax" class from the lead's APOGEE result).
- LAMOST-artefact test A (is LAMOST [Fe/H] ever badly too high?): stars in both my LAMOST table and the lead's APOGEE
  probe (same Gaia id). Count stars with LAMOST LASP [Fe/H] - APOGEE [M/H] >= +0.5 dex, overall and for APOGEE
  [M/H] < -0.7 and [a/M] > 0.15. "LAMOST metal content can hide a subdwarf" if that rate times the number of LAMOST
  subdwarfs predicts >= 1 false near-normal flag in my census.
- LAMOST-artefact test B (independent metal content for T, S1, S2): Gaia DR4 RVS ANN [M/H] checked on stars of known
  metal content: of LAMOST stars with [Fe/H] < -0.9 that have an ANN value, the fraction the ANN puts above -0.5.
  If that fraction is < 5%, an ANN [M/H] above -0.5 counts as independent evidence that the star is not a subdwarf.
- S2 UV: GALEX AIS cone of 6' around S2: if other sources are detected (field covered), S2's missing detection is a
  real non-detection to be explained; if none, "no coverage".

### Amendment 5 (about 08:16Z) - feature model with an alpha label (after seeing S1's Mg b residuals only)
S1's Mg b windows came out deeper than the colour/[Fe/H]/gravity model of its comparison stars (+80 to +105 mA, beyond
the 99% band). That model has no alpha-element label, and S1 has LASP [alpha/M] = +0.18. Declared now, before T and S2
feature results are seen: the feature test is re-run with LASP [alpha/M] as a fourth label (missing values set to the
comparison median; the star at its own LASP value). Both versions are reported; the alpha-label version decides
"anomalous" for Mg b, since alpha enhancement is a known, ordinary property.

### Amendment 6 (about 08:43Z) - why does APOGEE show none? (lead's APOGEE/GALAH controls)
Hypothesis to test: the lead's APOGEE sample required ASPCAP logg > 4.1, and the Gaia RVS gravities of S1 and S2 are
4.08 and 4.04. If the near-infrared spectra of such stars also read low gravity, APOGEE's cut removes them.
Test: VizieR III/286 with ASPCAP logg 3.5-4.1 (the complement), Teff 5300-6100, plx > 2.5, SNR > 80. Same cleaning as the
lead (G-H within 0.3 mag of the G-H vs BP-RP relation of the logg > 4.1 sample; plx/e_plx > 20; 0.65 < BP-RP < 1.0), ridge
fitted on the lead's logg > 4.1 sample (MG = cubic in BP-RP + linear [M/H]). Flag: residual >= 0.62 mag and [M/H] > -0.5;
then Gaia DR3/DR4: RUWE < 1.2, non_single_star 0, DR4 parallax within 3% of DR3.
"APOGEE's gravity cut hides the class" if >= 1 clean flag appears with logg < 4.1; "not the reason" if 0 (then the
expected number from the LAMOST rate is stated).

### Amendment 7 (about 09:10Z) - stripped low-mass star vs measurement fault (post hoc; prompted by the coordinator's notes and the laptop hand-back STATUS_006, after seeing S1's APOGEE DR19 gravity 4.37)
This is a post-hoc comparison of two readings and is labelled as such in RESULTS.md. Rules (written alongside the computation, after seeing the gravities, so not pre-registered):
- "Gravity at face value": mass = M_relation x 10^(logg_spec - logg_small), where logg_small is the luminosity gravity
  for the Gaia radius at the mass-relation mass. Only gravities that do not use the Gaia parallax or luminosity count
  toward the median (Gaia XP and Zhang+2023 are listed but excluded).
- Stripped-star reading: needs a dark companion (the SED is a single grey G-star spectrum and the lines are not diluted),
  taken as a 0.6 Msun white dwarf (also 1.0 and 1.4), at P = 1-1000 d. Upper limit on K = sqrt(2) x DR4 per-transit RV
  std x (1 + 2/sqrt(2(N-1))), treating all scatter as signal. Chance of hiding the orbit = P(sin i < K_max/K_edge-on).
  The reading is "disfavoured" for a star if that chance is < 5% at P = 1000 d, and for the class if the product over
  the three stars is < 1e-3.
- Parallax fault: required parallax (D at face value) compared with the Gaia DR2 and DR1/TGAS solutions. A solution is
  "against the fault" if it lies > 3 sigma from the required value. These are not independent instruments, so this
  limits only faults that change between data spans, not a fixed per-star bias.
- The observation that separates the readings is the one whose predicted outcomes differ by > 5 sigma at feasible precision.
