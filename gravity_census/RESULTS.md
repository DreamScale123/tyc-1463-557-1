# gravcensus — calibrated gravity-residual census in LAMOST DR10 LRS and APOGEE DR17

Final write-up, 2026-12-07 19:50 UTC. Pre-registration: CRITERIA.md (16:49 UTC), with amendments A1 (17:12, logistics), A2 (17:19, gate-B criterion 2;
post hoc for APOGEE, pre-registered for LAMOST) and A3 (18:57, LAMOST logistics under the coordinator's time limit). Running log: LOG.md.

## Grade and verdict
**Overall grade: B (best case). No star reaches grade A.**

LAMOST meets the feasibility gate: 972,546 quality dwarfs, gate A >= 0.4 in 4600-6500 K, and gate B passes as pre-registered.
APOGEE does not meet it: 116,667 quality dwarfs is below 200,000. Its gate B also passes only under the post hoc amendment A2.

**LAMOST population.** As a group, LAMOST's clean, near-solar, too-faint dwarfs do not read as missing light. There are 500 of them, with delta >= 0.20 (at least 37% too faint) and the colour cross-check passed; this excludes two spectrum/Gaia mismatches. Their mean calibrated gravity residual is r = +0.082 +/- 0.003, against P_C = -0.033 for a really compact star and P_LM = -0.182 for missing light. They read as normal-to-small stars, so their faintness is real smallness or a temperature or metal-content offset.

**LAMOST individual stars.** Five clean stars read light-missing-like, close to the 4.5 expected from the empirical noise tail of ordinary stars. Two are spectrum/Gaia mismatches (grade C). That leaves three:
- **S1.** r = -0.228 +/- 0.050 against P_C -0.058 and P_LM -0.318.
- **Gaia DR3 3337411930859114368.** It reads lower than either prediction.
- **Gaia DR3 2872318241729122816.** A 3.2 sigma reading at S/N 40.

All three passed every test I ran, including a Gaia DR4 epoch-astrometry refit of the two new stars. Each still has an untested natural cause (reddening, a single-spectrum LASP fault, noise), so they are grade B ("unexplained" at most).

**APOGEE.** It has no clean candidate. All of its too-faint near-solar stars have DR3 distances pulled by binary orbits, and they read exactly as the positive control predicts.

## Summary table

| survey | dwarfs used | gate A slope | gate B | clean too-faint near-solar stars | compact | light-missing-like | undecided |
|---|---|---|---|---|---|---|---|
| LAMOST DR10 v2.0 LRS (LASP logg; G-band luminosity) | 972,546 quality dwarfs; 813,370 clean single controls | 4000-4600: not measurable; 4600-5000: 1.053+/-0.001; 5000-5500: 1.034+/-0.001; 5500-6000: 0.854+/-0.001; 6000-6500: 0.555+/-0.002 | PASS. Slope -0.80+/-0.015 (18,247 stars). Criterion 2 as pre-registered: -0.026+/-0.002 (11 sigma). A2: -0.098+/-0.005 (21 sigma) | 502 primary ([Fe/H] >= -0.3, powered), all checks done; 505 in the looser tier. Plus 135 that passed everything but the neighbour check, which was not done (all compact-class) | 251 | 5 (2 are spectrum/Gaia mismatches, grade C; 3 grade B) | 246 |
| APOGEE DR17 (loggSp = FPARAM logg; Ks luminosity) | 116,667 quality dwarfs; 86,773 clean single controls | 3800-4600: not measurable; 4600-5000: 0.879+/-0.002; 5000-5500: 0.842+/-0.002; 5500-6000: 0.927+/-0.004; 6000-6500: 1.147+/-0.009 | Slope -0.83+/-0.03. Criterion 2 as pre-registered FAILS (-0.004+/-0.004). A2 (post hoc) passes: -0.068+/-0.009 | 0 (primary and looser) | 0 | 0 | 0 (one DR3-clean near-miss fails DR4 and RV; undecided) |

Feasibility gate:
- LAMOST passes all three parts.
- APOGEE fails the 200,000-dwarf requirement. Its results are reported but carry less weight.

## Candidate list (clean, near-solar, too faint, light-missing-like; LAMOST)

None of these three is in APOGEE DR17 or in my GALAH DR4 pull.

**1. S1 = Gaia DR3 817780125554614912** (LAMOST obsid 627414139; one spectrum, S/N_g 230)

Spectrum and luminosity:
- Teff 5874 K, LASP logg 4.473, [Fe/H] -0.18. Gaia DR4 GSP-Spec gives [M/H] -0.18 and logg 4.08 independently.
- delta 0.397, i.e. 60% too faint. D_colour +1.28 mag below the ridge; spectrum Teff minus colour Teff = -45 K.
- Distance 146 pc at b = +44 deg, so this deficit is not dust.

Calibrated reading (s_A = 0.854, b_B = -0.80):
- r = -0.228 +/- 0.050 (sigma_sys 0.045, sigma_rand 0.021).
- P_C = -0.058 and P_LM = -0.318. The reading is 3.4 sigma below the compact prediction and 1.8 sigma above the light-missing prediction.
- Classification: LM-like on both the calibrated rule and the literal rule.

How ordinary stars read:
- Among clean single control dwarfs in the same S/N band and Teff range (n = 33,778), 1.4% read as low or lower and 98.6% read higher. Only 0.2% have a delta this large.
- In the same Teff x [Fe/H] cell (n = 21,272), 5.2% read as low or lower.
- Among ordinary DR3-clean controls with the same apparent deficit (delta 0.35-0.45, 5500-6000 K, n = 3,576), 75% read lower. These are mostly stars made faint by dust or a temperature error; they fail the colour cuts that S1 passes.

Checks:
- Astrometry: RUWE 0.92 (DR3) and 0.99 (DR4); DR4/DR3 parallax ratio 0.993; no entry in any of the 7 DR4 NSS tables; no Gaia source within 5".
- RV: LAMOST -49.5 +/- 3.5, Gaia DR3 -38.2, DR4 -37.7 +/- 0.27 (32 transits). The difference is -5.9 km/s after the -5.3 km/s LAMOST-Gaia median offset, which passes.
- AllWISE: W1-W3 = +0.06 +/- 0.06, photospheric.
- GALEX AIS: no source within 5".

Grade B. This agrees with the sibs agent's grade; its follow-up of S1 (constant RV, DR4 parallax) is not repeated here.

**2. Gaia DR3 3337411930859114368** (G 12.88; LAMOST obsid 208915028; one spectrum, S/N_g 84; l = 195.3, b = -14.3 deg; 221 pc)

Spectrum and luminosity:
- Teff 5366 K, LASP logg 4.413, [Fe/H] -0.04. GSP-Spec gives Teff 5423, logg 4.25, [M/H] -0.06.
- delta 0.276, i.e. 47% too faint. D_colour +0.75 mag.
- Spectrum Teff minus colour Teff = +135 K, close to the 150 K limit. That offset suggests E(BP-RP) ~ 0.1, i.e. A_G ~ 0.2 mag, which accounts for ~0.08 dex of delta.

Calibrated reading:
- r = -0.425 +/- 0.068, against P_C 0.000 and P_LM -0.221.
- That is 6.3 sigma below the compact prediction and 3.0 sigma below even the light-missing prediction. Neither hypothesis predicts a gravity this low.
- 0.2% of controls in its S/N band and Teff range read as low; 5.4% of ordinary controls with the same apparent deficit do.

Checks:
- Astrometry: RUWE 0.88 (DR3) and 1.03 (DR4); ratio 0.992; no NSS entry; no neighbour within 5".
- DR4 epoch refit (my copy of the coordinator's refit.py): parallax 4.520 +/- 0.010 mas, reduced chi2 1.07. All subsets agree within 0.3%. No wobble above 0.046 mas (3 sigma). Acceleration 0.2 and 2.2 sigma.
- RV: LAMOST 25.3, DR3 28.9 +/- 1.0, DR4 29.3 +/- 0.7 (43 transits, not double-lined). These are consistent.
- AllWISE: W1-W3 = -0.13 +/- 0.21, no mid-IR excess.
- GALEX AIS: no source within 5".

Grade B. Untested: the reddening toward the lambda Ori direction, and a single-spectrum LASP gravity fault. A second spectrum would settle the latter.

**3. Gaia DR3 2872318241729122816** (G 14.92; one spectrum, S/N_g 40; b = -27.8 deg; 680 pc)

Spectrum and luminosity:
- Teff 5456 K, LASP logg 4.384, [Fe/H] +0.28. There is no GSP-Spec value.
- delta 0.302; D_colour +0.81 mag; spectrum minus colour Teff +56 K.

Calibrated reading:
- r = -0.273 +/- 0.085, against P_C 0.000 and P_LM -0.241. That is 3.2 sigma below the compact prediction, right at the threshold.
- 3.2% of controls in its band read as low; 47.5% of ordinary controls with the same apparent deficit do.

Checks:
- DR4 epoch refit: parallax 1.468 +/- 0.016 mas, stable; the largest subset change is -1.6%, 0.8 sigma. No wobble.
- RV: LAMOST 1.5 +/- 5.8 against DR4 7.5 +/- 3.3, consistent after the offset.
- AllWISE: W3 is an upper limit. GALEX AIS: no source within 5".

Grade B, weak: this reading is what the noise tail produces.

**Grade C (explained).** 865993435556858880 (G 16.40) and 3272573322149488896 (G 17.06):
- The Gaia sources have BP-RP 2.83 and 2.75 and M_G 11.0 and 10.4, which are M-dwarf values.
- The LAMOST spectra are G3 and G7 (5685 and 5223 K).
- So each spectrum is not of that Gaia source; the cause is a fibre or match error.
- They passed the colour cross-check only because the Teff-colour and ridge polynomials were evaluated far outside their fitted colour range. This observation is post hoc, and the cuts were not changed.

**Multiple testing.** Expected noise-only LM-like flags among the 502 clean primary stars:
- From the empirical tail: N x f3 = 502 x 0.0090 = 4.5.
- From a Gaussian: 0.68.
- Observed: 5 flags, or 3 once the mismatches are removed. That is no excess over the empirical tail.
- Expected pure-noise stars at delta >= 0.20: 31, against 1,893 selected (pool 430,297; median sigma_delta 0.022). The selection is not noise-driven.

**APOGEE near-miss (not clean).** Gaia DR3 3801962160599964672:
- delta 0.219; r -0.089 +/- 0.049; undecided.
- It fails two tests: APOGEE visit-RV scatter 2.93 km/s over 25 visits (a spectroscopic binary), and a DR4 parallax 2.4% smaller than DR3.

## Population result (how clean too-faint stars read as a group)

| group | n | mean r +/- s.e. | mean P_C | mean P_LM | verdict |
|---|---|---|---|---|---|
| LAMOST primary clean powered | 502 | +0.073 +/- 0.003 | -0.034 | -0.189 | supports compact |
| same, without the 2 mismatches | 500 | +0.082 +/- 0.003 | -0.033 | -0.182 | supports compact |
| LAMOST pre-clean (all tests but neighbours; 135 not neighbour-checked) | 678 | +0.069 +/- 0.003 | -0.033 | -0.183 | supports compact |
| LAMOST, by Teff range (clean primary, no mismatches): 5500-6000 / 5000-5500 / 6000-6500 / 4600-5000 | 486 / 7 / 6 / 1 | +0.086 / -0.080 / -0.040 / -0.032 | -0.034 / 0 / -0.10 / 0 | -0.186 / -0.21 / -0.18 / -0.17 | - |
| LAMOST DR3-clean, DR4 fails | 388 | +0.011 +/- 0.004 | -0.036 | -0.190 | supports compact |
| LAMOST wrong-distance (DR4 astrometric NSS or plx4/plx3 < 0.92) | 568 | -0.124 | -0.044 | -0.204 | between (94 LM-like) |
| APOGEE primary clean | 0 | - | - | - | - |
| APOGEE wrong-distance (22/24 DR4 two-body orbits) | 24 | -0.171 +/- 0.010 | -0.018 | -0.240 | supports missing light (= positive control) |

LAMOST, literal rule (the brief's): 374 compact, 122 undecided and 6 LM-like among the 502.

Caution: 487 of the 502 LAMOST stars (486 without the mismatch) are at 5500-6000 K, where LAMOST's spread in delta is largest (MAD 0.14 dex). The K-dwarf groups have only 1-7 stars.

## Named stars (step 9)
- **S1.** It is in LAMOST DR10 LRS (one spectrum). r = -0.228 +/- 0.050, delta 0.397, P_C -0.058, P_LM -0.318: LM-like (details above).
- **T and S2.** A positional search (5") of the full LAMOST DR10 v2.0 LRS AFGK catalogue finds no row for either. The coordinator confirms they are only in the LAMOST medium-resolution survey, which was already tested in earlier rounds; I did not extend the census to it.
- **N1 and N2.** Not in LAMOST LRS: N1 is at dec -44.6; N2 (dec -24.1) is absent.
- **APOGEE DR17.** None of T, S1, S2, N1 or N2 is in it. S1's earlier "APOGEE" value is SDSS-V.

So my LAMOST half covers S1 only among the named stars.

## Injection recoveries (light-missing-like fraction; compact injections flagged light-missing-like)

| survey | light removed | selected | LM-like (all) | LM-like by S/N band 0/1/2/3 | compact s=s_A -> LM-like | compact s=1 -> LM-like |
|---|---|---|---|---|---|---|
| LAMOST | 30% | 20.4% | 1.5% | 1.1/1.3/1.2/3.5% | 0.0% | 0.0% |
| LAMOST | 50% | 99.7% | 70.4% | 57.5/74.9/77.8/78.4% | 0.1% | 0.1% |
| LAMOST | 70% | 100% | 96.1% | 93.3/95.2/99.6/99.7% | 0.1% | 0.1% |
| APOGEE | 30% | 12.2% | 6.3% | 1.1/4.3/9.4/12.3% | 0.0% | 0.0% |
| APOGEE | 50% | 95.6% | 94.8% | 91.1/95.1/95.3/96.1% | 0.2% | 0.1% |
| APOGEE | 70% | 100% | 100% | 100/100/100/100% | 0.1% | 0.0% |

30% missing light is mostly below the pre-registered threshold (delta = 0.155 < 0.20), so it is not a classification failure. Injections that are really compact are almost never called light-missing-like.

## Limits (95% Poisson upper limit on LM-like readings, per 100,000 clean single near-solar dwarfs)
N = number searched x DR4 pass fraction (LAMOST 0.554, APOGEE 0.767). k = number of clean LM-like stars found.

| survey | group | N | k | >= 50% light missing | >= 70% light missing |
|---|---|---|---|---|---|
| LAMOST | all powered (4600-6500 K) | 238,432 | 5 | < 6.3 (recovery 0.70) | < 4.6 (0.96) |
| LAMOST | Sun-like 5300-6000 K | 142,592 | 4 | < 8.8 | < 6.4 |
| LAMOST | K dwarfs 4600-5300 K* | 57,691 | 1 | < 8.9 | < 8.2 |
| APOGEE | all powered (4600-6500 K) | 55,709 | 0 | < 5.7 (0.95) | < 5.4 |
| APOGEE | Sun-like 5300-6000 K | 21,245 | 0 | < 15.6 | < 14.1 |
| APOGEE | K dwarfs 4600-5300 K | 27,523 | 0 | < 11.0 | < 10.9 |

\* The LAMOST star-level median Teff extends to 4260 K for a few stars whose repeat spectra disagree. Neither survey has gate-A power below 4600 K, so no limit is claimed for 4000-4600 K.

The LAMOST k includes S1, the two grade-B stars and the two mismatches. With k = 3 (mismatches removed), the all-powered limit is < 4.6 (50%) and < 3.4 (70%). In words: fewer than about 6 in 100,000 clean near-solar dwarfs at 4600-6500 K can be at least half light-missing while reading normal-size in LAMOST (95%). APOGEE gives fewer than 6 in 100,000 on an independent, smaller sample.

## Method notes (both surveys)
- **Luminosity gravity.** logg_L = 4.438 + log M + 4 log(Teff/5772) - log L. I verified it against GALAH DR4 `logg` (204k stars): median offset +0.003 dex, robust scatter 0.0065 dex with A_Ks, and 0.009 dex without extinction (as used here).
- **Residual scatter (sigma_r).**
  - LAMOST: 0.034-0.105 dex. The repeat-spectrum split (93,136 pairs) gives sigma_rand 0.012-0.051 and sigma_sys 0.030-0.093.
  - APOGEE: 0.03-0.08 dex.
- **Control diagnostics.**
  - Noise tails: LAMOST f3 = 0.009 (6.7 times the Gaussian tail) and fp3 = 0.0024; APOGEE 0.0038 and 0.0047.
  - Slope of r on delta among controls: LAMOST -0.39, APOGEE -0.16.
  - Colour ridge scatter: LAMOST 0.26 mag (it grows with distance: reddening and evolution); APOGEE 0.09.
  - Teff-colour scatter: 52 K and 40 K.
- **Gate B per Teff range.**
  - LAMOST: 4000-4200 -1.34+/-0.31; 4200-4600 -1.04+/-0.08; 4600-5000 -1.08+/-0.06; 5000-5500 -0.92+/-0.03; 5500-6000 -0.80+/-0.02; 6000-6500 -0.69+/-0.02.
  - The binned median r falls monotonically with the fake deficit: from +0.27 at delta_fake -0.26 to -0.16 at +0.25 and -0.28 at +0.40.
- **APOGEE secondary gravity** (calibrated `logg`): same conclusion.
  - Gate A 0.92-1.07; gate B slope -0.82+/-0.02, but A2 only reaches 4.0 sigma.
  - 0 clean targets; limit < 5.7 per 100,000.

## Caveats
- **Dust in LAMOST luminosities.** LAMOST uses Gaia G with no extinction correction (A1). Ordinary DR3-clean controls with large apparent deficits read light-missing-like (median r -0.23 to -0.31 at delta 0.28-0.40), because dust removes light without changing gravity. Only the colour cross-check (D_colour >= 0.40, |dT| <= 150 K) keeps them out. Candidate 2's +135 K colour offset is close to that edge.
- **Colour check outside its range.** The colour cross-check fails outside its fitted colour range (BP-RP ~0.55-1.6), which let two spectrum/Gaia mismatches through. A BP-RP range cut would remove them; this is post hoc and was not applied to the counts or limits.
- **Gate A power.** Gate A is not measurable below 4600 K in either survey (too few cool subgiants), so there is no demonstrated power for K dwarfs at 4000-4600 K.
- **APOGEE weight.** APOGEE's gate B passes only under post hoc A2, and APOGEE fails the 200k-dwarf requirement.
- **DR4 pass fraction.** The LAMOST DR4 random-control pass fraction is low (0.554): 37.6% fail the pre-registered 2% DR3/DR4 parallax-ratio cut. LAMOST stars are distant, so 2% is comparable to the parallax errors. This shrinks the search volume.
- **Single spectra.** Each LAMOST candidate has a single spectrum, so a one-spectrum LASP fault cannot be excluded.
- **Unmatched selected stars.** 49 selected LAMOST stars had no Gaia DR4 row matched; they are not counted as clean.
- **Sample coverage.** A3 reductions are listed under "Not done".

## Not done
- **Unmatched LAMOST rows.** Rows 6,133,388-7,450,303 (the last 18% of the catalogue): 267,664 stars seen only there were not matched to Gaia DR3 (A3; time limit).
- **Gate-B pool.** The LAMOST gate-B pool beyond the first 1.64M catalogue rows was not fetched; gate B used 37,774 stars (A3).
- **DR4 random controls.** LAMOST used 5,000 random controls, not 20,000 (A3).
- **Neighbour check.** It was not done for 147 pre-clean LAMOST stars (135 primary, 12 looser tier), all compact-class, when the 20-minute cap ran out. They are not counted as clean.
- **2MASS Ks.** The Ks cross-check of LAMOST candidates was not done.
- **Post hoc tier.** The optional 0.15 <= delta < 0.20 population tier was not done.
- **GSP-Phot extinction.** A VizieR I/355/paramp lookup returned nothing (probably a wrong column constraint) and was not pursued.

## Hosts refused
- www.sdss4.org: 403 from the proxy. It was needed for the APOGEE DR17 ASPCAP documentation page; I used the SDSS datamodel on data.sdss.org instead.
- No other host was refused. Hosts used: Gaia archive (gea.esac.esa.int; one job at a time), VizieR (CfA mirror), www.lamost.org, GALAH DR4 datacentral.

## Files
- **Scripts** (scripts/):
  - pipeline stages: stage1-4.py, census.py, phys.py;
  - LAMOST drivers: lamost_fast.sh, lamost_pass2.sh (unused);
  - DR4 id lists: dr4_ids_inc.py, nss_lists.py;
  - neighbours.py, named_place.py, summarize.py;
  - own copies of refit.py, fit_lib.py and fetch_ea.sh.
- **Per-survey outputs** (out/): `<survey>_stage1..4.json`, `<survey>_stars.csv`, `lamost_named_S1.json`, refit_results.json.
- **Downloads:** data/ and cache/.
