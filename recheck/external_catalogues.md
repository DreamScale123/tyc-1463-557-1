> This is the checker's report as written. It audits the note as it stood in the first commit of this
> repository, before correction. The working files it refers to (scripts/, out/, raw/, data/) are not included.

# Independent audit of non-astrometric numbers (noteaudit_ext)

Started 18:55 UTC 2026-12-07. Part A written blind (note not read until Part A was complete).
Star order: T = Gaia DR3 1247688175582546688 (TYC 1463-557-1), S1 = 817780125554614912, S2 = 369906845803082880,
S3 = 4991372058087030144, S4 = 5040370900425205760. Positions confirmed with gaiadr3.gaia_source (data/gaia/gaia5.csv).
Gaia DR4 exists in the ESA archive (gaiadr4.*); DR3->DR4 ids are identical for all five (dr3_neighbourhood, sep 0.15-0.28 arcsec).

## PART A (blind)

### A1 LAMOST (VizieR V/162 = DR11 v1, all 16 tables; also V/146 DR1, V/149 DR2, V/153 DR4, V/164 DR5, V/156 DR7)
Resolving powers: LRS R ~ 1,800 (370-900 nm); MRS R ~ 7,500 (blue 495-535 nm, red 630-680 nm).

| star | mode | nights / exposures | S/N | Teff | log g | [Fe/H] | pipeline |
|---|---|---|---|---|---|---|---|
| T | MRS only (no LRS spectrum in any release; an LRS input-catalogue entry 2017-05-06 with a 4.1" offset fibre exists, but no spectrum was released) | 1 night (2023-06-01, ObsID 1125515197), 3 single exposures + 1 coadd | coadd S/N 187 (B), 265 (R); singles 89-104 (B), 130-150 (R) | 5761 +- 61 | 4.657 +- 0.051 | -0.272 +- 0.032 | LASP (MRS parameter table dr11sm) |
| T | same coadd | | | 5640 | 4.603 | -0.295 ([M/H] -0.284, [a/M] 0.007) | MRS CNN (same table) |
| S1 | LRS | 1 spectrum 2018-01-05 (ObsID 627414139) | S/N g 230, r 266 | 5874 +- 19 | 4.473 +- 0.024 | -0.176 +- 0.011 ([a/M] 0.16) | LASP (dr11sl; identical in DR7 V/156) ; subclass G4; LRS RV -49.5 +- 3.5 km/s |
| S1 | MRS | 9 nights (2018-12-14 .. 2021-04-04), 41 single exposures; 4 nights have parameters (2019-01-12, -26, -27, -28) | coadd B S/N 169, 49, 79, 163 | 5755, 5813, 5797, 5789 (+-60-180) | 4.391, 4.401, 4.402, 4.419 (+-0.06-0.15) | -0.366, -0.342, -0.349, -0.354 | LASP |
| S1 | MRS same 4 | | | 5807, 5935, 5850, 5823 | 4.437, 4.470, 4.572, 4.437 | -0.128, -0.063, -0.145, -0.188 | CNN |
| S2 | MRS only | 1 night (2020-10-29), 3 exposures + coadd | coadd 107 (B), 150 (R) | 5672 +- 50 | 4.499 +- 0.044 | -0.253 +- 0.029 | LASP |
| S2 | same | | | 5652 | 4.604 | -0.274 | CNN |
| S3, S4 | NOT in LAMOST (no rows in any DR1-DR11 table; Dec -44.6 and -24.1 are outside/at edge of LAMOST footprint) | | | | | | |

MRS RVs (coadds): T +0.50 +- 0.42 (Gaia DR3 RV -0.03 +- 0.31); S1 -39.06, -39.60, -39.12, -38.93 (Gaia -38.22 +- 0.26; scatter 0.3 km/s over 16 d); S2 -13.38 (Gaia -12.53 +- 1.04).
MRS single-exposure RVs for T within the one night span -1.8 to +1.2 km/s (B+R, errors ~0.5-0.6).

### A2 APOGEE DR17 (VizieR III/286 = full allStar, 733,901 rows)
None of the five is in APOGEE DR17 (5" cone). Control: same table returns 284 / 151 / 120 APOGEE stars within 1 deg of T / S1 / S2 (nearest 286", 591", 237"), 0 near S3, S4.
Documentation: allStar data model (data.sdss.org) defines LOGG (from PARAM) as "Empirically calibrated parameter array, using ASPCAP stellar parameters fit + calibrations" and LOGG_SPEC (= FPARAM[1]) as "ASPCAP spectroscopic surface gravity". So the published LOGG is a calibrated value, not raw. (sdss4.org documentation pages blocked by proxy: 403.) From memory, not verified here: DR16/17 dwarf calibration references include asteroseismic and isochrone-based gravities.

### A3 Surface gravities for T and S1 (every source found)
Legend: SPEC = from the spectrum only (no parallax/luminosity for that star); PLX = uses parallax / luminosity / isochrones for that star.

| source (table) | T log g | S1 log g | type |
|---|---|---|---|
| LAMOST DR11 MRS LASP (V/162/dr11sm) | 4.657 +- 0.051 (1 coadd) | 4.391, 4.401, 4.402, 4.419 (4 epochs) | SPEC (R~7500) |
| LAMOST DR11 MRS CNN (V/162/dr11sm) | 4.603 | 4.437, 4.470, 4.572, 4.437 | SPEC input (data-driven; labels from a reference survey) |
| LAMOST DR11/DR7 LRS LASP (dr11sl, dr7slrs) | none (no LRS spectrum) | 4.473 +- 0.024 | SPEC (R~1800) |
| Gaia DR3 GSP-Spec MatisseGauguin (gaiadr3.astrophysical_parameters, raw) | 4.52 [4.29, 4.72] (flags: vbroadM=1, fluxNoise=1) | 3.14 [3.02, 3.45] (fluxNoise=1) | SPEC (RVS, R~11,500) |
| Gaia DR4 GSP-Spec MatisseGauguin raw (gaiadr4.ap_rvs.logg_gspspec) | 3.90 [3.86, 3.93] | 2.69 [2.29, 3.19] | SPEC |
| Gaia DR4 GSP-Spec MatisseGauguin CALIBRATED (logg_gspspec_calib) | 4.82 [4.81, 4.83] | 4.70 [4.67, 4.75] | **PLX**: flags_gspspec char 15 (loggCalibFlag) = 1 = "Astrometric log g calibration" for all five stars (DR4 doc Table 16.14) |
| Gaia DR4 GSP-Spec ANN (logg_gspspec_ann) | 4.34 [4.33, 4.36] | 4.08 [4.06, 4.11] | SPEC input; ANN trained on RVS spectra with APOGEE DR17 + GALAH DR3 labels (DR4 doc) |
| Gaia DR4 FLAME-spec (logg_flame_model_spec) | 4.55 | 4.48 | PLX (luminosity) |
| Gaia DR4 GSP-Phot (ap_xp.logg_gspphot) | 4.614 [4.613, 4.620] | 4.606 [4.600, 4.612] | PLX (XP + parallax); note A_G = -0.085 (negative) for all five |
| Gaia DR4 FLAME (ap_xp.logg_flame_model) | 4.59 | 4.57 | PLX |
| Gaia DR3 GSP-Phot | null (no GSP-Phot result for any of the five) | null | - |
| Gaia DR3 MSC logg_msc1 / msc2 | 4.60 / 4.50 | 4.40 / 4.49 | PLX (binary model with parallax) |
| Gaia DR3 rv_template_logg | 4.0 | 3.0 | template grid value, not a measurement |
| StarHorse 2021 (I/354) | 4.635 [4.623, 4.679] | 4.642 [4.637, 4.659] | PLX (isochrones) |
| TIC 8.2 (IV/39) | 4.844 +- 0.076 | 4.807 +- 0.076 | PLX (radius from parallax, mass from Teff) |
| APOGEE DR17, GALAH DR3/DR4, RAVE DR6, PASTEL, DD-Payne (J/ApJS/245/34) | not present | not present | - |
| Andrae+2023 XGBoost (J/ApJS/267/8) | not on VizieR (not found) | | NOT CHECKED |
| Zhang, Green & Rix 2023 XP (J/MNRAS/524/1855) | no row within 5" | no row | - |

Purely spectroscopic range: **T: 3.90 - 4.66 (n = 5: LASP 4.657, CNN 4.603, DR3 GSP-Spec 4.52, DR4 ANN 4.34, DR4 GSP-Spec raw 3.90)**; without the uncalibrated DR4 MatisseGauguin value: 4.34 - 4.66 (n = 4).
**S1: 2.69 - 4.57 (n = 6 sources, 14 values: LRS LASP 4.473; MRS LASP 4.39-4.42 x4; MRS CNN 4.44-4.57 x4; DR3 GSP-Spec 3.14; DR4 GSP-Spec raw 2.69; DR4 ANN 4.08)**; LAMOST alone 4.39-4.57.
Only LAMOST gives a precise spectrum-only log g that agrees with a normal dwarf (~4.4-4.66); the Gaia RVS raw values scatter widely (RVS S/N modest: rv_expected_sig_to_noise 78 for T, 70 for S1).

### A4 Effective temperature of T and S1
| source | T | S1 |
|---|---|---|
| LAMOST MRS LASP | 5761 +- 61 | 5755-5813 (4 epochs) |
| LAMOST MRS CNN | 5640 | 5807-5935 |
| LAMOST LRS LASP | - | 5874 +- 19 |
| Gaia DR3 GSP-Spec | 5688 [5589, 5762] | 5537 [5395, 5594] |
| Gaia DR4 GSP-Spec raw / calib | 5566 / 5482 | 5234 / 5230 |
| Gaia DR4 GSP-Spec ANN | 5583 | 5694 |
| Gaia DR4 GSP-Phot (PLX) / FLAME model | 5451 / 5338 | 5573 / 5440 |
| StarHorse (PLX) | 5772 [5599, 5862] | 5881 |
| TIC 8.2 (colour) | 5779 +- 123 | 5944 +- 126 |
| colour, (BP-RP)0, Mucciarelli, Bellazzini & Massari 2021 dwarf relation (coefficients typed from memory; gives 5684 K for the solar BP-RP 0.82, i.e. ~90 K low) | 5686 ([Fe/H] -0.27); ~5775 if shifted to the solar zero point | 5818 (~5905 shifted) |
| colour, V-Ks, Casagrande et al. 2010 (V from Tycho-2, E(B-V)=0 at 98 pc) | 5682 (V-Ks 1.62) | 6192 (V-Ks 1.29; poor Tycho V for S1) |
Quote for T: **Teff = 5700 +- 100 K (spectroscopic + colour range 5560-5780; DR4 GSP-Phot/FLAME 5340-5450 are parallax-driven and lower)**.
S1: ~5800 +- 100 K (LAMOST and colour; Gaia RVS lower).

### A5 Heavy-element content
| source | T | S1 | S2 | S3 | S4 |
|---|---|---|---|---|---|
| LAMOST MRS LASP [Fe/H] | -0.272 +- 0.032 | -0.342..-0.366 | -0.253 +- 0.029 | - | - |
| LAMOST MRS CNN [Fe/H] ([M/H]) | -0.295 (-0.284) | -0.06..-0.19 | -0.274 (-0.242) | - | - |
| LAMOST LRS LASP [Fe/H] | - | -0.176 +- 0.011 | - | - | - |
| Gaia DR3 GSP-Spec [M/H] raw | -0.23 [-0.30, -0.18] | 0.00 [-0.06, 0.04] | -0.13 [-0.35, 0.07] | +0.54 [0.50, 0.57] | none |
| Gaia DR4 GSP-Spec [M/H] raw / calib | -0.00 / -0.11 ([Fe/H] -0.13) | +0.10 / -0.13 | -0.12 / -0.21 | +0.55 / +0.59 | +0.18 / +0.07 (flags 999: unreliable) |
| Gaia DR4 GSP-Spec ANN mh_gspspec_ann | -0.277 [-0.291, -0.267] | -0.177 | -0.191 | +0.155 | -0.100 (flags 999) |
| Gaia DR4 GSP-Phot [M/H] (PLX) | -0.43 | -0.31 | -0.33 | -0.25 | -0.38 |
| StarHorse met (PLX, photometric) | -0.97 [-2.08, -0.92] | -0.89 | -1.58 | -0.93 | -0.92 |
| Gaia DR3 rv_template_fe_h | 0.0 | -0.25 | 0.0 | 0.0 | 0.25 |
Quote for T: **[Fe/H] ~ -0.27 +- 0.05 from LAMOST MRS (LASP and CNN agree) and DR4 ANN (-0.28); spectroscopic range -0.30 to 0.00 (the 0.00 is the uncalibrated DR4 MatisseGauguin value; calibrated -0.11)**. Parallax-driven photometric values (StarHorse -0.97, GSP-Phot -0.43) are lower because the fits use metal-poverty to explain the faintness; they should not be quoted as metallicity measurements.
S3: only Gaia RVS, and it says metal-rich (+0.5). S4: no reliable value (ANN flag 999).

### A10 Existing spectra (R > ~20,000)
| archive | query | five stars | control 18 Sco (60") | control tau Cet (60") |
|---|---|---|---|---|
| ESO Phase-3 ObsCore (archive.eso.org/tap_obs) | 5" cone | 0 rows each | 5,603 rows (HARPS 5,521, UVES, CORALIE, GIRAFFE) | 14,103 rows |
| ESO raw frames dbo.raw (SCIENCE) | 10" box | 0 rows each | 6,598 | 20,209 |
| Keck KOA (HIRES, KPF, ESI, LRIS, DEIMOS) | 10" box (CONTAINS is not honoured by KOA TAP, so box used) | 0 rows each | HIRES 397, KPF 63 | HIRES 1,304, KPF 913 |
| CADC CAOM2 (CFHT ESPaDOnS, Gemini GRACES/GHOST/MAROON-X, ...) spectra | 5" intersects | 0 rows each (several connection resets; retried until 200) | 105 | 1,261 |
| GALAH DR4 (Data Central TAP, mainspectable + mainstartable) | Gaia id | 0 rows; S3 field has no GALAH stars within 1 deg; S4 field has GALAH stars (5 shown) but not S4 | n/a | n/a |
| APOGEE DR17 (R~22,500 IR) | 5" | 0 | | |
| LAMOST | | only R~1,800 / ~7,500 | | |
Not reached in time: NOIRLab Astro Data Archive, OHP ELODIE/SOPHIE, MAST HST/IUE (see LOG). So: **no R > 20,000 optical spectrum found for any of the five in ESO, KOA, CADC or GALAH**; highest-resolution existing spectra are LAMOST MRS (R~7,500; T, S1, S2) and Gaia RVS (R~11,500, all five, not public as mean spectra: has_rvs = false).

### A12 Literature
ADS full-text search for every identifier: Gaia DR3/DR2 ids (DR2 id = DR3 id per LAMOST DR7 cross-match), TYC 1463-557-1 (and "TYC 1463-557", "TYC 1463"), TYC 2990-957-1, TYC 2800-1346-1, 2MASS J13454724+1815038 / J09182501+4330107 / J01144619+3752367 / J00112175-4437440 / J01272882-2403477, LAMOST J134547.22+181504.4 / J091825.01+433010.7 / J011446.25+375237.1, TIC 383477022 / 56932812 / 186385719 / 321981898 / 11649627: **0 papers for every name**. Controls: Gaia DR3 4373465352415301632 (Gaia BH1) -> 17 papers; TYC 8998-760-1 -> 70. No paper discusses these stars.
Zackrisson, Korn, Wehrhahn & Reiter 2018 (ApJ 862, 21; read from arXiv PDF):
1. Method: a nearly complete Dyson sphere acting as a grey absorber makes a star's spectrophotometric distance exceed its parallax distance; f_cov = 1 - (D_trig/D_spec)^2, and f_cov > 0.75 is needed for a factor-2 distance discrepancy.
2. Data: Gaia DR1 (TGAS) parallaxes x RAVE DR5 spectrophotometric distances (Ca II triplet spectra, R~7,500); after removing giants (log g < 2) and isochrone "glitches", 6 outliers with f_cov > 0.7 out of 8,365 stars; SEDs checked against APASS, 2MASS, WISE (no mid-IR excess in the two survivors, TYC 7169-1532-1 and TYC 6111-1162-1).
3. Follow-up: TYC 6111-1162-1 (late-F dwarf, V~10.8): 1 h FIES/NOT spectrum, R = 67,000, S/N ~70 per pixel at >500 nm, plus RV monitoring (FIES, MIKE).
4. Result: Teff 6150 +- 80, log g 4.24 +- 0.1, [Fe/H] +0.32 -- RAVE parameters largely confirmed; D_spec = 238 pc, about twice the DR1 parallax distance; RV variations show it is a single-lined binary.
5. Conclusion: the most plausible explanation is an astrometric solution corrupted by an unseen (possibly ~1 Msun white dwarf) companion, testable with later Gaia releases -- i.e. a mundane binary explanation, not a Dyson sphere.

### A6 GALEX ultraviolet
GUVcat AIS (VizieR II/335): T NUV = 15.789 +- 0.010 (no FUV); S1 NUV 16.224 +- 0.019; S3 NUV 17.933 +- 0.024; S4 NUV 17.970 +- 0.034, FUV 21.78 +- 0.30 (Nafl=17, i.e. artefact-flagged); **S2: no GALEX AIS source within 5"** (not checked at MAST GALEX GR6/7 for a non-detection limit). II/312 (GR5 AIS) returned nothing at any position (did not investigate).
Comparison sample (built here): LAMOST DR11 MRS dwarfs (CNN log g > 4, Teff 5300-6300, S/N > 30) within 2.5 deg of T, S1, S2, matched to GUVcat (3"), BP-RP 0.70-0.92, e_NUV < 0.08, no artefact flag, r_fov < 0.5 deg; targets excluded. n = 685 after a 3-sigma clip.
Fit: NUV - G = 5.446 + 7.097 x - 5.890 x^2 + 1.028 [Fe/H], x = BP-RP - 0.8, robust scatter 0.13 mag (no extinction correction; fields at |b| = 25-75 deg).
| star | NUV-G | [Fe/H] implied by NUV | catalogue [Fe/H] used | observed/predicted NUV flux |
|---|---|---|---|---|
| T | 5.192 | **-0.33 +- 0.13** | -0.27 (LAMOST) | 1.06 |
| S1 | 4.999 | -0.21 +- 0.13 | -0.30 (LAMOST LASP) | 0.92 |
| S3 | 5.874 | +0.23 +- 0.13 (extrapolated: calibrators span -0.71..+0.12) | +0.55 (Gaia RVS) | 1.35 |
| S4 | 5.101 | -0.21 +- 0.13 | -0.10 (DR4 ANN, flagged) | 1.11 |
T's UV is what a [Fe/H] ~ -0.3 dwarf of its colour should emit; no star is UV-bright by more than ~1.35x, and S3's excess is better read as its Gaia RVS metallicity (+0.55) being too high.

### A7 Is the deficit grey? (T)
Comparison: GALAH DR4 (mainspectable) stars with |BP-RP - 0.812| < 0.015, parallax/error > 20, RUWE < 1.2, E(B-V) < 0.05, parallax > 4 mas: n = 521. Absolute magnitudes from parallax, no extinction correction.
| band | M(T) | median M(sample) | deficit (mag) |
|---|---|---|---|
| G | 5.632 | 4.550 | 1.082 |
| BP | 5.955 | 4.870 | 1.085 |
| RP | 5.143 | 4.060 | 1.083 |
| H | 4.277 | 3.223 | 1.054 |
| Ks | 4.193 | 3.161 | 1.032 |
| W2 | 4.235 | 3.152 | 1.083 |
| NUV | - | - | ~1.02 (= G deficit + (-0.06) from A6, metal-matched) |
Largest band-to-band difference 0.053 mag (G/BP/RP/W2 vs Ks) = 5.0% in flux; the per-band sample spread is 0.37-0.40 mag and T's 2MASS errors 0.02-0.03 mag, so this is consistent with grey to within ~5%. J, W1, W3, W4 not in the GALAH table; T's own colours (J-Ks 0.43, Ks-W1 -0.004, W1-W2 -0.04, W1-W3 0.00) are normal for a G dwarf, so the deficit is the same there to within a few per cent (indirect).
Caveat on the size of the deficit: the median of a magnitude-limited sample at fixed colour includes subgiants/binaries; with a metal-matched sample ([Fe/H] -0.27 +- 0.15, n = 157) the G deficit is 0.98 mag; the sample's 25/50/75/90th percentiles of M_G are 4.24/4.55/4.78/4.95, so T (5.63) is 0.68 mag below even the 90th percentile.

### A8 Re-emitted power (T)
L_obs = 0.416 Lsun (M_G 5.632, BC_G +0.06), d = 98.4 pc, F_bol = 1.38e-12 W m^-2. Missing power P = L_obs. For a blackbody re-emitter of power f P: F_nu = f F_bol pi B_nu(T)/(sigma T^4).
No source within 60" in IRAS PSC/FSC (II/125, II/156A, II/338), within 20-60" in AKARI IRC/FIS (II/297, II/298), within 5' in Planck PCCS2 (J/A+A/594/A26) or ERCSC (VIII/88). WISE: W3 = 9.161 +- 0.032 (S/N 34, photospheric), W4 = 8.724 +- 0.383 (S/N 2.8, not a detection; flux 2.7 +- 1.0 mJy vs ~1.9 mJy photosphere).
Excess limits used: W1 3.4 mJy, W2 1.8 mJy (5% of photosphere), W3 0.8 mJy (3 sigma + 3% model), W4 3.8 mJy (measured excess + 3 sigma); IRAS FSC 0.2/0.2/0.2/1.0 Jy, AKARI IRC 50/120 mJy, AKARI FIS 2.4/0.55/1.4/6.3 Jy, Planck 0.7/0.55/0.3 Jy (catalogue completeness values typed from memory, approximate).
| T_dust | best band | blackbody flux if f = 1 | limit | max fraction f |
|---|---|---|---|---|
| 10 K | Planck 353 GHz (850 um) | 111 Jy | 0.3 Jy | 0.3% |
| 30 K | AKARI 90 um (Planck 857 GHz, IRAS 100 similar) | 25 Jy | 0.55 Jy | 2% |
| 100 K | WISE W4 22 um | 4.1 Jy | 3.8 mJy | 0.09% |
| 300 K | WISE W3 12 um | 4.05 Jy | 0.8 mJy | 0.02% |
| 1000 K | WISE W3 12 um (W2 similar) | 0.76 Jy | 0.8 mJy | 0.1% |
So at most ~0.1% of the missing power can emerge at 100-1000 K, ~2% at 30 K, ~0.3% at 10 K (the 10-30 K limits rest on approximate catalogue completeness values).

### A9 Variability (T)
TESS: sectors 23 (2020) and 50 (2022), SPOC 2-min light curves (CAOM at MAST; QLP/TESS-SPOC/TARS FFI products also exist). Later sectors not listed in CAOM (not checked further). PDCSAP, quality = 0, 2-min rms 1,110 ppm. Lomb-Scargle 0.2-13 d: strongest peak P = 4.77 d, semi-amplitude 0.009% (S23); P = 6.59 d, 0.011% (S50) -- different periods in the two sectors, at the level of the approximate detection threshold (~0.008% semi-amplitude, ~80 ppm); no coherent signal; PDCSAP suppresses periods >~10 d. CROWDSAP 0.999.
DASCH: dasch.cfa.harvard.edu and starglass.cfa.harvard.edu not reachable from here (no connection) -> NOT CHECKED.

### A11 GALAH DR4 faint-for-colour clean stars
GALAH DR4 mainspectable has `logg` ("Surface gravity adjusted via parallax information") and `logg_spec` ("Spectroscopic surface gravity (used for fitting)").
Clean sample: BP-RP 0.72-0.92, parallax > 4 mas, parallax/error > 20, RUWE < 1.2, flag_sp = 0, flag_fe_h = 0, E(B-V) < 0.05, rv_comp_nr <= 1 (no second RV component): n = 2,998. Reference = running median M_G vs BP-RP (biased slightly bright, which would only increase the count).
**Stars >= 0.6 mag below the median with [Fe/H] > -0.5: 0** (also 0 with only flag_sp = 0 and RUWE < 1.2). All 16 stars >= 0.6 mag below have [Fe/H] < -0.5 (median -1.22).
Trend (for [Fe/H] > -0.5): 0-0.2 mag below: logg_spec median 4.32 (n = 1,440); 0.2-0.4: 4.31 (n = 461); 0.4-0.6: 4.27 (n = 93, median [Fe/H] -0.40), while the parallax-adjusted logg rises 4.44 -> 4.50. Expected gravity if a star 0.5 mag faint were truly small at fixed Teff and mass: +0.2 dex (logg ~4.64). logg_spec does not follow; the faint stars are mostly metal-poorer.
So GALAH DR4 offers no comparison star like T (>= 0.6 mag faint, near-solar metallicity, clean).

### A13 Exposure-time estimate
Published figure used: FIES/NOT (2.56 m), R = 67,000, 1 h on TYC 6111-1162-1 (V = 10.83 from Tycho-2) gave S/N ~70 per pixel at >500 nm (Zackrisson et al. 2018, Sect. 4). Photon-limited scaling with flux, aperture area and resolution; same efficiency assumed for the 1.5 m and 4 m (aperture scaling only; no independent TRES figure obtained).
| target | 1.5 m | 2.56 m | 4 m |
|---|---|---|---|
| G = 10.6 (T), S/N 80, R 67k, per pixel (pessimistic) / per resel (2.5 px) | 218 / 87 min | 75 / 30 min | 31 / 12 min |
| G = 10.6, R 40k | 130 / 52 min | 45 / 18 min | 18 / 7 min |
| G = 11.2 (S1), R 67k | 315 / 126 min | 108 / 43 min | 44 / 18 min |
| G = 11.2, R 40k | 188 / 75 min | 65 / 26 min | 26 / 11 min |
Rule of thumb: ~0.5-1 h per star on a 2.5 m at R~40-67k; ~1.5-3.5 h on a 1.5 m; 10-30 min on a 4 m.

Part A complete 19:45 UTC.

## PART B (after reading onepager/note.html at ~19:41 UTC)
Extra checks made for Part B: APOGEE DR16 (III/284) for S1 and T: not present. SDSS DR19+ (Milky Way Mapper/astra) NOT CHECKED (data.sdss.org connection resets). Gaia DR3 for Zackrisson's candidate TYC 6111-1162-1: parallax 4.43 +- 0.09 mas (DR1 had 8.72), RUWE 4.99, non_single_star = 2, rv_amplitude_robust 22 km/s. GALAH probe of faint near-solar stars: out/a11_probe.txt. Re-emission grid 10-1200 K: worst case 2.2% at 30 K.

### B1 Statement-by-statement table (non-astrometric statements)
| # | note statement | my value | verdict | matters? |
|---|---|---|---|---|
| 1 | Title/abstract: "[M/H] ~ -0.3" | LAMOST MRS LASP -0.27, CNN -0.30, DR4 ANN -0.28, DR3 GSP-Spec -0.23; DR4 MatisseGauguin raw 0.00, calib -0.11 | REPRODUCED (except DR4 MatisseGauguin, not mentioned) | minor |
| 2 | "a G dwarf" | Teff 5,700 +- 100; LAMOST/Gaia log g 4.3-4.7 | REPRODUCED | no |
| 3 | "Single stars of that colour cluster at MG ~ 4.7 (median of all stars 4.5)" | GALAH DR4 stars at same BP-RP, d < 250 pc: median 4.55 (n = 521); metal-matched median 4.65; 75th pct 4.78 | REPRODUCED | no |
| 4 | "0.9 mag below the main sequence" | 0.98 (metal-matched median), 1.08 (all-star median); T is 0.68 mag below the 90th percentile | REPRODUCED (my numbers slightly larger) | no |
| 5 | "LAMOST and Gaia RVS give Teff ~ 5,600-5,700 K" | LASP 5761, CNN 5640, DR3 GSP-Spec 5688, DR4 ANN 5583, DR4 MG raw 5566 / calib 5482; colour 5,690-5,780 | DIFFERS slightly: spread is 5,480-5,760 | minor; say 5,600-5,760 |
| 6 | "the GALEX NUV flux gives -0.5 +- 0.2" | -0.33 +- 0.13 (685 LAMOST MRS dwarfs x GUVcat; NUV-G vs BP-RP, [Fe/H]) | DIFFERS by 0.17 dex (within errors) | moderate: the note's number implies a UV hint of metal poverty that my calibration does not see; T's NUV is 1.06x the prediction at [Fe/H] -0.27 |
| 7 | "Stars this far below the sequence normally have [M/H] <~ -1" | GALAH DR4: all 16 clean stars >= 0.6 mag below the median have [Fe/H] < -0.5, median -1.22 | REPRODUCED | no |
| 8 | Parallax/astrometry paragraph (DR2/DR3/DR4 agreement, refit, RUWE 1.05 DR4) | RUWE DR3 0.925 checked; rest is Gaia astrometry | NOT CHECKED (other checker) | - |
| 9 | "Single-lined" | no SB2 flag examined; only LAMOST MRS (R~7,500, one night) and Gaia RVS exist | NOT CHECKED; wording (see list) | moderate |
| 10 | "Gaia RV constant within errors (29 transits in DR4, ~1 km/s each)" | DR3: 22 transits, RV -0.03 +- 0.31, rv_amplitude_robust 4.6 km/s, chi2 p = 0.32; LAMOST MRS 2023 +0.50 +- 0.42; DR4 epoch RVs not queried | PARTLY REPRODUCED (DR3 consistent); DR4 numbers NOT CHECKED | no |
| 11 | "no Gaia DR3 source within 10 arcsec" | Gaia catalogue | NOT CHECKED (other checker) | - |
| 12 | "The deficit is the same from 0.23 to 4.6 um to within 10%" | G 1.082, BP 1.085, RP 1.083, H 1.054, Ks 1.032, W2 1.083 mag: spread 0.053 mag = 5%; NUV equal to G only if [Fe/H] = -0.33 is assumed | REPRODUCED (tighter: 5% for 0.5-4.6 um) | wording: the 0.23 um point is degenerate with metallicity (circular, see list) |
| 13 | "WISE, IRAS, AKARI and Planck catalogue limits put re-emission under 2% of the missing power ... 10 to 1,200 K" | no IRAS/AKARI/Planck source; W3 photospheric, W4 S/N 2.8; max fraction 0.3% (10 K), 2.2% (30 K, AKARI 90 um completeness 0.55 Jy), 0.09% (100 K), 0.02% (300 K), 0.1% (1000 K); worst 2.2% at 30 K | REPRODUCED to within the uncertainty of the far-IR completeness limits (mine typed from memory) | minor: say "<~2%" and that 20-50 K limits are catalogue completeness values, not position-specific limits |
| 14 | "uniform across the 6 arcsec the star has moved since 1892" | proper motion (astrometry) | NOT CHECKED | - |
| 15 | "No change above about 0.1 mag since 1892 (Harvard plates)" | DASCH not reachable from here | NOT CHECKED | yes if wrong: typical DASCH scatter at this magnitude is ~0.1-0.15 mag, so quote N plates, rms and trend limit |
| 16 | "no periodic signal above 0.02% in two TESS sectors" | sectors 23 and 50 (SPOC 2-min); strongest 0.2-13 d peaks 0.009% and 0.011% semi-amplitude at unrelated periods (4.77 d, 6.59 d); detection threshold ~0.008% | REPRODUCED (if 0.02% is peak-to-peak or a generous limit) | no; state period range and amplitude definition |
| 17 | Figure: "78,543 clean stars within 300 pc with a Gaia RVS metallicity" | | NOT CHECKED (sample construction) | - |
| 18 | "Among 131,839 ... 38 lie 0.8 mag or more below ... Nine ... not metal-poor ... about 1 in 26,000" | 131,839 / 5 = 26,368: arithmetic OK; counts not reproduced | NOT CHECKED (Gaia sample) | - |
| 19 | "Four of the nine are 1.6-2.2 times too bright in GALEX NUV for that metallicity, so probably metal-poor" | my NUV-G slope 1.03 mag/dex -> factor 1.6-2.2 = 0.5-0.85 dex lower [Fe/H]: plausible; the four stars not identified. Note: S3 is 1.35x UV-bright vs its MatisseGauguin [M/H] (+0.55) but normal vs the ANN value used in the table | NOT CHECKED (ids not given); method reproduced | moderate: the outcome depends on which RVS metallicity is used |
| 20 | "none has a Gaia DR3 GSP-Phot solution" | all five null in DR3 GSP-Phot | REPRODUCED | add: DR4 GSP-Phot exists for all five, [M/H] -0.25 to -0.43, A_G = -0.085 (negative) for all five |
| 21 | "None has a high-resolution optical spectrum in the ESO, Keck, CADC or GALAH archives" | ESO Phase 3 + raw, KOA HIRES/KPF/ESI/LRIS/DEIMOS, CADC, GALAH DR4: 0 rows; controls return thousands | REPRODUCED | no |
| 22 | Table T: [M/H] -0.28 | DR4 ANN -0.277 | REPRODUCED | no |
| 23 | Table T: "LAMOST (x2)" | ONE LAMOST observation: MRS (R~7,500), one night 2023-06-01, 3 exposures coadded, two arms; no LRS spectrum in DR1-DR11 | DIFFERS | yes: a professional will read "x2" as two spectra/epochs |
| 24 | Table S1: [M/H] -0.18 | DR4 ANN -0.177; LAMOST LRS -0.18; LAMOST MRS LASP -0.34..-0.37; CNN -0.06..-0.19 | REPRODUCED for the stated source | minor (MRS LASP differs by 0.17) |
| 25 | Table S1: existing spectra "LAMOST, APOGEE, Gaia RVS" | S1 not in APOGEE DR16 or DR17 (5" cone; control returns 151 APOGEE stars within 1 deg); SDSS-V DR19+ not checked. LAMOST: 1 LRS + 9 MRS nights (41 exposures) | DIFFERS for DR16/17; NOT CHECKED for DR19+ | yes: if from SDSS-V, name the release; otherwise remove |
| 26 | Table S2: [M/H] -0.19, "LAMOST, Gaia RVS" | ANN -0.191; LAMOST MRS 1 night (LASP -0.25, CNN -0.27) | REPRODUCED | no |
| 27 | Table S3: [M/H] +0.15, "Gaia RVS only" | ANN +0.155; but MatisseGauguin DR3 +0.54, DR4 +0.55 raw / +0.59 calib; NUV implies +0.23 +- 0.13; no LAMOST/GALAH/APOGEE | REPRODUCED for ANN; hides a 0.4 dex disagreement | moderate |
| 28 | Table S4: [M/H] -0.10, "Gaia RVS only" | ANN -0.100 but flags_gspspec_ann starts "999" and MatisseGauguin flags start "999" (unreliable); no DR3 GSP-Spec | REPRODUCED value; reliability flag omitted | moderate |
| 29 | Footnote: ANN "scatter against LAMOST 0.05-0.12 dex" | for the three stars with LAMOST: T 0.005, S2 0.06 (vs LASP), S1 0.00 (LRS) / 0.17 (MRS LASP) | NOT CHECKED as a population statistic | minor |
| 30 | "Compact star R ~ 0.65 Rsun at 5,700 K ... log g ~ 4.7-4.8" | L = 0.416 Lsun -> R = 0.66 Rsun; log g 4.70 (0.8 Msun) - 4.80 (1.0 Msun) | REPRODUCED | no |
| 31 | "Normal-size star R ~ 0.95-1.0 Rsun ... log g ~ 4.45"; "differ by about 0.3 dex" | 4.44 for 0.95-1.0 Msun; difference 0.26-0.36 | REPRODUCED | no |
| 32 | "Five existing gravities for TYC 1463-557-1 that do not use the parallax (LAMOST pipelines, Gaia RVS) run from 4.34 to 4.66" | Spectrum-only values: LASP 4.657, CNN 4.603, DR3 GSP-Spec 4.52 [4.29, 4.72], DR4 ANN 4.34, DR4 MatisseGauguin raw 3.90 -> 3.90-4.66 (n = 5). The DR4 calibrated MatisseGauguin value (4.82) uses an ASTROMETRIC calibration (loggCalibFlag = 1) | DIFFERS: range 3.90-4.66 if all five spectrum-only values are counted; 4.34-4.66 holds only for four | yes: a referee who opens gaiadr4.ap_rvs sees 3.90 raw / 4.82 calibrated |
| 33 | "For S1, APOGEE gives 4.37 +- 0.03 (formal error)" | no APOGEE DR16/DR17 entry | NOT REPRODUCED (DR19+ not checked) | yes |
| 34 | "normal size predicts about 4.35 and a compact star about 4.65" (S1) | my estimate ~4.40-4.44 normal, ~4.75 compact (0.9 mag deficit, same mass) | DIFFERS by ~0.05-0.1 | minor |
| 35 | "APOGEE dwarf gravities are calibrated on normal stars" | DR17 data model: LOGG = "empirically calibrated" (LOGG_SPEC = raw) | REPRODUCED for DR17 | no |
| 36 | "nine determinations for S1 span 4.08-4.47" | non-APOGEE spectrum-only values: LRS LASP 4.473; MRS LASP 4.391-4.419 (4); MRS CNN 4.437-4.572 (4); DR4 ANN 4.078; DR3 GSP-Spec 3.14; DR4 MG raw 2.69 -> 2.69-4.57 (12 values); LAMOST alone 4.39-4.57 | DIFFERS: the upper end 4.47 omits the CNN 4.57 value, and two Gaia values below 4.08 are omitted | yes: the omitted 4.57 is near the compact prediction; the omitted 2.7-3.1 show how unreliable RVS gravities are |
| 37 | "three milder cases (0.6-0.8 mag faint) in GALAH DR4 have spectrum-only gravities that match a compact star" | clean GALAH DR4 (flag_sp = 0, flag_fe_h = 0, RUWE < 1.2, plx/err > 20, single RV component): 0 stars >= 0.6 mag below the median with [Fe/H] > -0.5; the 27 with dG >= 0.5 and [Fe/H] > -0.6 all have logg_spec 4.10-4.39 (compact expectation 4.58-4.67). Only flagged stars (flag_sp != 0) reach dG ~ 1.0 at near-solar [Fe/H]; of those three, logg_spec = 4.02 +- 0.22, 4.17 +- 0.66, 4.91 +- 0.34 | NOT REPRODUCED; clean data point the other way | YES: this is the note's only positive evidence for the compact reading |
| 38 | "none of the five is in GALAH" | confirmed (DR3 and DR4) | REPRODUCED | no |
| 39 | "R >~ 40,000, S/N >~ 80 ... log g to 0.05-0.1 dex and [Fe/H] to 0.05" | Zackrisson et al. got log g +-0.1, [Fe/H] +-0.03 from FIES R = 67k, S/N 70/pixel | REPRODUCED (plausible) | no |
| 40 | "Each is of order an hour on a 2-4 m telescope" | scaled from FIES: 2.56 m 18-75 min (T), 26-108 min (S1); 4 m 7-44 min; 1.5 m 52-315 min | REPRODUCED for 2.5-4 m | no |
| 41 | "Zackrisson et al. ... whose own candidate proved to be a binary with a spoiled DR1 parallax" | paper: SB1 from RVs, binary-corrupted DR1 astrometry "plausible"; Gaia DR3 confirms: parallax 4.43 +- 0.09 mas (DR1 8.72), RUWE 5.0, NSS solution | REPRODUCED (with DR3) | cite DR3 |
| 42 | "All numbers come from public catalogues (... APOGEE ... DASCH)" | APOGEE number not found in public DR16/17 | see 25/33 | yes |
| 43 | "Single stars ... (add 0.2 for the median of all stars)" | median - ridge ~0.1-0.2 in my GALAH sample | REPRODUCED | no |

### B2 Wording a professional stellar astronomer would call wrong, loose or overstated
1. **"LAMOST (x2)" (table, T)** - wrong. There is one LAMOST observation: medium-resolution survey (R ~ 7,500), one night (2023-06-01), three exposures coadded, blue and red arms. No low-resolution spectrum exists. Replace with: "LAMOST MRS (R ~ 7,500; 1 epoch, S/N ~190)".
2. **"S1 ... LAMOST, APOGEE, Gaia RVS" and "For S1, APOGEE gives 4.37 +- 0.03"** - S1 is not in APOGEE DR16 or DR17. If the value is from SDSS-V (DR19/DR20 Milky Way Mapper), say so, with the release and pipeline (ASPCAP/astra) and the number of visits. Otherwise delete both mentions and the "APOGEE" in the "public catalogues" sentence.
3. **"Five existing gravities ... that do not use the parallax ... run from 4.34 to 4.66"** - incomplete and loose. The Gaia DR4 MatisseGauguin raw log g is 3.90. Its recommended calibrated value (4.82) uses the astrometric calibration (loggCalibFlag = 1), so it is not parallax-free. The DR4 ANN and LAMOST CNN read only the spectrum, but they are trained on survey labels whose dwarf gravities are calibrated against parallax, isochrones or asteroseismology (GALAH DR3 log g uses the parallax), so they lean towards normal-dwarf values. Suggested: "Four data-driven or model-fit gravities from medium-resolution spectra (LAMOST LASP 4.66, LAMOST CNN 4.60, Gaia DR3 GSP-Spec 4.52 +0.20/-0.23, Gaia DR4 ANN 4.34) span 4.34-4.66; the raw DR4 GSP-Spec value is 3.90 (its calibrated 4.82 uses the parallax). None can separate 4.45 from 4.75."
4. **"nine determinations for S1 span 4.08-4.47"** - wrong range. The available values span 2.69-4.57 (LAMOST alone 4.39-4.57, including CNN 4.57). Replace with the full list or "LAMOST LRS/MRS 4.39-4.57 (9 values); Gaia RVS 2.7-4.1".
5. **"APOGEE gives 4.37 +- 0.03 (formal error)"** - if kept, quote a realistic external error (~0.1 dex for dwarfs) instead of the formal one, and say it is a calibrated value.
6. **"three milder cases ... in GALAH DR4 have spectrum-only gravities that match a compact star"** - not reproducible with clean GALAH DR4 data. Clean faint near-solar stars have logg_spec 4.1-4.4, below even the normal-dwarf value. Only flag-raised spectra reach ~1 mag faint, and only one of three has logg_spec near 4.9 (+-0.34). Either give the three Gaia ids, their flag_sp, logg_spec +- error and the reference line, or delete the sentence. As written it overstates the evidence.
7. **"Single-lined"** - implies a spectrum was inspected for a second component. Based on what exists, say: "no second component in the one-epoch LAMOST medium-resolution spectrum; Gaia DR3 RV constant over 22 transits (p = 0.32)".
8. **"the GALEX NUV flux gives -0.5 +- 0.2"** - my independent calibration gives -0.33 +- 0.13, which agrees with LAMOST. Also say what the calibration is. It is circular to use NUV both as the metallicity indicator and as the 0.23 um point of the greyness test. Suggested: "the deficit is the same from 0.5 to 4.6 um within 5%; the NUV flux is consistent with this if [Fe/H] ~ -0.3".
9. **"under 2% ... at any temperature from 10 to 1,200 K"** - the 20-50 K limit rests on all-sky catalogue completeness (IRAS/AKARI/Planck), not on position-specific upper limits; my worst case is 2.2% at 30 K. Say "<~2% (completeness limits) for 10-50 K, <0.1% for 100-1,200 K (WISE)".
10. **"No change above about 0.1 mag since 1892 (Harvard plates)"** - could not check, but give the evidence: number of DASCH points, rms, slope limit and the magnitude system. DASCH scatter at B ~ 11.5 is typically 0.1-0.15 mag, so "no change above 0.1 mag" may be stronger than the data allow.
11. **"no periodic signal above 0.02%"** - give the period range (0.2-13 d) and say whether 0.02% is semi-amplitude or peak-to-peak. PDCSAP removes signals longer than ~10 d.
12. **"Teff ~ 5,600-5,700 K"** - the sources span 5,480-5,760 K (LAMOST LASP 5,761). Say "5,600-5,760 K; 5,700 +- 100 K adopted".
13. **Table [M/H] for S3 (+0.15) and S4 (-0.10)** - S3's Gaia MatisseGauguin values are +0.55 (DR3) and +0.59 (DR4 calibrated), a 0.4 dex disagreement with the ANN. S4's ANN and MatisseGauguin outputs carry "999" flags. Add a flag column or footnote. "Existing spectra: Gaia RVS" should read "Gaia RVS parameters": the DR3 mean RVS spectra of these stars are not published (has_rvs = false).
14. **"none has a Gaia DR3 GSP-Phot solution"** - true, but a referee will look at DR4. DR4 GSP-Phot fits all five with A_G = -0.085 (negative, i.e. at the edge of the fit) and [M/H] -0.25 to -0.43. Mention it.
15. **"Two readings are left"** - overstated while the metallicity is itself to be tested by the requested spectrum. Suggested: "Unless the survey metallicities are wrong, two readings remain ...".
16. Figure caption sample (78,543) vs text sample (131,839) - two different parent samples with no explanation. Say which defines the 1-in-26,000 rate.

### B3 A sceptical referee's first objection
"An object 0.9 mag below the main sequence at near-solar metallicity is far more likely a measurement problem than a grey occulter: (i) the survey metallicities and gravities you quote come from medium-resolution (R ~ 7,500-11,500) pipelines that cannot measure 0.3 dex in log g, and the 'parallax-free' ones are trained on normal stars, so their agreement with a normal dwarf is not evidence; (ii) the only case in the literature, Zackrisson's own, was a binary with a corrupted parallax. Why is this not a metal-poor or binary-corrupted star?"
Does the note answer it? Partly. Point (ii) is answered by the DR4 epoch-astrometry refit, which I did not check. Point (i) is acknowledged ("disagree by pipeline") and the request for R >~ 40,000 spectra is the right answer. But the note then leans on evidence I could not reproduce or that is misdescribed: the APOGEE gravity for S1, the GALAH "compact" cases, "LAMOST x2" and "single-lined". A referee who checks one of those will discount the rest.

### B4 Bottom line
- **Stop-level errors (fix before sending):** S1 is not in APOGEE DR16/DR17, so "APOGEE, 4.37 +- 0.03" must be sourced (SDSS-V release) or removed. The GALAH "three milder cases match a compact star" claim is not reproducible with clean GALAH DR4 data, where clean faint near-solar stars show normal or low logg_spec. "LAMOST (x2)" is one MRS epoch. The parallax-free gravity list omits the DR4 GSP-Spec raw 3.90, and its calibrated value uses the parallax.
- **Reword:** the S1 gravity span (2.7-4.57, not 4.08-4.47); the NUV metallicity (-0.33 +- 0.13 here vs -0.5 +- 0.2) and the circular use of NUV in the greyness test; "single-lined"; the Teff range; flags on S3/S4 [M/H]; DASCH and TESS limits stated with their definitions; "under 2%" -> "<~2%".
- **Could not check:** DASCH (host unreachable); SDSS-V DR19+ APOGEE (data.sdss.org resets); Gaia sample counts (131,839 / 78,543 / 38 / 9 / 4); DR4 RV transits; all astrometric statements (left to the other checker); NOIRLab, ELODIE/SOPHIE and MAST spectral archives; the far-IR completeness limits I used were typed from memory.
