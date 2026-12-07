# TYC 1463-557-1 and its two siblings: one kind of object?

**Answer: grade B. "Unexplained" (U) survives.** No natural class (N) or measurement fault (F) that I could test explains the three stars. They are also not shown to be one physical kind.

**The census** (rule fixed in advance, metal-corrected ridge) tested 18,579 clean LAMOST DR11 medium-resolution FGK dwarfs within 300 pc. The three most under-luminous are exactly T, S1 and S2, at 0.87, 0.90 and 0.86 mag too faint; 99.9% of the sample is less than 0.35 mag too faint. The two other flags are K dwarfs with wrong LAMOST metal content.

**What the three share:**
- the same grey deficit from 0.5 to 12 micron;
- no infrared excess;
- normal UV;
- near-solar metal content on two instruments;
- flat Gaia light curves;
- constant radial velocities;
- clean single-star astrometry.

**The APOGEE and GALAH fault is absent here.** There, too-faint stars are parallaxes pulled by a companion's orbit (RUWE 1.6-24; DR4 parallax 6-50% below DR3). T, S1 and S2 have RUWE 0.92-1.05, DR4/DR3 parallax 0.993-0.994, and DR2 within 1.1%.

**Where they differ: gravity.** T's LAMOST spectrum reads between a small star and a normal one. Two instruments read the siblings as normal size, below the small-star value: S1 on APOGEE (R ~22,500, from the laptop hand-back), and S2 on the LAMOST line shape and Gaia RVS.

**Rate.**
- 3 in 18,579 is 1.6 per 10,000 (95% interval 0.3-4.7). After correcting for 67% recovery it is about 2.4 per 10,000.
- APOGEE (0 of 31,190) and GALAH (0 of 18,529 at 0.75 mag or more) have none at this depth.
- If one rate applied to all three surveys, a split like this would happen 2% of the time, or 7% with T, which prompted the search, left out.

**Stripped star or fault?** Take the spectroscopic gravity at face value with the small Gaia radius. The masses come out at 0.2-0.6 Msun, which is a helium-core "stripped" star. A parallax fault, with a normal star farther away, predicts the *same* gravity and the same angular size. Gravity spectra therefore cannot separate the two.
- **The stripped reading** needs a dark companion orbiting within about 1,000 days. The radial velocities of T and S1 are constant to under 2 km/s, so each orbit would have to be almost face-on: a 1% chance per star, and 2×10⁻⁵ for all three.
- **The parallax fault** has no known mechanism. Gaia solutions over 14, 22, 34 and 66 months agree, which rules out faults that change with the data span. A fixed bias for each star is not tested.
- **So the fault survives better, narrowly**, but only as an unknown. Both stay inside U.

**The single observation that separates them** is a trigonometric parallax measured outside Gaia, to 0.5 mas or better:

| star | Gaia DR4 (mas) | fault predicts | stripped star or light-blocking band predicts | separation at 0.5 mas |
|---|---|---|---|---|
| T | 10.10 | 6.3-6.9 | 10.1 | 6-8 sigma |
| S1 | 6.79 | 4.4 | 6.8 | 5 sigma |
| S2 | 4.84 | 3.2 | 4.8 | 3 sigma |

If the parallax confirms Gaia, the next step is to monitor the radial velocity to 50 m/s or better, which settles whether a companion exists. Differential spectroscopy at R ≥ 40,000 fixes the gravities.

## Prior work and what is new here
- **Known causes of under-luminous dwarfs:** metal-poor subdwarfs; spurious parallaxes in crowded fields (Rybizki et al. 2022); binaries with periods near one year (Penoyre et al. 2020); pre-helium white dwarfs, known in close binaries (EL CVn-type). No published class of near-solar-metallicity G dwarfs sits 0.9 mag below the main sequence.
- **New here:** a metal-corrected census with injection tests and fault controls; independent metal content (Gaia RVS, checked against LAMOST subdwarfs and APOGEE); RV tests of the one-year-binary and stripped-star readings; DR1-DR4 parallax consistency; a test of APOGEE's gravity cut; sibling spectra.

## T1. The three stars

| | T | S1 | S2 |
|---|---|---|---|
| distance (pc), G | 98, 10.60 | 146, 11.22 | 205, 12.28 |
| deficit D, census (LASP [Fe/H]) / with RVS [M/H] | 0.87 / 0.86 | 0.90 / 1.04 | 0.86 / 0.91 |
| deficit in J, H, Ks, W1, W2 minus deficit in G | -0.04 to +0.02 | 0.00 to +0.05 | -0.02 to +0.03 |
| W1-W3 vs matched stars; NUV excess (matched sd ~0.13) | 0.0 sigma; +0.11 | +0.8 sigma; -0.07 | +1.9 sigma; no GALEX coverage |
| [Fe/H] LASP / CNN / RVS ANN | -0.27 / -0.30 / -0.28 | -0.35 / -0.15 / -0.18 (APOGEE -0.18) | -0.25 / -0.27 / -0.19 |
| DR4 per-transit RV: std (km/s), N, chi2/dof | 0.94, 29, 0.59 | 1.08, 32, 0.37; also LAMOST 2019 (19 exp.) and APOGEE 2023 within 1.4 | 4.42, 49, 1.66 (p 0.003: weak hint of a companion); vbroad 11.6 (low S/N) |
| DR4 G light curve rms (laptop) | 1.3 mmag, 64 epochs | 1.6 mmag | 0.6 mmag |
| parallax DR2 / DR3 / DR4; TGAS (mas) | 10.22 / 10.16 / 10.10; 9.90 ± 0.28 | 6.81 / 6.84 / 6.79; none | 4.85 / 4.87 / 4.84; 4.27 ± 0.37 |
| RUWE DR3/DR4; neighbours within 10"; co-movers | 0.93/1.05; 0; 0 | 0.92/0.99; 0; 0 | 1.02/1.03; 0; 0 |
| speed relative to the local standard of rest (km/s) | 26 (thin disc) | 55 | 51 (thin/thick boundary) |
| H-alpha, Li, Ba, line dilution (LAMOST MRS) | normal | normal (H-alpha core -1.5 sigma; Zhang+2023 flags variable H-alpha; RVS shows no emission) | normal |
| Mg b (alpha-labelled model) | +2 sigma | deeper, beyond the 99% band | normal |
| gravity vs normal size (sigma): LASP / CNN / line shape / RVS | +3.3 / +2.6 / +2.9 / -0.5 | +1.2 / +1.8 / -1.6 (gate fail) / -3.6 | +2.1 / +3.0 / -4.2 / -3.9 |
| ecliptic latitude (deg); LAMOST spectrograph | 27.1; 15 | 26.4; 9 | 27.6; 3 |

**Gravity at face value** (`cache/t3_stripped_vs_fault.json`; spectroscopic values that do not use Gaia, and the mass they imply at the Gaia radius):

| star | normal size | small, normal mass | spectroscopic log g, median (range) | implied mass (Msun) |
|---|---|---|---|---|
| T | 4.44 | 4.86 | 4.58 (4.34-4.66), 5 values | 0.48 (0.28-0.58) |
| S1 | 4.31 | 4.69 | 4.37 (4.08-4.47), 9 values; APOGEE ASPCAP 4.37 ± 0.03 | 0.43 (0.22-0.55) |
| S2 | 4.40 | 4.77 | 4.35 (4.04-4.60), 4 values | 0.34 (0.17-0.61) |

No Gaia-independent gravity reaches the small-star, normal-mass value. S1's Gaia XP (4.65) and Zhang+2023 (4.81) values are left out: they use, or may use, the parallax. Pipelines disagree by 0.3-0.4 dex per star, so the gravities are not settled.

## T2. Census

| | value |
|---|---|
| Sample | V/162/dr11sm, S/N > 60, Teff 4900-6400 K; Gaia plx/err > 20, d < 300 pc, abs(b) > 20 deg, RUWE < 1.2, \|C*\| < 3 sigma, ipd_frac_multi_peak <= 2, G < 14, -0.10 < E(BP-RP) < 0.04, loggL >= 4.0 |
| Tested | 18,579 (from 171,453 LAMOST stars) |
| Ridge | M_G = quintic in BP-RP + [Fe/H] (-1.07 mag/dex) + [Fe/H]^2 + alpha; scatter 0.179 mag |
| Flag rule | D >= 0.5 and >= 4 sigma (effective 0.71 mag), then 2MASS G-H/G-Ks within 0.15 and DR4 checks (RUWE4 < 1.4, parallax within 2% or 3 sigma, nss = 0) |
| Flagged | 5: T, S1, S2 pass every check (grade B); 853943269151283840 and 720507981113265280 have LASP [Fe/H] +0.61/+0.52, but RVS and APOGEE give -0.02/-0.20, so D falls to -0.10/-0.13 (grade C, LAMOST metal error) |
| Rate | 3/18,579 = 1.6 per 10^4 (0.3-4.7); excluding T, 1.1 (0.1-3.9) |
| Injection recovery at 0.5 / 0.7 / 0.8 / 0.9 / 1.0 mag | all 2 / 44 / 63 / 75 / 82%; target-like 4 / 42 / 55 / 67 / 75% |
| V1 (Teff 5450-6000) | flags exactly T, S1, S2 of 10,753 |
| V2 (local symmetric sigma) | flags only the 2 K dwarfs; target-like recovery 14% at 0.9 mag (blind to this class) |
| Fault controls | 30 bins (ecliptic latitude, visibility periods, G, distance) and 63 plans: none significant after trials. The smallest p (0.017) is ecliptic latitude 25-30 deg, with 3 flags against 0.41 expected; post hoc, no mechanism |
| APOGEE logg 3.5-4.1 complement | 0 of 4,421: APOGEE's gravity cut is not why it finds none |
| LAMOST vs APOGEE [Fe/H] | 8,399 stars: LASP high by >= 0.5 dex in 1; high-alpha stars read 0.10 dex low, not high |
| Cross-survey at D >= 0.75 | combined 0.44 per 10^4 (0.09-1.28); chance of this split 2% (7% excluding T) |

## T3. Kill tests

| explanation | status | evidence |
|---|---|---|
| F: parallax pulled by an orbit (the APOGEE/GALAH fault) | dead | A one-year mimic needs K = 12-16 km/s (expected RV std 9-12); observed 0.9-1.1 for T and S1. For S2, 4.4 against 10 has p = 2e-10. The lead's fault cases show RUWE 1.6-24 and DR4 parallax 6-50% smaller; these three show neither |
| F: parallax, any bias that changes with the data span | dead | DR2, DR3 and DR4 agree within 1.1%. TGAS sits 10.9 sigma from the fault value for T and 3.0 sigma for S2 |
| F: fixed per-star parallax bias | **open** | No mechanism known; only a parallax from outside Gaia tests it |
| F: photometry; wrong star; LAMOST metal content | dead | Grey within 0.05 mag in Gaia, 2MASS and WISE. No neighbours and RVs agree. RVS ANN puts 29/30 subdwarfs below -0.5, but these three at -0.18 to -0.28 |
| N: subdwarf; merger; young star behind a disc | dead | Metal content and UV; wrong sign; no IR excess or emission |
| N: helium-rich dwarf | untestable here | No known field population |
| N: stripped helium-core star (0.2-0.6 Msun at face-value gravity) | disfavoured | Needs a dark companion (the light is a single undiluted G spectrum). Chance of hiding each orbit at P = 1000 d: T 1.0%, S1 1.2%, S2 18%; at 100 d: 0.2%, 0.25%, 3.5%. Joint 2e-5 to 2e-7. Whether such a remnant can sit at 5,800 K and 0.45 Lsun was not modelled |
| H2: edge-on opaque band blocking 53-60% | not a viable population | Chance of alignment 3e-4 at 6 au, so 70% or more of stars would need one |

## T4. Adversarial pass
- **"4 sigma" depends on how sigma is defined.** V2 misses all three. Their rank in the faint tail (1-3 of 18,579) does not depend on it.
- **The gravities conflict.** Pipelines disagree by up to 0.4 dex on the same spectra. S1's line shape failed its gate. An alpha label moves S2's line-shape result from -4.2 to -1.4 sigma.
- **Several tests came after seeing data.** The RVS gravity test, the alpha label and all of Amendment 7 were added after looking. The S1 APOGEE and LAMOST-TESS values come from the laptop hand-back; I did not re-derive them.
- **The ecliptic-latitude clustering** (26.4-27.6 deg) is unexplained and was noticed after the fact.
- **LAMOST shows three; APOGEE and GALAH show none.** That is a 2-7% coincidence. S1's low-resolution LAMOST RV (-49.5) disagrees with the other measurements (-37.8 to -39.2), which is likely the known low-resolution offset.

## Not done
- TESS or ZTF light curves.
- S2 in the UV.
- A parallax from outside Gaia.
- High-resolution spectra of T and S2. SDSS-V has targeted them, but they were not observed by DR19.
- Stellar-evolution models of stripped remnants.
- My own reduction of S1's APOGEE spectrum.

Files: `CRITERIA.md` (7 amendments), `results.json`, `png/census_d300.png`, `png/gravity_vs_normal.png`, `scripts/`, `cache/` (`t3_stripped_vs_fault.json` and `t3_tgas_dr2.json` are new).
