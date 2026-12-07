> This is the checker's report as written. It audits the note as it stood in the first commit of this
> repository, before correction. The working files it refers to (scripts/, out/, raw/, data/) are not included.

# Independent Gaia check of the five-star note (noteaudit_gaia)

Everything in Part A was computed by my own scripts (scripts/) from raw/ inputs plus my own Gaia-archive queries (out/data/*.adql,*.csv), before I opened the note. Machine-readable values: out/partA.json (built from out/astrom_basic.json, out/census_full.json, out/census_provided.json, out/epoch_fits.json, out/a11.json, out/dr4_extra.json).

## IMPORTANT finding about the inputs (before any result)

**The provided raw pull (raw/census_parts) is not all-sky.** Its 16 files cover only source_id >= 2^61 = 2305843009213693952 (HEALPix level-12 index >= 2^26, i.e. HEALPix base pixels 4-11, two-thirds of the sky). Three of the five stars (1247688175582546688 = TYC 1463-557-1, 817780125554614912, 369906845803082880) have smaller source_ids and are **absent** from the provided files although they pass every pull cut. I downloaded the missing third myself (8 source_id chunks, same ADQL with an added source_id range; scripts/fetch_missing.sh, out/data/census_missing/). Counts are given for both the provided files ("provided") and the complete pull ("full"). Only the "full" numbers are a valid all-sky count. If the note's counts came from the 2/3-sky files they are wrong.

---

## Part A (blind)

### A1. Catalogue values (Gaia DR3, gaiadr3.gaia_source, my query q1)
Distance = 1000/parallax (no zero-point correction; no prior). M_G = G + 5 log10(parallax/100), no extinction. Uncertainties from parallax only.

| source_id | G | BP-RP | plx (mas) | d (pc) | M_G | RUWE | RV (km/s) | RV err | rv_nb_transits | rv_method | rv_amplitude_robust (km/s) | rv_chisq_pvalue | rv_renormalised_gof |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1247688175582546688 | 10.597 | 0.812 | 10.162 ± 0.016 | 98.40 ± 0.16 | 5.632 ± 0.004 | 0.925 | -0.03 | 0.31 | 22 | 1 | 4.57 | 0.325 | 0.014 |
| 817780125554614912 | 11.225 | 0.768 | 6.837 ± 0.019 | 146.3 ± 0.4 | 5.399 ± 0.006 | 0.919 | -38.22 | 0.26 | 30 | 1 | 4.80 | 0.915 | -1.61 |
| 369906845803082880 | 12.276 | 0.838 | 4.872 ± 0.012 | 205.3 ± 0.5 | 5.715 ± 0.006 | 1.023 | -12.53 | 1.04 | 12 | 1 | 9.47 | 0.328 | 0.089 |
| 4991372058087030144 | 12.058 | 0.827 | 4.984 ± 0.016 | 200.7 ± 0.6 | 5.546 ± 0.007 | 1.133 | -9.91 | 0.50 | 24 | 1 | 6.78 | 0.738 | -1.04 |
| 5040370900425205760 | 12.869 | 0.782 | 3.449 ± 0.016 | 289.9 ± 1.4 | 5.558 ± 0.010 | 0.969 | -4.43 | 1.86 | 19 | 2 | null | null | null |
| control 3966264313442458112 | 13.788 | 0.949 | 3.463 ± 0.033 | 288.7 ± 2.7 | 6.486 ± 0.021 | 1.061 | -14.83 | 4.57 | 8 | 2 | null | null | null |

Other DR3 notes: all five non_single_star = 0, duplicated_source false, ipd_frac_multi_peak 0. astrometric_excess_noise_sig is 33.2 for 817780125554614912 (excess noise 0.13 mas) and 17.0 for 4991372058087030144 (0.10 mas): formally significant excess noise in DR3 despite RUWE < 1.2 (common at G~11-12 in DR3, not by itself evidence of a companion). phot_variable_flag = VARIABLE for 4991372058087030144 (DR3 and DR4, DR4 score 0.58). has_epoch_rv = false for all (no published epoch RVs).

**RV "scatter" for 1247688175582546688 — what DR3 supports.** DR3 gives no epoch RVs and no standard-deviation column. It gives (i) rv_amplitude_robust = 4.57 km/s: the **total (peak-to-peak) amplitude** of the epoch RVs after outlier removal, km/s; (ii) rv_chisq_pvalue = 0.32 and rv_renormalised_gof = 0.01: the epoch RVs are **consistent with constant** RV within their errors; (iii) radial_velocity_error = 0.313 km/s from 22 transits. For rv_method_used = 1, DR3 defines radial_velocity_error = sqrt(pi/(2N) sigma^2 + 0.11^2), which implies an epoch-RV standard deviation sigma ≈ 1.1 km/s (my inference from the formula, not a catalogue column). So: "peak-to-peak 4.6 km/s over 22 transits, consistent with constant (p = 0.32)" is supported; calling 4.6 km/s a "scatter" (which reads as an rms) is not. DR4 (gaiadr4.gaia_source): RV = 0.04 ± 0.25 km/s, 29 transits, rv_renormalised_gof = -1.05 (again consistent with constant).

### A2. Positions (ICRS = "J2000 equinox"), DR3, propagated rigorously with astropy (parallax, pm and RV)
| source_id | epoch 2016.0 (catalogue) | epoch 2000.0 | shift (") | differ at 0.1 s / 1"? |
|---|---|---|---|---|
| 1247688175582546688 | 13:45:47.2 +18:15:04 (47.221, 04.47) | 13:45:47.2 +18:15:04 (47.246, 03.81) | 0.76 | no (Dec 04.47 vs 03.81 both round to 04) |
| 817780125554614912 | 09:18:25.0 +43:30:11 | 09:18:25.0 +43:30:11 | 0.50 | no |
| 369906845803082880 | 01:14:46.3 +37:52:37 | 01:14:46.2 +37:52:37 | 0.85 | yes (RA) |
| 4991372058087030144 | 00:11:21.8 -44:37:44 | 00:11:21.7 -44:37:44 | 0.28 | yes (RA) |
| 5040370900425205760 | 01:27:28.8 -24:03:48 | 01:27:28.8 -24:03:48 | 0.21 | no |

Gaia coordinates are ICRS; "J2000" strictly names the FK5 equinox, and the epoch of a Gaia DR3 position is 2016.0 (DR4: 2017.5). A position labelled "J2000" should be the epoch-2000.0 one, or labelled "ICRS, epoch 2016.0".

### A3. Parallaxes DR2 / DR3 / DR4, DR4 RUWE and NSS
DR2 via gaiadr3.dr2_neighbourhood (all six: same source_id in DR2, one match each, separation 0.08-0.24", |ΔG| ≤ 0.013). DR4 from gaiadr4.gaia_source (same source_ids; winning_source_id = own id). Raw catalogue values, no zero-point correction (typical zero-points: DR2 ≈ -0.03 to -0.05, DR3 ≈ -0.02 to -0.04 mas; DR4 gives tentative_parallax_bias = -0.056 to -0.069 mas for these stars).

| star | DR2 | DR3 | DR4 | largest fractional disagreement | DR4 RUWE | DR4 astrometry | DR4 NSS |
|---|---|---|---|---|---|---|---|
| 1247688175582546688 | 10.215 ± 0.040 | 10.162 ± 0.016 | 10.102 ± 0.009 | 1.1% (DR2 vs DR4) | 1.049 | 5-par, all_source_astrometry | none |
| 817780125554614912 | 6.810 ± 0.043 | 6.837 ± 0.019 | 6.787 ± 0.008 | 0.7% (DR3 vs DR4) | 0.988 | 5-par | none |
| 369906845803082880 | 4.854 ± 0.034 | 4.872 ± 0.012 | 4.836 ± 0.006 | 0.7% (DR3 vs DR4) | 1.033 | 5-par | none |
| 4991372058087030144 | 4.978 ± 0.031 | 4.984 ± 0.016 | 4.938 ± 0.006 | 0.9% (DR3 vs DR4) | 1.021 | 5-par | none |
| 5040370900425205760 | 3.405 ± 0.037 | 3.449 ± 0.016 | 3.354 ± 0.008 | **2.8%** (DR3 vs DR4; 5.3σ combined) | 1.028 | 5-par | none |
| control 3966264313442458112 | 3.384 ± 0.091 | 3.463 ± 0.033 | 2.219 ± 0.017 | 56% | null | **nss_two_body_orbit** | orbit: P 1767 d, a 2.99 mas |

NSS check: I queried every DR4 NSS-type table by source_id (nss_two_body_orbit, nss_acceleration_astro, nss_non_linear_spectro, nss_multiple_orbits, nss_resolved_pair, nss_vim_fl, nss_multiplicity, rvs_two_body_orbit, rv_combined_orbital_solutions, bh_two_body_orbit): **no entry for any of the five**; only the control (nss_two_body_orbit). Also: gaiadr4.spurious_signal has rows for all six — for 5040370900425205760 an astrometric circular-frequency peak at 0.0139 d^-1 (P ≈ 72 d) with log10 FAP = -0.43 (not significant; same 72-d peak as my own search, A9); for the control P ≈ 1800 d, log10 FAP = -59.8. gaiadr4.vari_rad_vel_statistics has rows only for 4991372058087030144 (44 epoch RVs, std 2.05 km/s, std/rms-error = 0.98: no RV excess) and the control (std 17.2 km/s, range 74 km/s: RV variable).

Zero-points: with the Lindegren et al. (2021) DR3 zero-point (gaiadr3-zeropoint package: -0.029 mas for TYC 1463-557-1; -0.022 to -0.044 for the others) and the DR4 tentative_parallax_bias, corrected DR3 and DR4 parallaxes agree to 0.06-0.53% for four stars and 1.5% for 5040370900425205760 (3.475 vs 3.422 mas). Corrected distances (DR3): 98.1, 145.3, 204.3, 199.6, 287.7 pc.

DR4 parallaxes are smaller than DR3 for all six, by 0.036-0.096 mas; most of that (≈0.03-0.05 mas) is the difference in zero-point between releases. After adding the DR4 tentative bias (+0.06-0.07) and a typical DR3 zero-point (+0.02-0.04), DR3 and DR4 agree to ≤ 1% except 5040370900425205760 (~1.5-2%). For the distance-based quantities, raw DR4 instead of DR3 makes M_G brighter by 0.01-0.06 mag (≤ 0.02 mag after the DR4 bias correction), negligible against the ~1-mag deficits.
Other DR4 notes: 817780125554614912's adopted DR4 AP in gaia_source (origin ap_rvs, i.e. non-ANN GSP-Spec) is Teff 5234, **logg 2.69**, [M/H] +0.10 — giant-like gravity inconsistent with M_G 5.4 (same problem as its DR3 GSP-Spec logg 3.14); the DR4 ANN GSP-Spec values (A8) are dwarf-like for all five (logg_ann 4.04-4.34). DR4 GSP-Phot-like (ap_xp) values for the other four: Teff 5359-5532 K, logg 4.61-4.63, [M/H] -0.25 to -0.43. DR4 phot_variable_flag = VARIABLE for 4991372058087030144 (score 0.58) and for the control.

### A5. Neighbours of 1247688175582546688
Gaia DR3 cone of 10" (my query q4): **no other DR3 source** within 10" (only the star itself). (Gaia's completeness for faint companions within ~1-2" of a G = 10.6 star is limited; this does not exclude close companions.)

### A4. Proper motion of 1247688175582546688
DR3: pmra = -22.368 ± 0.015, pmdec = +41.729 ± 0.011 mas/yr; total 47.346 ± 0.012 mas/yr toward PA 331.8°. DR4: -22.356, +41.655 (total 47.275). Motion 1892.0 → 2026.0 (134 yr): **6.34"** (rigorous propagation 6.344"; DR4 pm gives 6.335"). 1892 position: 13:45:47.4 +18:14:59 (ICRS).

### A6. Typical-star line and deficits (full pull; clean stars, N = 162,502)
Estimators (all in out/census_full.json):
1. running median of M_G of clean stars in 0.01-mag BP-RP bins (smoothed),
2. KDE mode of M_G per bin (= single-star main-sequence locus; less affected by binaries and evolved stars),
3. the RULES ridge evaluated at [M/H] = 0,
4. running median of good-metal stars with |[M/H]| < 0.1.

Line at BP-RP = 0.82: 4.58 (1), 4.77 (2), 4.57 (3), 4.55 (4). The Sun (BP-RP ≈ 0.82) has M_G ≈ 4.67, between them. The median-type lines sit ~0.2 mag brighter than the single-star locus because of unresolved binaries/evolved stars.

| star | deficit, ridge [M/H]=0 (mag) | deficit, running median | deficit, KDE mode | light missing (ridge / mode) |
|---|---|---|---|---|
| 1247688175582546688 | 1.11 | 1.10 | 0.91 | 64% / 57% |
| 817780125554614912 | 1.17 | 1.12 | 0.92 | 66% / 57% |
| 369906845803082880 | 1.02 | 1.03 | 0.85 | 61% / 54% |
| 4991372058087030144 | 0.92 | 0.92 | 0.74 | 57% / 49% |
| 5040370900425205760 | 1.24 | 1.20 | 1.01 | 68% / 60% |
| control 3966264313442458112 | 1.09 | 1.17 | 1.09 | 63% / 63% |

Light missing = 1 - 10^(-0.4 D). Statistical errors on the deficits are tiny (parallax: <= 0.01 mag); the **systematic** spread between reasonable estimators is ~0.2 mag. Using raw DR4 parallaxes makes M_G brighter by 0.013 (TYC 1463-557-1) to 0.061 mag (5040370900425205760), i.e. the deficits shrink by that amount; with the DR4 tentative parallax bias applied, DR4 and DR3 deficits agree within 0.02 mag (D_solar with bias-corrected DR4 plx: 1.112, 1.170, 1.030, 0.929, 1.221). For the control, the DR4 orbital parallax (2.22 mas) makes M_G = 5.52-5.58 and D_solar = 0.12-0.18: its apparent deficit was entirely the wrong DR3 parallax. Scatter of ordinary clean stars about the line: robust (1.4826 MAD) 0.34-0.36 mag; rms within ±1 mag 0.32-0.35 mag; the RULES ridge fit (good-metal sample, after clipping) has rms 0.24 mag. Only 0.25% of clean stars lie >= 0.8 mag below the ridge.

Local check (clean stars within ±0.01 mag in BP-RP of each star, ~10,000 each): deficit below the local median 1.10 / 1.12 / 1.03 / 0.93 / 1.20 mag and below the local mode 0.91 / 0.92 / 0.84 / 0.72 / 0.98 mag (order: 1247688175582546688, 817780125554614912, 369906845803082880, 4991372058087030144, 5040370900425205760). Fraction of clean stars of the same colour that are as faint or fainter: 0.07%, 0.06%, 0.13%, 0.14%, 0.04%.

### A7. Rules of RULES.md (my code: scripts/census2.py; [M/H] = DR3 mh_gspspec uncalibrated; "median teff_gspspec at that BP-RP" = median over clean stars with teff_gspspec in 0.01-mag BP-RP bins — a 0.02-mag-bin variant changes counts by <0.1%)

| quantity | provided files (2/3 sky) | full pull (my completed download) |
|---|---|---|
| raw pull | 217,911 | **330,252** |
| clean | 108,039 | **162,502** |
| clean & v_tan < 60 km/s | 86,942 | **131,839** |
| clean & good metal content | 64,948 | **98,831** |
| ridge fit: N used / rms | 55,040 / 0.242 | 84,080 / 0.239 |
| first count | 13 | **16** |
| second count | 33 | **48** |

Ridge (full): M_G = 4.5730 + 6.7303u + 2.2106u^2 - 21.772u^3 - 151.30u^4 + 368.07u^5 - 0.6787[M/H] - 0.3299[M/H]^2, u = BP-RP - 0.82.

Second count (full) — source_id, D_solar, v_tan (km/s): 6175908885679214464 1.626 34.3; 5498377176260439808 1.352 51.1; 6615661065172699776 1.322 45.8; 1030585481509372928 1.295 56.8; **5040370900425205760 1.238 18.3**; **817780125554614912 1.168 21.7**; 2275862114560482944 1.166 43.4; 2112485716149429120 1.160 54.3; 3982809352100554880 1.156 36.4; 1712391263208259968 1.149 26.7; **1247688175582546688 1.113 22.1**; (control) 3966264313442458112 1.085 32.6; 6613514101216190592 1.046 48.2; 5503481590273659648 1.031 29.4; **369906845803082880 1.018 51.9**; 4795594112861653504 1.011 55.8; 4881345510044485120 0.998 53.9; 4347817525712312320 0.988 49.5; 1072428457360845184 0.985 43.7; 6410415371351057280 0.964 44.1; 2969791699878023808 0.963 56.0; 1186125935427744768 0.950 43.4; 4703582036341997440 0.949 54.0; 713430287326587648 0.928 26.4; 4021608330010255104 0.927 53.3; **4991372058087030144 0.923 16.7**; 1494178337268961280 0.917 46.1; 6584464797853039360 0.896 52.2; 1568003641063870464 0.872 28.2; 696634418282192640 0.871 53.7; 4232043314990924416 0.867 26.0; 1327881159234135552 0.864 31.6; 1381359167129784064 0.852 36.2; 860572602710824320 0.852 31.7; 3202476427924828288 0.851 58.1; 2672342090523896960 0.848 26.0; 4716300667159848832 0.838 57.5; 3745524400545086208 0.836 17.8; 2828623031164444544 0.830 41.1; 1455738384265720064 0.829 21.8; 3796526965386492032 0.816 32.5; 2669904095288647936 0.814 54.9; 4608691056129858688 0.813 37.0; 6538626840989800448 0.813 34.8; 831917817863623296 0.805 50.2; 2269011985320372352 0.804 25.9; 1150102120571406208 0.802 23.5; 2871638331225392128 0.801 58.0.

All five are in the second count (full pull); with the provided files only 4991372058087030144 and 5040370900425205760 are (the other three are not in the files). The control is also in the second count. 1247688175582546688 is clean, has good metal content ([M/H]_GSP-Spec = -0.23), D = 0.974 and **ranks 4th by D** among the 98,831 clean good-metal stars (4991372058087030144 ranks 1st, D = 1.385, [M/H] = +0.54). Only 1247688175582546688 and 4991372058087030144 of the five have good metal content; 1247688175582546688 is in the first count (D = 0.974 ≥ 0.70, [M/H] > -0.5), as is 4991372058087030144.
Sensitivity: the D_solar >= 0.8 threshold sits on a steep tail. Second count with the threshold at 0.70 / 0.75 / 0.80 / 0.85 / 0.90 mag: 153 / 78 / 48 / 35 / 27. A 0.05-mag change in the ridge zero-point (smaller than the 0.2-mag spread between reasonable "typical-star" estimators, A6) changes the count by -13 to +30. The count "48" is exact for these rules but is not a robust astrophysical number.

GSP-Spec of the five (DR3, raw): 1247688175582546688 Teff 5688, logg 4.52, [M/H] -0.23; 817780125554614912 Teff 5537, **logg 3.14**, [M/H] 0.00 (fails the Teff-median test: 5537 vs bin median 5989 K); 369906845803082880 Teff 5022, **logg 2.43**, [M/H] -0.13 (fails all three tests: flags 7th/8th chars = 2/1, half-error 0.21 dex, Teff 756 K below bin median); 4991372058087030144 Teff 5844, logg 4.29, [M/H] +0.54; 5040370900425205760 none. Giant-like GSP-Spec gravities for two stars with M_G ≈ 5.4-5.7 are physically impossible for giants and indicate unreliable GSP-Spec solutions for them.

### A8. DR4 metal content and parallax for the second count (my query q6: gaiadr4.gaia_source LEFT JOIN gaiadr4.ap_rvs, 413 clean stars with D_solar >= 0.8; all 48 second-count source_ids exist in DR4)
mh_gspspec_ann (DR4, with its lower/upper):
| star | mh_gspspec_ann | teff_gspspec_ann | logg_gspspec_ann | flags_gspspec_ann | DR4/DR3 plx - 1 |
|---|---|---|---|---|---|
| 1247688175582546688 | **-0.28** (-0.29/-0.27) | 5583 | 4.34 | 000000000000 | -0.6% |
| 817780125554614912 | -0.18 | 5694 | 4.08 | 000000000000 | -0.7% |
| 369906845803082880 | -0.19 | 5485 | 4.04 | 000000000000 | -0.7% |
| 4991372058087030144 | +0.15 | 5626 | 4.33 | 000000000000 | -0.9% |
| 5040370900425205760 | -0.10 | 5548 | 4.29 | 999000000000 (first three flags not set) | -2.8% |
| control 3966264313442458112 | -1.47 | 5856 | 5.06 | 999002310000 | -35.9% |

(The DR4 non-ANN mh_gspspec differs: e.g. -0.00 for TYC 1463-557-1, +0.55 for 4991372058087030144; the ANN values are the ones asked for.)

The other 43 second-count stars (excluding the five; the control is among them): **38 have mh_gspspec_ann < -0.5** (37 of 42 if the control is also excluded). DR4 parallax differs from DR3 by > 3%: **2** (3796526965386492032, -3.2%; the control, -35.9%); in addition 2871638331225392128 has **no DR4 five-parameter parallax** (astrometry_origin = nss_acceleration_astro). Excluding the control: 1 (> 3%) + 1 (acceleration solution).
Besides the five, five other second-count stars are not metal-poor by mh_gspspec_ann: 3982809352100554880 (D_solar 1.156, [M/H]_ann -0.24, v_tan 36), 6613514101216190592 (1.046, -0.22, 48), 2969791699878023808 (0.963, -0.09, 56), 4232043314990924416 (0.867, +0.20, 26), 1150102120571406208 (0.802, -0.12, 24). So the "near-solar metal content and >= 0.8 mag below the line, v_tan < 60" group has **10 members, not 5**; two of the extra five (3982809352100554880, 6613514101216190592) have deficits > 1 mag.

### A12. Deficit vs metal content
- Second count, metal-poor by mh_gspspec_ann (< -0.5): 38 stars, D_solar 0.80-1.63, [M/H] -0.55 to -2.24; correlation(D_solar, [M/H]) = -0.64, slope dD_solar/d[M/H] = -0.29 mag/dex (more metal-poor → fainter). All clean stars with D_solar >= 0.8 (any v_tan, 408 with mh_ann): slope -0.16 mag/dex, r = -0.50.
- **Ordinary clean stars sitting 1.0-1.2 mag below the [M/H]=0 line (any v_tan; N = 138, 136 with mh_ann): median mh_gspspec_ann = -1.69 (IQR -1.85 to -1.46); 95% have [M/H] < -1.0; median v_tan 214 km/s, i.e. they are halo subdwarfs.** For comparison, 0.8-1.0 mag below: median -1.21; ≥ 1.2 mag below: median -1.95. Restricting to v_tan < 60 leaves 11 stars at 1.0-1.2 mag: 6 metal-poor (incl. the control) and 5 with near-solar [M/H] (three targets — 1247688175582546688, 817780125554614912, 369906845803082880 — plus 3982809352100554880 and 6613514101216190592).
- So: a 1.0-1.2 mag deficit is what an ordinary [M/H] ≈ -1.7 subdwarf shows; the five have [M/H]_ann between -0.28 and +0.15, about 1.5 dex more metal-rich than ordinary stars at that offset. That is the genuine anomaly, and it is shared by at least two further second-count stars.

### A9. Distance refit from DR4 epoch astrometry (scripts/epoch_io.py, scripts/epoch_fit.py; out/epoch_fits.json)
**Format/conventions assumed and validated.** One row per field-of-view transit; array columns hold one value per CCD (element 0 = sky-mapper, never used; elements 1-9 = AF CCDs). obs_time_tcb = TCB nanoseconds since J2010.0 (data span 2014.67-2019.98, as expected for DR4); scan_pos_angle in degrees; centroid_pos_al in mas, the along-scan offset of the measured position from (ra0, dec0) at J2017.5; parallax_factor_al dimensionless (per transit). Model: w = Δα* sin ψ + Δδ cos ψ + ϖ f_AL + (μα* sin ψ + μδ cos ψ)(t - 2017.5). Only used_by_agis_al = true CCDs (n equals DR4 astrometric_n_good_obs_al: e.g. 482 for TYC 1463-557-1). obs_time_bary_corr (±360 s) ignored (negligible). Validation: my CCD-level weighted fit of TYC 1463-557-1 gives ϖ = 10.1016, μα* = -22.3560, μδ = 41.6552 vs DR4 catalogue 10.1017, -22.3558, 41.6554, with Δα*, Δδ = 0.000 mas; the other four agree equally well (<0.0005 mas). Other conventions (cos/sin swap or sign flips) give swapped or negative values, so the reading is unambiguous.

Uncertainty model: CCDs averaged per transit (CCDs within a transit share attitude error); per-transit "excess noise" ε added in quadrature until χ²/dof = 1. Subsets: first/second half in time, two halves in scan angle (ψ mod 180 split at median), even/odd transits, two random halves. Deviation in σ uses σ_diff = sqrt(σ_sub² - σ_full²) (nested subsets). Seven-parameter fit adds ½g t² terms. Period search: joint 5-param + 2-D sinusoid (4 linear terms) on 446-468 frequencies from 20 d to the span; threshold = 99th percentile of the maximum Δχ² in 60 noise-only simulations; injection of circular orbits (random inclination/orientation/phase, log-uniform P 20 d-span, 40 trials per amplitude, v2 run) added to the real data. Amplitudes at periods within ~15% of 1 yr are degenerate with parallax and are not meaningful (e.g. the 0.09 mas 'maximum amplitude' of 4991372058087030144 sits at P = 364 d).

| star | N transits (CCDs) | ϖ all data (mas) | DR4 cat | ε (mas) | max subset dev | 7-par accel. sig (α*, δ) | best period / Δχ² (thr 99%, v1; v2 thresholds 20.6-25.7, same verdicts) | amp at peak (mas) | 90% detect amp (mas) | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 1247688175582546688 | 54 (482) | 10.102 ± 0.010 | 10.1017 ± 0.0089 | 0.020 | +0.14% (1.4σ); max σ 1.5 | 1.4, 0.2 | 23 d / 16.1 (22.3) | 0.042 | 0.07 (0.06: 88%, 0.08: 100%) | PASS |
| 817780125554614912 | 84 (737) | 6.788 ± 0.010 | 6.7870 ± 0.0081 | 0.029 | -0.18% (1.0σ) | **-2.5**, -0.8 | 21 d / 11.8 (19.7) | 0.035 | 0.06 (98%) | PASS (marginal accel. in α*, 2.5σ; 2.8σ at CCD level) |
| 369906845803082880 | 95 (834) | 4.836 ± 0.008 | 4.8362 ± 0.0063 | 0.020 | -0.05% (0.3σ) | -0.7, 0.2 | 29 d / 10.2 (19.7) | 0.020 | 0.05 (90%) | PASS |
| 4991372058087030144 | 91 (797) | 4.939 ± 0.006 | 4.9384 ± 0.0058 | 0.011 | -0.19% (1.3σ) | -0.3, -1.0 | 72 d / 12.9 (22.6) | 0.016 | 0.04 (98%) | PASS |
| 5040370900425205760 | 76 (666) | 3.354 ± 0.010 | 3.3535 ± 0.0079 | 0.024 | -0.63% (1.7σ, 2nd half in time) | -0.5, **-2.6** | 72 d / 18.9 (22.4) | 0.033 | 0.06 (98%) | PASS, weakest (δ accel. 2.6σ; 3.3σ at CCD level; period peak at 84% of threshold) |
| control 3966264313442458112 | 75 (656) | 2.14 ± 0.36 | 2.219 ± 0.017 (orbital) | **1.30** | 22% | -2.7, **4.7** | 1874 d / **68.8 (16.9)** | 2.5 | — | **FAIL** |

Outliers: per-transit normalised residuals max |z| = 2.6-3.9; dropping the ≤ 1 transit per star with |z| > 3 changes ϖ by ≤ 0.0011 mas.

Reading: for all five the DR4 measurements are well described by a single-star 5-parameter model (per-transit residual rms 0.027-0.038 mas, ε ≤ 0.03 mas), subsets agree to ≤ 0.63% (≤ 1.7σ), no acceleration ≥ 3σ at transit level, no periodic signal above the 99% threshold; a circular photocentre orbit of semi-major axis ≳ 0.04-0.07 mas (star-dependent; P 20 d-5 yr) would have been detected with ≥ 90% probability; 0.02-0.03 mas mostly not (injection: 40 trials per amplitude, threshold from 100 noise simulations; out/epoch_fits_v2.json). The control fails every test (χ²/dof = 92 at CCD level, ε = 1.3 mas, 4.7σ acceleration, highly significant long-period signal); DR4 itself gives it an orbital solution (gaiadr4.nss_two_body_orbit: P = 1767 ± 45 d, photocentre a = 2.99 ± 0.13 mas, e = 0.24, ϖ = 2.219 ± 0.017 vs DR3 3.463); my blind period search peaked at the longest searchable period (1874 d, span-limited) with Δχ² = 69 vs threshold 17. So the test can fail and does fail on the control. Caveats: (i) passing excludes photocentre wobble ≳ 0.04-0.07 mas, not a companion that contributes little light or one with P ≫ 5 yr; (ii) the DR4 parallaxes are systematically smaller than DR3 (A3) — the epoch data cannot test a global zero-point offset.

### A10. GSP-Phot
None of the five has teff_gspphot in gaiadr3.astrophysical_parameters (rows exist for all five, but teff/logg/mh/distance_gspphot are null for all five and for the control; query q7). Among clean stars within 0.2 mag of the typical-star line, 1.5% lack teff_gspphot (1.46% about the running median, N = 71,643; 1.50% about the [M/H]=0 ridge, N = 69,858); 2.7% of all clean stars and 4.0% of the raw pull lack it. Five of five missing is therefore very unusual for ordinary stars (chance ≈ 0.015^5 if independent). It is probably a consequence of the same under-luminosity (GSP-Phot fits parallax + photometry + XP and can fail when no isochrone matches), so it is a symptom rather than independent evidence. Consistent with that, DR4's XP parameters (ap_origin = ap_xp) for four of the five converge to the same corner: Teff 5360-5530 K, logg 4.61-4.63, and an unphysical negative extinction (A_G = -0.085, E(BP-RP) = -0.043) — i.e. the DR4 fit makes the stars cooler and "de-reddens" them to reconcile the colour with the faint M_G. These DR4 XP Teffs (~5450 K) are 250-300 K cooler than the 5700 K used in A11.

### A11. Radius and log g arithmetic
BC_G(Teff) from Andrae et al. 2018 (A&A 616, A8, eq. 7; Gaia DR2 FLAME polynomial), M_bol,⊙ = 4.74, Teff,⊙ = 5772 K, log g⊙ = 4.438. No extinction.
- 1247688175582546688, M_G = 5.632 (DR3 plx), Teff 5700 K: BC_G = +0.055, L = 0.418 L⊙, **R = 0.66 R⊙**; log g = 4.67 / 4.72 / 4.77 for 0.75 / 0.85 / 0.95 M⊙. With DR4 parallax (M_G 5.619): R = 0.667.
- Normal solar-metallicity MS star of BP-RP 0.812: single-star locus M_G ≈ 4.72 (KDE mode) → at Teff ≈ 5770 K (solar colour) R ≈ 0.98 R⊙, log g ≈ 4.45 (1 M⊙). With the brighter RULES ridge (M_G 4.52) R ≈ 1.08-1.11, log g ≈ 4.35-4.37.
- 817780125554614912, M_G = 5.399: at 5700 K: R = 0.74 R⊙, log g = 4.58 / 4.63 / 4.68; at 5550 K: BC_G = +0.041, R = 0.78 R⊙, log g = 4.53 / 4.58 / 4.63. Normal MS at BP-RP 0.768: M_G ≈ 4.48 (mode) to 4.23 (ridge) → at ~5900 K, R ≈ 1.05-1.17 R⊙, log g ≈ 4.40-4.30 (1 M⊙).

---

## Part B — comparison with the note (note.html; the PDF text is identical)

Part A was complete (sections A1-A12 above, out/partA.json) before I opened the note. After reading it I made two additional lookups to check specific sentences: q9 (DR4 calibrated GSP-Spec gravities of the five) and a look at the five extra near-solar stars already in my A8 data. The note contains no instructions to the reader that I acted on.

### B1. Statement-by-statement table (Gaia-based statements)

| # | Statement in note | My value | Verdict | Matters to a reader? |
|---|---|---|---|---|
| 1 | Title: "one magnitude below the main sequence" | 1.10-1.11 mag below a median/ridge "typical star" line; 0.91 mag below the single-star main-sequence locus (KDE mode); 1.09-1.10 with DR4 plx vs median | REPRODUCED for a median line; 0.9 vs the single-star MS | Moderately: "main sequence" usually means the single-star locus; say which line |
| 2 | Title: "at near-solar metallicity" | [M/H]_ann = -0.28 (DR4), -0.23 (DR3 GSP-Spec) | REPRODUCED (loose wording) | Low |
| 3 | G = 10.60 | 10.597 (DR3); DR4 G = 10.610 | REPRODUCED | No |
| 4 | BP-RP = 0.81 | 0.812 (DR3); 0.814 (DR4) | REPRODUCED | No |
| 5 | 99 pc | 98.4 ± 0.2 (DR3 raw); 98.1 (DR3, Lindegren zero-point); 99.0 (DR4 raw); 98.4 (DR4 with its tentative bias) | DIFFERS by 0.6 pc: 99 comes from raw DR4 parallax without the DR4 bias correction | Low, but say which release and whether zero-point corrected |
| 6 | M_G = 5.62 | 5.632 (DR3 G + DR3 plx); 5.632 (DR4 G + DR4 plx); 5.619 (DR3 G + DR4 plx) | REPRODUCED to 0.01; the note's value mixes DR3 photometry with DR4 parallax | No (0.01 mag) |
| 7 | "Sun-like stars of that colour have M_G ≈ 4.6" | median/ridge 4.52-4.55; single-star locus 4.72; Sun 4.67 | REPRODUCED within estimator range 4.5-4.7 | Moderately: the choice moves the deficit by 0.2 mag |
| 8 | "Gaia RVS give Teff ≈ 5,700 K and [M/H] ≈ -0.3" (LAMOST part: other checker) | Teff 5688 (DR3 GSP-Spec), 5583 (DR4 ANN), 5566/5482 (DR4 raw/calib); [M/H] -0.23 (DR3), -0.28 (DR4 ANN), -0.11 (DR4 calib) | REPRODUCED for DR3 Teff and DR4-ANN [M/H]; DR4 Gaia Teff is 5480-5580 K | Low-moderate: DR4 RVS Teff is ~100-200 K cooler |
| 9 | "A subdwarf this far below the main sequence would need [M/H] ≲ -1" | Clean stars 1.0-1.2 mag below the line: median [M/H]_ann = -1.69, 95% below -1.0; 0.8-1.0 mag below: median -1.21 | REPRODUCED (conservative) | No |
| 10 | "Parallaxes from Gaia DR2, DR3 and DR4 agree to 1%" | 10.215 / 10.162 / 10.102: largest raw difference 1.1% (DR2-DR4); DR3-DR4 0.6% raw, 0.3% after zero-points; DR2-DR4 ≈ 0.9-1.0% after typical zero-points | DIFFERS slightly (1.1% raw) | Low; but the three releases share data, so this is not independent confirmation (wording) |
| 11 | DR4 refit "returns the same parallax from every subset of the data (largest deviation 0.1%)" | my full refit 10.102 ± 0.010 (catalogue 10.1017); 8 subsets: largest deviation 0.14% (1.4σ; odd vs even transits); time halves 0.03%/0.11% | REPRODUCED (0.14% ≈ 0.1%) ; "every subset" overstated | Low |
| 12 | "no acceleration" | 7-parameter fit: 1.4σ (α*), 0.2σ (δ) | REPRODUCED | No |
| 13 | "no wobble above 0.05 mas" | largest periodic amplitude 0.042 mas at 23 d, not significant (Δχ² 16 vs 99% threshold 22-23); injection: 75% recovery at 0.05 mas, 88% at 0.06, 100% at 0.08 → 90% limit ≈ 0.07 mas, for P = 20 d-5 yr | DIFFERS: data support "no detected wobble; limit ≈ 0.07 mas (90%) for P 20 d-5 yr", not a 0.05 mas limit | Moderate: professionals will read it as an upper limit |
| 14 | RUWE 0.93 (DR3), 1.05 (DR4) | 0.925, 1.049 | REPRODUCED | No |
| 15 | "Single-lined" (Gaia part) | DR4 fraction_double_lined = 0, rv_assumed_sb2 = false (LAMOST part: other checker) | REPRODUCED for Gaia | No |
| 16 | "radial velocity scatter 0.9 km/s over 29 Gaia transits" | DR4 rv_nb_transits = 29 ✓; DR4 publishes no RV scatter for this star (no row in gaiadr4.vari_rad_vel_statistics). Inverting the DR3 error formula on DR4's 0.247 km/s error gives ≈ 0.95 km/s (my inference; floor 0.11 assumed). DR3: 22 transits, implied σ ≈ 1.1 km/s, rv_amplitude_robust 4.57 km/s peak-to-peak, χ² p = 0.32 | REPRODUCED approximately as an inference; NOT a catalogue "scatter" | Moderate: label is imprecise; DR3 peak-to-peak is 4.6 km/s |
| 17 | "no Gaia source within 10″" | DR3 cone: none | REPRODUCED | No |
| 18 | "the 6″ the star has moved since 1892" | 6.34″ (1892.0-2026.0), PA 332° | REPRODUCED | No |
| 19 | Caption: "78,543 clean Sun-like stars within 300 pc with a Gaia RVS metallicity" | not reproducible from the stated rules: my nearest variants 77,803-80,286 (DR3 GSP-Spec based); the DR4-ANN version needs a 162k-star query | NOT CHECKED (definition not given) | Low |
| 20 | "131,839 clean Sun-like stars within 300 pc with v_tan < 60 km/s" | 131,839 (full-sky pull, RULES "clean", v_tan < 60) | REPRODUCED exactly | No |
| 21 | "finds five that meet the same constraints (table), about 1 in 26,000" | RULES second count = 48 (incl. the control). With DR4 [M/H]_ann > -0.5 and DR4/DR3 parallax within 3%: **10 stars** — the five plus 3982809352100554880 (D_solar 1.16, [M/H] -0.24), 6613514101216190592 (1.05, -0.22), 2969791699878023808 (0.96, -0.09), 4232043314990924416 (0.87, +0.20), 1150102120571406208 (0.80, -0.12). All ten: flags_gspspec_ann all zero, DR4 5-parameter solution with RUWE 0.96-1.09, no GSP-Phot. On a median-type line with DR4 parallaxes the first three extras have ΔM_G 1.08, 0.97, 0.90 — at or above S3's (note 0.87) | DIFFERS: 8-10, not 5 (unless there are unstated cuts; e.g. the three bluest extras, BP-RP 0.69-0.73, would drop under a ~0.75-0.85 colour window, but then the denominator 131,839 is wrong: it would be ~41,000) | **Yes**: the "not unique / 1 in 26,000" claim; 10/131,839 = 1 in 13,000. Also ±45% Poisson on N = 5 |
| 22 | "Each has had the same distance refit" | My own refits: all five pass; S1 and S4 have 2.5σ / 2.6σ acceleration terms (3σ at CCD level for S4); S4 DR3-DR4 parallax differ 2.8% raw (1.5% after zero-points) | REPRODUCED (all pass) | Low; mention S4's DR3/DR4 difference |
| 23 | "Gaia DR3 GSP-Phot published no solution for any of them" | teff/logg/mh_gspphot null for all five (rows exist); base rate 1.5% among clean stars near the line. The five extra stars in #21 also lack GSP-Phot | REPRODUCED | Low (it is a symptom of the faint M_G, not independent evidence) |
| 24 | Table RA, Dec "(J2000)" | TYC, S1, S4: same at epoch 2000.0 and 2016.0 at this rounding ✓. **S2**: note 01 14 46.2 = epoch 2000.0 (epoch 2016.0 is 46.3). **S3**: note 00 11 21.8 = epoch 2016.0; epoch 2000.0 is **00 11 21.7** (21.745 s). Decs all ✓ | DIFFERS for S3 (0.1 s = 1.1″) and epochs are mixed between rows | Low for finding the stars; but a visible inconsistency |
| 25 | Table G: 10.60, 11.22, 12.28, 12.06, 12.87 | 10.597, 11.225, 12.276, 12.058, 12.869 | REPRODUCED | No |
| 26 | Table d (pc): 99, 147, 207, 203, 298 | DR4 raw: 99.0, 147.3, 206.8, 202.5, 298.2; DR4 bias-corrected: 98.4, 146.1, 204.2, 200.0, 292.2; DR3 raw 98.4, 146.3, 205.3, 200.7, 289.9 | REPRODUCED from raw DR4 parallax (S3: 202.5 → 202, note 203, trivial). Not zero-point corrected: S4 overestimated by ~2% | Low (S4 0.04 mag) |
| 27 | Table ΔM_G: 1.06, 1.10, 0.97, 0.87, 1.13 | running-median line + DR4 plx: 1.09, 1.10, 1.01, 0.90, 1.14; RULES ridge [M/H]=0 + DR3 plx: 1.11, 1.17, 1.02, 0.92, 1.24; single-star locus: 0.91, 0.92, 0.85, 0.74, 1.01 | REPRODUCED within 0.04 mag for a median-type line; 0.15-0.2 mag smaller vs the single-star MS | Moderate: the definition of the line is not stated; 2 decimals overstate precision (systematic ~0.2) |
| 28 | Table [M/H]: -0.28, -0.18, -0.19, +0.15, -0.10 | mh_gspspec_ann -0.277, -0.177, -0.191, +0.155, -0.100 | REPRODUCED | No |
| 29 | Footnote "[M/H]: Gaia DR4 RVS neural network" | = mh_gspspec_ann (S4 has flags_gspspec_ann = 999...; first three flags unset) | REPRODUCED (LAMOST scatter: other checker) | Low (S4 flag worth a word) |
| 30 | "Two readings ... differ in surface gravity by about 0.3 dex" | compact 4.67-4.77 vs normal 4.35-4.45 → 0.22-0.42 | REPRODUCED | No |
| 31 | "R ≈ 0.65 R☉ at 5,700 K" | 0.663 (DR3 M_G), 0.667 (DR4 plx), BC_G Andrae+2018 | REPRODUCED (0.66) | No |
| 32 | "no single-star model of this metallicity produces" | not run (needs isochrones) | NOT CHECKED (models) | — |
| 33 | compact "log g ≈ 4.7-4.85" | 4.67 / 4.72 / 4.77 for 0.75 / 0.85 / 0.95 M☉ (R = 0.66); 4.85 needs M ≈ 1.1 M☉ | DIFFERS at the upper end by ~0.08 dex | Low-moderate (state the mass range) |
| 34 | Normal-size "R ≈ 0.95 R☉ ... about half of its light missing ... log g ≈ 4.45" | single-star locus: R 0.98, log g 4.45 (1 M☉); median line: R 1.08, log g 4.37. ΔM_G = 1.06 mag means 62% of the light missing, not half; "half" corresponds to ~0.75 mag | log g REPRODUCED; "about half" DIFFERS from the note's own ΔM_G (62%) | Moderate (internal inconsistency a referee will see) |
| 35 | "Five existing gravities for TYC 1463-557-1 that do not use the parallax (LAMOST pipelines, Gaia RVS) run from 4.34 to 4.66" (LAMOST part: other checker) | Gaia RVS gravities: DR3 GSP-Spec 4.52 (raw), DR4 ANN 4.34, DR4 GSP-Spec raw **3.90**, DR4 GSP-Spec calibrated **4.82** | PARTLY: the two Gaia values in range exist; two further Gaia values (3.90 raw, 4.82 calibrated) are outside it and not mentioned. I did not establish whether logg_gspspec_calib uses the parallax (its near-constant 4.70-4.85 for all five suggests it may) | Moderate: say why those are excluded |
| 36 | S1: "normal size predicts 4.31 and a compact star 4.69" (APOGEE values: other checker) | normal 4.30 (median line, ~5900 K, 1 M☉) to 4.40 (single-star locus); compact 4.58-4.68 at 5700 K and 4.53-4.63 at 5550 K for 0.75-0.95 M☉; 4.69 needs ~1 M☉ or Teff ≈ 5900 K. Gaia Teff for S1: 5537 (DR3), 5694 (DR4 ANN) | DIFFERS slightly; assumptions (Teff, mass) not stated | Moderate |
| 37 | S1 "nine determinations span 4.08-4.47" (non-Gaia ones: other checker) | Gaia values for S1: DR4 ANN 4.08 ✓ (the low end), DR3 GSP-Spec raw 3.14, DR4 raw 2.69, DR4 calibrated 4.70 | NOT REPRODUCED if Gaia values are included (span would be 2.69-4.70, or 4.08-4.70 with calibrated values) | Moderate: same issue as #35 |
| 38 | "S1 (G = 11.2)" | 11.225 | REPRODUCED | No |
| 39 | "three milder cases (0.6-0.8 mag faint) in GALAH DR4" | stars not identified | NOT CHECKED (other checker for GALAH; Gaia deficit not checkable without ids) | — |
| 40 | Figure: the five plotted ~1 mag below the solid "typical star" line | positions consistent with my M_G and colours; line at BP-RP 0.81 ≈ 4.56 | REPRODUCED | No |

Other-checker statements (not checked here): LAMOST Teff/[M/H]/gravities; GALEX NUV [M/H] = -0.5 ± 0.2; deficit 0.23-4.6 µm within 10%; WISE/IRAS/AKARI/Planck re-emission < 2%; Harvard plates (0.1 mag since 1892); TESS (0.02%); APOGEE 4.37 ± 0.03 and S1 gravities; GALAH DR4 cases; "none in GALAH"; ESO/Keck/CADC/GALAH archive search; Existing-spectra column; Zackrisson et al. (2018) reference; exposure-time estimate.

### B2. Wording a professional stellar astronomer would call wrong, loose or overstated (with replacements)

1. **"RA, Dec (J2000)"** — mixed epochs (S2 row is epoch 2000.0, S3 row is epoch 2016.0) and Gaia positions are ICRS. Replace with "RA, Dec (ICRS, epoch 2000.0)" and correct S3 to **00 11 21.7 −44 37 44** (or label "ICRS, epoch 2016.0" and change S2 to 01 14 46.3).
2. **"radial velocity scatter 0.9 km/s over 29 Gaia transits"** — no Gaia catalogue column gives an RV scatter for this star; 0.9 km/s is inferred from the uncertainty of the median RV. Replace: "Gaia RV constant within errors (DR3: 22 transits, χ² p = 0.32, peak-to-peak 4.6 km/s; DR4: 29 transits, RV uncertainty 0.25 km/s, implying a per-transit scatter of ≈ 1 km/s)".
3. **"no wobble above 0.05 mas"** — overstated and missing qualifiers. Replace: "no significant periodic photocentre motion; injection tests show a wobble of ≳ 0.07 mas (90% detection) with periods 20 d-5 yr would have been found".
4. **"returns the same parallax from every subset of the data"** — only a handful of subsets were tested. Replace: "time halves, scan-angle halves and alternate transits all agree with the full fit to ≤ 0.14% (≤ 1.5σ)".
5. **"Parallaxes from Gaia DR2, DR3 and DR4 agree to 1%"** — raw values differ by 1.1%, and the releases share most of their data, so this is a consistency check, not three independent measurements. Replace: "DR2, DR3 and DR4 parallaxes agree to ≤ 1.1% (DR3-DR4: 0.3% after zero-point corrections); the DR4 epoch data, refitted independently, give 10.102 ± 0.010 mas".
6. **Distances (99 pc and the d column) and M_G = 5.62** — raw DR4 parallaxes, no zero-point correction, combined with DR3 photometry. State "d = 1/ϖ(DR4), not corrected for the DR4 parallax bias (−0.06 mas)", or give corrected values (98.4, 146, 204, 200, 292 pc). S4 changes by 2%.
7. **"one magnitude below the main sequence" / "Sun-like stars of that colour have M_G ≈ 4.6" / "typical star"** — the reference line is a median-type line that sits ~0.2 mag above the single-star main sequence (binaries). Against the single-star locus TYC 1463-557-1 is 0.9 mag below. Replace: "1.1 mag below the median star of its colour (0.9 mag below the single-star main sequence)" and define the line in the caption.
8. **"about half of its light missing"** — contradicts ΔM_G = 1.06 (62% missing). Replace with "about 60% of its light missing" or state the reference (R = 0.95 R☉ normal star → 51%).
9. **"finds five that meet the same constraints ... about 1 in 26,000"** — the constraints are not stated, and applying the stated ones I find 10 (or 8 with a looser reading). Also N = 5 carries ±45% Poisson uncertainty. Replace with the explicit cuts and the correct number, e.g. "10 stars (≈ 1 in 13,000) meet D ≥ 0.8 mag, v_tan < 60 km/s, [M/H]_ann > −0.5, DR3/DR4 parallaxes within 3%; we list the five with existing spectra", or give the extra cut that removes the others.
10. **"Sun-like"** for 0.65 ≤ BP−RP ≤ 1.00 (roughly 5,000-6,200 K) — loose. Replace with "solar-type (FGK) dwarfs, 0.65 ≤ BP−RP ≤ 1.00".
11. **"low-resolution metallicities"** — Gaia RVS (R ≈ 11,500) is medium resolution. Replace with "the survey (LAMOST low-resolution, Gaia RVS medium-resolution) metallicities".
12. **"log g ≈ 4.7-4.85"** — for R = 0.66 R☉ and 0.75-0.95 M☉ the range is 4.67-4.77; 4.85 needs ~1.1 M☉. Replace with "log g ≈ 4.7-4.8 (0.75-0.95 M☉)" and state the masses.
13. **S1 "compact star 4.69"** — depends on unstated Teff and mass (4.53-4.68 for 5550-5700 K, 0.75-0.95 M☉). State the assumptions.
14. **Gravity ranges "4.34 to 4.66" (TYC) and "4.08-4.47" (S1)** — omit Gaia DR4 GSP-Spec gravities (raw 3.90 / 2.69; calibrated 4.82 / 4.70). Say which were excluded and why (raw values uncalibrated; calibrated values may depend on the parallax), otherwise a reader can call it selective.
15. **Two-decimal ΔM_G** — the reference-line systematic is ~0.2 mag; quote to 0.1 or add "±0.1 (choice of reference line)".
16. **"near-solar metallicity"** — acceptable, but "[M/H] ≈ −0.3 (mildly metal-poor)" is more exact and matches the table.
17. **"no Gaia source within 10″"** — add "in Gaia DR3 (insensitive to faint companions within ~1-2″)".
18. **"no acceleration"** → "no significant acceleration (< 1.5σ)"; for S1 and S4 the acceleration terms are at 2.5-2.6σ, which a professional might want to know if all five are said to have passed "the same distance refit".

### B3. Bottom line
- **Stop-and-fix:** "finds five that meet the same constraints ... about 1 in 26,000" does not reproduce. Applying the stated rules (second count) plus DR4 [M/H]_ann > −0.5 and DR3/DR4 parallax agreement gives 10 stars, at least 3 of them with ΔM_G ≥ S3's on any reference line (3982809352100554880, 6613514101216190592, 2969791699878023808). Unless an unstated cut removes them, the count is 8-10 (≈ 1 in 13,000-16,000). I could not test whether they fail the epoch refit (no epoch files), but their DR4 RUWE 0.96-1.09 and 0.3-1.4% DR3/DR4 parallax agreement suggest they would pass. Everything else Gaia-based that matters (M_G, deficit ≈ 1 mag on a median line, DR4 [M/H], parallax consistency, refit, RUWE, no neighbour, GSP-Phot absence, R ≈ 0.66 R☉) reproduces.
- **Reword:** the J2000 column (mixed epochs; S3 RA should be 21.7 s at epoch 2000), "RV scatter 0.9 km/s", "no wobble above 0.05 mas" (my limit ≈ 0.07 mas, 90%), "every subset", "agree to 1%" (1.1% raw), "about half of its light" vs ΔM_G = 1.06 (62%), "one magnitude below the main sequence" (0.9 below the single-star sequence), compact log g upper end 4.85 (4.77 for ≤ 0.95 M☉), the S1 4.69 prediction (unstated Teff/mass), "low-resolution", and the gravity ranges that leave out the DR4 GSP-Spec gravities (raw 3.90/2.69, calibrated 4.82/4.70).
- **Not checked:** the 78,543 caption count (definition not given), whether DR4 logg_gspspec_calib uses the parallax, the "no single-star model" claim (no isochrones run), the epoch refit of the five extra stars, GALAH "milder cases" (no ids), and all non-Gaia statements (other checker). Input note: raw/census_parts covers only 2/3 of the sky (source_id ≥ 2^61); I completed it myself, and the note's 131,839 matches my full-sky number, so the note is not affected.
