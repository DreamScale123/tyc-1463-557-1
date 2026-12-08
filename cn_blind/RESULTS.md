# RESULTS - agent cnblind (blind second derivation of the CN 3883 / under-luminous dwarf question)

## Five-line answer

1. Yes. Among LAMOST F/G dwarfs with [Fe/H] > -0.4 lying >= 0.75 mag below my main-sequence ridge on BOTH Gaia DR3 and DR4 parallaxes, 13 of 129 are CN-strong (z > 4), against 7 of 2,545 teff/[Fe/H]/S/N-matched normal-luminosity dwarfs (one-sided Fisher p = 2.5e-13).
2. Matching on Gaia BP-RP instead of spectroscopic temperature gives the same: 12 of 129 against 5 of 2,555 (p = 4.6e-13).
3. The effect switches on at the depth cut. It does not grow gradually: 0 to 0.7% CN-strong in every bin from 1 mag above to 0.75 mag below the ridge, then 9-10% at >= 0.75 mag below.
4. The excess is a tail, not a shift. The median CN residual of the too-faint stars equals that of the normals. It sits almost entirely in the near-solar-metallicity too-faint stars: 10 of the 12 with LAMOST [Fe/H] > -0.2 are CN-strong (their matched normals: 1 of 215). Among the 117 at -0.4 < [Fe/H] <= -0.2, 3 are CN-strong (matched normals: 6 of 2,290).
5. The excess survives the same-plate, repeat, false-band, Ca II K, second-CN-band and temperature tests (numbers below). The CN-strong stars have normal CH (G band). That points to N rather than C, but LAMOST resolution cannot settle it. **Grade A**, with the caveat that the class is 13 stars.

Criteria were fixed in CRITERIA.md (sha256 676cd7b3a9813049942c9e4ba8f2ae9cf4287344c639ea1e4291c0bcc26a6240,
16:52:02 UTC) before any too-faint spectrum was downloaded or measured. No criterion was changed afterwards. The earlier
pass's numbers and files were not seen.

## Prior work and what is new here

I spent about 15 minutes searching the web and arXiv listings. Each entry gives one line on how it differs:

1. Farihi et al. 2018, MNRAS (arXiv 1804.01989): about 600 carbon dwarfs, 30-60% of them in the halo, with the bulk BELOW the thin-disc main
   sequence. Differs: these are C2/CN carbon stars (C/O > 1), mostly metal-poor, and were selected as carbon stars rather than by
   under-luminosity at near-solar [Fe/H].
2. Farihi, Sanders et al. 2025, MNRAS 543, 851 (arXiv 2509.06829): 1,003 main-sequence carbon stars, predominantly a
   metal-poor halo population. Differs: as above.
3. Escorza et al. 2019, A&A 626, A128 (arXiv 1904.04095): Ba dwarfs and CH subgiants with white-dwarf companions,
   near-solar to mildly metal-poor, C- and s-process-rich, placed on the Gaia HR diagram. Differs: selected as known
   Ba/CH stars and binaries, not by luminosity. They are C-rich (CH strong), whereas my CN-strong stars have normal CH.
4. Yamaguchi et al. 2025 (arXiv 2512.07972): 40 Ba dwarfs among 160 main-sequence stars in Gaia DR3 astrometric WD+MS binaries,
   some with strong carbon bands. Differs: selected by astrometric orbit, which my cuts exclude.
5. Tang et al. 2019 (arXiv 1812.01656) and 2020 (arXiv 2001.11161), plus Martell & Grebel 2010 (SEGUE): CN-strong,
   N-rich field stars from the CN/CH bands in LAMOST/SDSS. Differs: giants with [Fe/H] < -1 (globular-cluster escapees),
   not dwarfs, and no luminosity selection.

I did NOT find the class described: near-solar-metallicity, astrometrically single, CN-strong F/G dwarfs that are
under-luminous for their colour. Known channels that make CN/CH-strong dwarfs are mass transfer (Ba/CH/dC stars) and
globular-cluster second generation (N-rich, often He-rich, metal-poor). Neither is known at near-solar [Fe/H] with
under-luminosity. As far as I can tell, this test is new.

## What was done (numbers)

### Selection
- Input: the allowed columns of gravcensus/out/lamost_stars.csv (1,268,585 rows). I spot-checked 20 random rows. Gaia
  columns match gaiadr3 exactly (20/20). For single-spectrum stars, teff/logg/feh/snr equal LAMOST DR10 exactly; for
  multi-spectrum stars they are combined values, and snr = max snrg. The column `ks` is empty. `plx4` is filled for only
  43,516 rows (unknown selection), so I did not use it.
- Base sample (CRITERIA section 2, input-table values): 810,351 stars. Ridge: 8-times-clipped median of M_G(DR3) in
  0.02-mag BP-RP bins (work/ridge.txt).
- Gaia DR4: one upload query (26,106 DR3 ids -> dr3_neighbourhood -> gaia_source) plus the three NSS tables, all within
  16:38-16:46 UTC. esa_done was touched at 16:46:31 and no later requests were made. Median M_G(DR4) - M_G(DR3) for 4,603
  random normals = -0.031 mag. This value (c4) defines the DR4 ridge.
- Depth3 >= 0.75: 298 stars. Of these, 169 also have depth4 >= 0.75 and pass the DR4 quality and binary cuts (failures: 184
  depth4 < 0.75 before c4, 41 in NSS tables, 40 with NSS astrometry, 11 without DR4). After the LAMOST DR10
  chosen-spectrum cuts (snru >= 10, snrg >= 30, teff, logg, [Fe/H]), 131 remain. 129 of them have usable blue spectra (2 fail
  the 90%-good-pixel rule). **Feasibility gate passed** (>= 15 too-faint, >= 2,000 comparison stars).
- Without the c4 zero-point term, 79 too-faint stars would be usable: 11 CN-strong (teff, p = 2.4e-13) and 10 (colour).
- Comparison pool: 16,000 normals looked up in LAMOST (12,000 importance-sampled towards the too-faint stars'
  teff/[Fe/H]/colour, plus 4,000 random), of which 10,351 pass all cuts. 20 nearest per too-faint star, without replacement.
- 6,070 spectra were downloaded (356 MB, www.lamost.org, at most 2 connections).

### Main count (primary rule z(CN3883) > 4; secondary rule residual > 99.5th percentile of normals)

| matching | k / n (too-faint) | K / N (normal) | Fisher p (one-sided) | secondary k/n vs K/N, p |
|---|---|---|---|---|
| spectroscopic teff | **13 / 129** (10.1%) | **7 / 2,545** (0.28%) | 2.5e-13 | 14/129 vs 14/2,545, p = 4.1e-12 |
| Gaia BP-RP | **12 / 129** (9.3%) | **5 / 2,555** (0.20%) | 4.6e-13 | 14/129 vs 12/2,555, p = 1.0e-12 |

Robustness checks below were not pre-registered (teff matching):
- z > 3: 16/129 vs 19/2,545. z > 5: 13/129 vs 4/2,545.
- CN model without the logg term: 13/129 vs 9/2,545.
- Model-free test (each star against the raw index of its own 20 matches): 14 of 128 at z > 4.

The 13 CN-strong too-faint stars (teff choice) are listed below with their colour-choice z. All are in members.csv. They lie on 13 different plates and nights.

| Gaia DR3 | LAMOST obsid | depth DR3 / DR4 | Teff | [Fe/H] | snru | z (teff) | z (colour) | same-plate dz | repeat z |
|---|---|---|---|---|---|---|---|---|---|
| 817780125554614912 | 627414139 | 1.33 / 1.35 | 5874 | -0.18 | 60 | 27.3 | 20.1 | 27.4 | - |
| 2106483035498342784 | 362011020 | 0.89 / 0.92 | 6005 | -0.07 | 22 | 14.5 | 13.3 | 14.3 | - |
| 3368481350618997248 | 198008016 | 1.02 / 1.04 | 5649 | -0.14 | 13 | 13.9 | 11.9 | 15.0 | 13.0 |
| 2801439667752310656 | 164903042 | 0.90 / 0.83 | 6272 | -0.09 | 14 | 12.3 | 9.9 | 12.4 | - |
| 1443899667691528192 | 527115081 | 0.76 / 0.80 | 5584 | -0.38 | 24 | 11.9 | 11.6 | 12.5 | - |
| 3743222882190533248 | 425007210 | 0.93 / 0.94 | 5855 | +0.20 | 14 | 11.2 | 9.1 | 10.8 | - |
| 3089561600274495360 | 313116204 | 0.99 / 1.01 | 5813 | +0.04 | 30 | 10.8 | 10.3 | 10.2 | - |
| 3250799865182627584 | 67404187 | 0.79 / 0.78 | 6101 | -0.15 | 14 | 10.4 | 7.4 | 11.5 | - |
| 3142473505714942464 | 769408072 | 0.87 / 0.89 | 6105 | -0.05 | 23 | 8.7 | 8.6 | 9.2 | 8.2 |
| 1467304353237241984 | 202514203 | 0.95 / 1.00 | 6009 | -0.40 | 18 | 8.3 | 7.2 | 8.8 | - |
| 1605200806625496576 | 237806130 | 0.86 / 0.75 | 5910 | -0.39 | 11 | 7.7 | 6.5 | 7.4 | - |
| 651313309195592704 | 734908145 | 0.83 / 0.83 | 6040 | +0.03 | 28 | 6.3 | 5.1 | 6.4 | 6.5 |
| 3272792090603037056 | 260111072 | 0.87 / 0.89 | 6254 | -0.01 | 18 | 6.1 | 0.9 | 4.8 | 3.5 |

(DR4 depth includes c4. The CN-strong set is the same under both matching choices except 3272792090603037056, which is
not CN-strong in the colour model.)

### Dose and direction (DR3 depth, teff model, 300 random cut-passing stars per bin)

| depth bin (mag, + = below) | CN-strong k / n | fraction | median z | [Fe/H] > -0.2: k/n | [Fe/H] <= -0.2: k/n |
|---|---|---|---|---|---|
| -1.0 to -0.5 (above) | 0 / 296 | 0.0% | -0.01 | 0/213 | 0/83 |
| -0.5 to -0.25 | 1 / 299 | 0.3% | -0.19 | 1/218 | 0/81 |
| -0.25 to +0.25 | 1 / 292 | 0.3% | -0.03 | 0/115 | 1/177 |
| +0.25 to +0.5 | 2 / 291 | 0.7% | -0.31 | 1/179 | 1/112 |
| +0.5 to +0.75 | 0 / 293 | 0.0% | -0.16 | 0/91 | 0/202 |
| >= 0.75 (DR3 only) | 18 / 201 | 9.0% | +0.17 | 12/18 | 6/183 |
| >= 0.75 DR3 and DR4 (main sample) | 13 / 129 | 10.1% | +0.07 | 10/12 | 3/117 |

The effect switches on at a depth. It does not rise gradually: nothing above background (<= 0.7%) up to 0.75 mag below, then
9-10%. The [Fe/H] split was not pre-registered. Stars at >= 0.75 on DR3 that fail the DR4 confirmation: 5 CN-strong of 72.

### Break tests (each one line)

- **Same plate:** 124 too-faint stars have >= 3 same-plate, same-spectrograph neighbours (938 spectra, |dTeff| <= 300 K).
  After subtracting the neighbours' median residual, all 12 CN-strong stars with neighbours stay above 4 sigma (dz 4.8-27.4).
  One more star (z 3.9) reaches 4.3. The 13th CN-strong star has only 2 neighbours (dz 8.8). Null rate (each neighbour against the others on its plate): 4 of 917 (0.44%). Median plate offset
  -0.002 mag.
- **Repeat:** 66 too-faint stars have a second usable spectrum (Spearman rho = 0.54 between the two residuals). Of the 4
  CN-strong stars with a repeat, 3 are again > 4 sigma (13.9 -> 13.0, 8.7 -> 8.2, 6.3 -> 6.5) and 1 drops to 3.5 (6.1 -> 3.5).
- **False band** (CN windows +140 A): 0/129 too-faint vs 4/2,545 normals at z > 4. The group median offset is -0.41 sigma (p = 2e-4,
  opposite sign to CN). CN-strong vs other too-faint: median -0.45 vs -0.38 (p = 0.97). No false-band tail.
- **Ca II K:** 0/129 vs 4/2,545 at z > 4. Group median -0.37 sigma (p = 0.001, weaker). CN-strong vs other too-faint:
  -0.72 vs -0.38 (p = 0.49). No tail.
- **Second CN band (Lick CN1, 4142-4177 A):** z > 4 in 7.8% of too-faint vs 1.2% of normals. Median z of the 13 CN-strong
  = +5.9 (other too-faint +0.27; p = 1e-8). The 4216 band confirms CN.
- **Other indices** (group medians, too-faint minus normal, sigma units, teff model): G4300 (CH) -0.38, Na D -0.58,
  Mg b -1.12, Fe5270 -0.22, Fe5335 -0.01. For the 13 CN-strong stars: G4300 -1.0 (CH NOT enhanced), Mg b +2.05,
  Na D +1.83 (both gravity-sensitive), Fe5270 -0.44, Fe5335 -0.08 (iron consistent with the LAMOST [Fe/H], so they are
  not metal-poor stars with an overestimated [Fe/H]). In the colour model every line index of the too-faint group is about 1 sigma
  stronger (CN +1.15, G4300 +1.16, Fe5270 +1.14, Mg b +0.98, false band -0.75). The likely reason is that the too-faint stars are less reddened at
  fixed observed colour (DR4 GSP-Phot E(BP-RP) median 0.024 vs 0.078 for random normals). The tail count is unchanged.
- **Temperature consistency:** LAMOST teff minus teff predicted from BP-RP and [Fe/H] (fit on normals): median -27 K for
  too-faint vs -16 K for comparison stars (scatter 66 K, p = 0.02). For the CN-strong stars it is -4 K, and no too-faint star is
  below -200 K. So the spectra are not of cooler stars with bluer colours. Flag: Gaia DR4 GSP-Phot teff is 218 K cooler than LAMOST
  for the 13 CN-strong stars (other too-faint +40 K, p = 3e-8). A 200 K error would add only 0.065 mag to CN (median residual
  0.33 mag needs 450 to > 3,000 K), and it would strengthen G4300 by 0.78 A and Fe5270 by 0.26 A, which are not seen
  (-0.20, -0.05). I read the GSP-Phot offset as the XP spectra responding to the blue absorption plus the parallax prior.
- **CN-strong normal stars (7 of 2,545; figs/cnstrong_normals.png):** 2 show a real CN bandhead (logg 4.05 and 4.13,
  [Fe/H] -0.35/-0.38: probably subgiants filed as dwarfs). 1 has an anomalous H&K region (Ca K z = -10.6; bad continuum
  or activity). 4 are marginal (z 4.6-5.2) at snru 13-25.
- **Others:** LAMOST fibre-to-Gaia offset median 0.27" (normals 0.25"), none > 3". LAMOST vs DR4 RV differs by > 20 km/s for 3 of 128
  too-faint stars, including 1 CN-strong star (1605200806625496576, 38 km/s, probable spectroscopic binary). GALEX AIS NUV
  (VizieR Harvard): all 13 CN-strong stars detected, NUV-G residual -0.46 to +0.37 mag (normal scatter 0.11), so no hot
  white-dwarf companion. Too-faint group median -0.05 vs comparison 0.00 (lower reddening). SIMBAD (5"): no CN-strong star is
  a known carbon/Ba/CH star (10 not in SIMBAD, 1 "Em*" from a LAMOST/TESS list, 1 PM*, 1 *). Kinematics: median |RV|
  18 km/s, none > 100 km/s (disc-like).

### Figures
- figs/look.png: the six highest-z too-faint spectra (red) against the median and 16-84% range of their 20 teff-matched
  normals, 3800-4400 A. A depression shortward of the 3883 bandhead is visible in all six. The strongest star also shows the 4216 band.
- figs/cnstrong_normals.png: the 7 CN-strong comparison stars. figs/depth_z.png: z against depth for the dose sample.

## What I could not check

- Abundances: no [C/Fe], [N/Fe], s-process or He. CN strong with CH normal suggests nitrogen, but at R ~ 1800 this is not
  proof.
- Proper motions and full 3-D kinematics, ages, per-star extinction maps (no dust map host), and white-dwarf companions
  cooler than about 10,000 K. GALEX tests only hot companions.
- Normal stars were screened for binarity with DR3 only, because DR4 was fetched just for candidates and 5,000 random
  normals. The too-faint stars had DR4 binary cuts on top. The asymmetry makes the too-faint sample cleaner, not dirtier.
- The ridge is a clipped median of a turnoff-rich magnitude-limited sample, with no extinction correction, so "0.75 mag below" means
  M_G about 4.8 at BP-RP 0.77 (ridge 4.08). By my rough estimate, not computed from isochrones, that is about 0.2-0.4 mag below a
  solar-metallicity zero-age main sequence. Most too-faint stars (117 of 129) are ordinary slightly
  metal-poor unevolved dwarfs. I do not know whether the earlier pass used the same definition (blind).
- The [Fe/H] concentration (10/12) and the GSP-Phot offset were found after the main count. They are exploratory, not
  pre-registered.
- Trials: 2 matching choices x 2 thresholds were pre-declared. All four give p < 5e-12.

## Files
RESULTS.md, results.json, CRITERIA.md, LOG.md, members.csv (131 too-faint, all measurements/flags), normals.csv (5,100 rows:
both comparison samples), scripts/ (s01-s30), figs/look.png (+ cnstrong_normals.png, depth_z.png). Work files are in work/.
Raw spectra are in raw/ (untrusted, 356 MB).
