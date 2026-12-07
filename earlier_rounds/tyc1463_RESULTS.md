# TYC 1463-557-1: a small star, or a normal star with half its light missing?

**Answer: grade B. Neither reading is excluded.** The two spectra that can measure surface gravity disagree:
- LAMOST says the star is compact.
- Gaia's spectrometer (RVS) says it is normal-size.

Other findings:
- The brightness has not changed since 1895.
- No sibling turned up among about 3,700 tested nearby G dwarfs.
- A glowing screen around the whole star is ruled out unless it is colder than about 9 K.

No known natural class explains the star, and nothing requires more than natural physics. "Unexplained" is the right word.

Terms:
- **H1**: the star really is small (radius 0.65 Rsun).
- **H2**: it is a normal 0.95 Rsun star with 53% of its light blocked equally at all wavelengths.
- **logg**: surface gravity; a smaller star of the same mass has higher logg.
- **sigma**: the calibration scatter.

## Prior work and what is new here (T6)

- SIMBAD lists one paper on the star (Ruiz-Dern+2018, a calibration list), and a web search found no other.
- No known class of near-solar-metallicity G dwarfs sits 0.5-1 mag below the main sequence:
  - helium-rich field dwarfs are not observed;
  - pre-ELM/sdA stars, stripped stars and hot subdwarfs are far smaller or hotter.
- Zackrisson+2018 proposed the parallax-versus-spectrum test; their candidate turned out to have a companion.
- Frémat+2023: Gaia vbroad is biased high below about 10 km/s.

New in this work:
- a gravity calibration on about 9,000 stars from two spectrographs;
- a check of whether each gravity is really spectroscopic;
- a brightness history from 1895 to 2024;
- far-infrared energy balance;
- a census of siblings in GALEX.

Blocked by the proxy: LAMOST spectra, DASCH, ASAS-SN. The Gaia data server returned 503 at both probes.

## T1. Gravity (the deciding test)

Each pipeline's logg was calibrated against "luminosity logg", computed from Gaia luminosity, spectroscopic Teff and a mass relation.
- Sample: 9,059 unreddened LAMOST G dwarfs at 100-300 pc.
- H2 predicts luminosity logg 4.45. H1 predicts 4.66 (0.7 Msun) to 4.77 (0.9 Msun).
- z is the distance in sigma between the target's reading and the prediction.

| gravity source | calibration (scatter) | target | z (H2) | z (H1, 0.7 Msun) | z (H1, 0.9 Msun) |
|---|---|---|---|---|---|
| LAMOST LASP (blue arm, Mg b) | 4.425 + 1.53(x-4.45) (0.055) | 4.657 | **+3.06** | -1.18 | -3.40 |
| LAMOST CNN (same spectrum) | 4.418 + 0.83(x-4.45) (0.056) | 4.603 | +2.44 | +0.13 | -1.08 |
| Gaia DR4 RVS ANN (Ca II triplet) | 4.370 + 0.60(x-4.45) (0.057) | 4.337 | -0.59 | **-2.78** | **-3.92** |

- **LAMOST:** of 545 normal stars matched in Teff, [Fe/H] and luminosity, none reads as high as the target in either LAMOST pipeline.
- **RVS:** its reading is ordinary for a normal-size star.
- **The disagreement is a known LAMOST pattern.** Among ordinary stars, 31% of LAMOST high-gravity outliers read normal in RVS, and the target's full three-number pattern occurs in 1 of 7,361 normal stars.
- **Each pipeline responds to gravity, and the three used here come from the spectrum, not from luminosity.** I checked this on 829 dust-reddened stars, which follow their true luminosity, not their apparent one.
- **H1 predictions are extrapolations.** Only 5 calibration stars lie above 4.65.
- **The DR4 "calibrated" GSP-Spec logg (4.82) is not independent.** Adding absolute magnitude to the fit cuts its residual from 0.068 to 0.018 dex. The raw value (3.90) carries no gravity information.
- **Result under the pre-registered rule:** H2 is not excluded, since that needs 3 sigma in both LAMOST pipelines. RVS disfavours H1 at 2.8-3.9 sigma.
- **Line-wing comparison:** not done, because no spectra were reachable.

## Other tests

| test | result |
|---|---|
| T2 rotation | **No period.** TESS sectors 23 and 50 give different peaks (4.7 d, 6.6 d) at 0.01%. Injected 0.02% spots are recovered 100% at 0.5-6 d. Gaia DR4 lists no rotation. DR3 vbroad 12.8 +- 4.7 km/s used a wrong 5000 K template (same-Teff stars with that template have a median of 11.8 km/s). DR4 with a 5750 K template gives 6.4 +- 0.8 km/s (flagged invalid). A true 12.8 km/s would mean a 2.6-3.7 d period and large spots, which TESS excludes. **R sin i is not measurable.** |
| T3 history (target minus about 50 field stars, mag) | AC2000 1895.8: -0.08 +- 0.12. POSS-I: -0.08 +- 0.11. POSS-II: -0.01 +- 0.08. Tycho 1991: +0.02 +- 0.12. APASS ~2011: -0.04 +- 0.014 (2.7 sigma, one of 9 trials). Gaia DR4-DR3: -0.014. NEOWISE W1 2014-2024: scatter 0.006, trend +0.006/decade. TESS: no dip deeper than 0.07%. DR4: NON_VARIABLE. **A 0.83 mag change since 1895 is excluded at more than 6 sigma.** |
| T4 cold dust | No IRAS or AKARI source. No excess at WISE W3/W4. **A half-shell re-emitting 0.45 Lsun is excluded unless it is colder than 9 K (farther than about 1,000 au)** from IRAS, AKARI and WISE; with approximate Planck limits it is excluded at all temperatures. **An edge-on band must lie beyond about 6 au (colder than 110 K).** A screen that does not re-emit heat cannot be tested. |
| T5 population | 11,356 stars within 100 pc (0.6 < BP-RP < 1.0). All 123 with Delta >= 0.3 plus 4,000 random controls were queried in GALEX. 1,356 have good NUV (about 3,718 stars effectively). Sequence: Delta = -0.044 + 0.562 uvx + 0.315(BP-RP-0.8), scatter 0.124 (uvx = NUV excess). **Flagged: 1, the target (+5.4 sigma). Siblings: 0.** The other 5 UV-tested stars with Delta >= 0.5 lie on the metal-poor sequence. Of the 11 untested, 10 are halo stars; TYC 1736-1943-1 (DR4 orbit) is untested. Injection recovery: 84% at 0.83 mag. **Limit: fewer than 9.6x10^-4 of these stars (95%).** Sign-flip control: 96 (binaries). |
| T7 adversarial | Excluded: wrong star (only two G ~ 19.8 sources within 60"); composite spectrum (29 RVS transits, RV scatter 0.94 against 1.30 errors, no double lines, RUWE 0.93/1.05); Gaia-only photometry fault (every survey since 1895 agrees); distance (DR3, DR4 and TGAS agree to 3%). **Soft point:** spectroscopic Teff spans 5566-5761 K. At 5566 K the deficit would be only about 0.43 mag, but the colour would then be 3 sigma too blue. |

**Near-miss, outside the pre-set Delta >= 0.5 cut and not vetted:** LSPM J0544+7542 (Gaia DR3 503157690766684032).
- Delta 0.42, UV-faint, [M/H] +0.33 to +0.45.
- It may be about 0.8 mag faint for its metallicity, like the target, and needs the same checks.

## Weak points
- The H1 gravities are extrapolated, and the H1 masses are arbitrary (no stellar model gives 0.65 Rsun at 5,700 K with near-solar metals).
- LAMOST is one spectrum, and its two pipelines are not independent.
- The RVS Teff is 1.5 sigma cool, which could drag its logg down.
- T5 covers only the 33% of stars with good GALEX data.
- The Planck limits are approximate.
- The target was picked as the most extreme of about 19 candidates.

## Not done
- Line-wing test.
- DASCH and ASAS-SN (blocked).
- Gaia epoch photometry (503).
- Queries of Herschel, SCUBA-2 and the Planck catalogue.
- Vetting of the near-miss.

**What would settle it:** a high-resolution spectrum (R >= 40,000) analysed differentially against solar twins for logg and Teff, the Gaia RVS mean spectrum, and a season of photometry to measure the rotation period.

Files: `results.json`, `CRITERIA.md` (with amendments), `png/`, `scripts/`, `cache/`.
