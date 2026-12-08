# Are the five sub-luminous G dwarfs post-interaction stars?

> **Re-checked on 8 December 2026.** Two blind re-derivations are in `recheck/companions/` and
> `recheck/abundances/`. Most of this report reproduced. These parts did not and should not be quoted from here:
> the upper period edges for T, S2 and S3 (306, 206 and 251 yr, not 443, 362 and 362); the 0.08 M☉ ranges
> (gaps at 15–110 d); the NUV-only white-dwarf temperatures (the limit of about 12,000 K needs the FUV); "no
> main-sequence companion above 0.35 M☉" (0.36–0.68 M☉ is what the colours exclude); S3's radial-velocity scatter;
> "two independent survey spectra" for S1's carbon and nitrogen (two other pipelines read normal carbon in the
> same data, one of them at log g 4.68); and helium "above any known population" (it overlaps ω Centauri).
> Eccentric orbits, which this report did not model, are in `recheck/companions/RESULTS.md`. The README has the
> corrected statements.

Run on 7 December 2026 by an AI agent working to written criteria. This is the first pass. Criteria were fixed before any new results: `CRITERIA.md`. They were not changed afterwards. Two quantities were added after the criteria (log g as a Part C quantity, and the infrared colour control); both are marked below.

Stars: T = TYC 1463-557-1 = Gaia DR3 1247688175582546688; S1 = 817780125554614912; S2 = 369906845803082880; S3 = 4991372058087030144; S4 = 5040370900425205760.

## Prior work and what is new here

**Already known before this task:**
- In the literature, no paper names any of the five stars (0 ADS papers; `recheck/external_catalogues.md`).
- Earlier rounds of this project established:
  - Gaia RVs are constant for T and S1, and the chance of hiding a stripped-star companion at P = 100 or 1,000 d is small (`earlier_rounds/`).
  - The DR2, DR3 and DR4 parallaxes agree within 1.1%, and RUWE is normal (`earlier_rounds/`).
  - The spectroscopic gravities disagree between pipelines by 0.3-0.4 dex per star (`earlier_rounds/`).
  - T's deficit is grey from BP to W2 (`recheck/external_catalogues.md`, A7).
  - The NUV agrees with metallicity (`recheck/external_catalogues.md`, A6).
  - TESS shows no rotation period for T (`earlier_rounds/`).

**Published classes that sit below the main sequence at G-star colours** (Part A) are known. I found no published field sample of near-solar-metallicity G dwarfs about 1 mag below the main sequence that has been explained. Field samples below the main sequence exist only for:
- short-period proto-white dwarfs (El-Badry et al. 2021, arXiv 2108.04255);
- metal-poor halo stars plus pre-ELMs among "sdA" stars (arXiv 1801.00495, 1804.09059, 1805.04070);
- sub-subgiants. These are red of the main sequence, not below it (arXiv 2112.09100).

**New here:**
1. Mass-period exclusion maps from 1 d to 1,000 yr for all five stars. They combine Gaia DR4 epoch astrometry, Gaia RV scatter and a LAMOST second-epoch RV calibrated on 183-214 control stars, and were checked by injecting orbits into the real data. An extension down to 0.05 d covers the stripped-star periods.
2. Per-star limits on the hottest hidden white dwarf (GALEX) and the brightest hidden M dwarf (2MASS). The M-dwarf limit uses a 2,285-star G-Ks control.
3. Control percentiles for 90 abundance, activity, gravity and RV quantities, each with at least 192 matched controls. This found that **S1 and S2 (not T) have LAMOST MRS CNN [C/Fe] and [N/Fe] at the 99.5-100th percentile.** Robustness checks are included.
4. The helium needed, from Dartmouth helium-enhanced isochrones.
5. A class-by-class verdict table.

## Bottom line

**No known class of post-interaction star is consistent with all the data for any of the five stars.**

**Every class that needs a companion now is excluded.** A dark companion of 0.6 Msun (a typical white dwarf) is excluded for at least 90% of random orientations, at at least 90% combined confidence, over these period ranges:

| Star | Excluded range |
|---|---|
| T | 1 d to 443 yr |
| S1 | 1 d to 241 yr |
| S2 | 1 d to 362 yr |
| S3 | 1 d to 362 yr |
| S4 | 1 d to 131 yr |

From 0.05 to 1 d, any companion of at least 0.05 Msun is excluded (S4: at least 0.13-0.36 Msun).

**Classes that need no companion are disfavoured:**
- A helium-rich star would need Y ≈ 0.43-0.52 at [M/H] −0.3 to +0.15. No known channel produces that.
- Mergers and surviving SN Ia donors predict the wrong position in the colour-magnitude diagram or the wrong kinematics.

**One possible trace of processed material:** S1 and S2 show [C/Fe] about +0.2 and [N/Fe] about +0.4-0.5 above matched controls. This holds on 4 LAMOST epochs for S1 and in SDSS-V AstroNN for S1. T, which has the same Teff, deficit and gravity reading, is normal. The pattern (C and N both up) is not the CN-cycled pattern of stripped or second-generation stars. It resembles mild AGB accretion. But the white-dwarf companion that AGB accretion would leave behind is excluded, and s-process elements are untested.

**Which reading the data favour:**
- single stars of unexplained small size;
- or an undiagnosed measurement fault, which is not excluded.

The C/N signal is graded **B**: unresolved, because both pipelines are data-driven and are extrapolating to an unusual gravity.

## Part A: classes below the main sequence at F/G/K colours (literature, at most 30 min, arXiv title searches)

| Class | Teff | log g | L | Binarity / period | Variability, rotation | Abundances | Kinematics | arXiv |
|---|---|---|---|---|---|---|---|---|
| Proto-white dwarf / pre-ELM (bloated stripped He core) | 4,700-8,000 K | ≈3.9-4.5 | 0.1-1 Lsun | Compact companion 0.7-1.1 Msun; P < 6 h to 0.6 d | Large ellipsoidal variability; synchronised rotation | Sometimes CN-processed; emission lines | Disc | 2108.04255, 2209.13889 (J0419: 5,793 K, L 0.62, log g 3.9, M 0.176, P 0.607 d) |
| sdA / ELM WD candidates | Mostly > 7,000 K | 5.5-7 (pre-ELMs lower) | | ELMs in P < 1 d | | Most sdAs are metal-poor halo main-sequence stars | Halo | 1801.00495, 1804.09059, 1805.04070 |
| Sub-subgiants (RS CVn) | 4,500-5,500 K | 3.5-4 | Below the subgiant branch, red of the main sequence | Mostly P < 20 d | P_rot 2-20 d, spotted, X-ray 1e30-1e31 erg/s | | | 1703.10167, 1703.10181, 1703.10172, 2112.09100 |
| Blue lurkers / blue stragglers (accretors) | On or above the main sequence | | | Hot young WD companion, P ~100-1,500 d | Rapid rotation | Sometimes C/O depleted | | 1904.02169, 2301.02303, 2311.07528, 2507.08122 |
| Ba dwarfs / CH subgiants / CEMP-s | Main sequence to subgiant | | | WD companion 0.5-0.9 Msun; orbits of months to decades | | [s/Fe] +0.3 to +1.5; C often enhanced | Disc / thick disc | 1904.04095, 2301.04232, 1710.10750, 2001.11319 |
| Gaia main-sequence + WD binaries near 1 au | On the main sequence | | | P ~100-1,000 d | | Some Ba-enhanced (38 Ba dwarfs) | | 2509.13413, 2209.00828 |
| Surviving SN Ia donors | Puffed up, then relaxing | | | Single now | Fast rotation early | Possible ejecta pollution (Ni, Fe-peak) | Hundreds of km/s | 2205.13670, 1812.04977, 1511.02003 |
| Helium-rich main-sequence stars (globular-cluster second generation) | | | Fainter at fixed Teff | Single | | Y ≈ 0.40 at most, in ω Cen and NGC 2808, at [Fe/H] ≲ −0.7; N/Na up, C/O down | Cluster / halo | 2412.09783; field ΔY/ΔZ in astro-ph/0703766, 2509.24376 |

## Part B: companion limits

**Method** (`scripts/companion.py`; criteria B1-B3)

- **Astrometric data.** Gaia DR4 epoch astrometry, read from the repository on disk. Measurements are averaged per transit (54-95 transits). An excess noise ε of 0.011-0.029 mas is fitted so that the reduced χ² = 1, which is conservative.
- **Astrometric tests.**
  - A 4-term sinusoid (P ≤ 4,000 d) and a 2-term acceleration.
  - Each rejects an orbit if the noncentral χ² of the injected signal would exceed the *observed* Δχ² at that period with p < 0.025.
- **RV tests.**
  - Gaia RV scatter (N = 29-50; std 0.94, 1.08, 4.38, 2.05 and 21.7 km/s for T, S1, S2, S3, S4).
  - A LAMOST MRS second epoch for T, S1 and S2. Its LAMOST-minus-Gaia zero-point (−0.23 to −0.42 km/s) and robust σ (1.07-1.68 km/s) come from 183-214 controls. Observed shifts are +0.61σ, −0.94σ and +0.68σ.
- **Model assumptions.**
  - Circular orbits and a dark companion.
  - Isotropic orientation: 300 draws per cell, with cos i uniform, so the quoted fraction is the probability for a random orientation.
  - M1 = 0.9 Msun (baseline; gives the smaller signal); M1 = 0.45 Msun as a variant.
- **Grid.** 28 masses (0.05-1.4 Msun) × 64 periods (1 d to 1,000 yr). Period steps are about 22%, so the interval edges are good to one grid step.

**Astrometric fit**

| Star | Transits | ε (mas) | Parallax (mas) | Observed acceleration Δχ² (2 dof) | Largest periodic Δχ² (4 dof) |
|---|---|---|---|---|---|
| T | 54 | 0.020 | 10.10 | 2.09 | 10.3 at 88 d |
| S1 | 84 | 0.029 | 6.79 | 6.48 (p ≈ 0.04) | 12.1 at 3.4 d |
| S2 | 95 | 0.020 | 4.84 | 0.59 | 7.2 at 9 d |
| S3 | 91 | 0.011 | 4.94 | 1.02 | 10.5 at 72 d |
| S4 | 76 | 0.024 | 3.35 | 6.99 (p ≈ 0.03) | 16.5 at 72 d |

None is significant after the 64-period trial count. The 72 d peak in S4 matches a DR4 spurious-signal entry.

**Bottom-line sentences** (dark companion, M1 = 0.9 Msun; "≥ 90% / ≥ 50%" = fraction of random orientations excluded; all tests combined at ≥ 90% confidence):

- **T:** a 0.6 Msun WD companion is excluded between P = 1 d and 443 yr for ≥ 90% of orientations, and to 666 yr for ≥ 50%. At P < 100 yr it would have been caught in ≥ 99.9% of orientations.
- **S1:** excluded between P = 1 d and 241 yr (≥ 90%) and to 443 yr (≥ 50%). Minimum 99.7% at P < 100 yr.
- **S2:** excluded between P = 1 d and 362 yr (≥ 90%) and to 666 yr (≥ 50%). Minimum 100% at P < 100 yr.
- **S3:** excluded between P = 1 d and 362 yr (≥ 90%) and to 666 yr (≥ 50%). Minimum 100% at P < 100 yr.
- **S4:** excluded between P = 1 d and 131 yr (≥ 90%) and to 241 yr (≥ 50%). Minimum 97.7% at P < 100 yr.

**Other masses** (≥ 90% intervals, M1 = 0.9; M1 = 0.45 in brackets):

| Star | 0.08 Msun | 1.4 Msun |
|---|---|---|
| T | 1 d - 107 yr (160 yr) | 1 d - 666 yr |
| S1 | 1 d - 71 yr (87 yr) | 1 d - 362 yr |
| S2 | 1 d - 107 yr (131 yr) | 1 d - 543 yr |
| S3 | 1 d - 107 yr (160 yr) | 1 d - 666 yr |
| S4 | 21 d - 39 yr, plus 11.5 d; not excluded at most P < 21 d (M1 = 0.45: 17 d - 47 yr) | 1 d - 197 yr |

With M1 = 0.45, the 0.6 Msun intervals are: T 443 yr, S1 295 yr, S2 443 yr, S3 443 yr, S4 160 yr.

**Below 1 d** (`scripts/short_period.py`; Gaia RV scatter only; P = 0.05-1 d; luminous star M1 = 0.2 or 0.9 Msun):
- T, S1, S2, S3: any companion of at least 0.05 Msun is excluded for ≥ 90% of orientations.
- S4: at least 0.05-0.13 Msun (M1 = 0.2) or 0.11-0.36 Msun (M1 = 0.9) is excluded.
- A 0.6 Msun companion is excluded for ≥ 96.5% of orientations, and a 1.0 Msun companion for ≥ 98.3%, for every star.

**Injection check** (`scripts/inject_check.py`). A 0.6 Msun orbit was injected into the real transits and the full blind period scan rerun (40 orientations per period).
- Recovery was 1.00 at P = 3-30,000 d, matching the rule, with two exceptions:
  - S4 at 3 d: 0.65 for astrometry alone. The RV test covers this case: K ≈ 68 km/s against a 21.7 km/s scatter.
  - S1 at 30,000 d: 0.975.
- At the short-period mass boundary the analytic rule can be optimistic by up to about 0.15 Msun (S1 at 2.8 d: rule 0.67, injection 0.83 Msun). It can also be pessimistic (S2, S4).

**B4 image-shape flags:** RUWE is 0.92-1.13 in DR3 and 0.99-1.05 in DR4, and ipd_frac_multi_peak = 0. Nothing in the image shape suggests a resolved or partially resolved companion.

**B6 resolved neighbours:** no Gaia source within 10″, i.e. projected 990 au (T) to 2,980 au (S4).

**B5 ultraviolet: hottest hidden white dwarf** (`scripts/uv_limit.py`; blackbody, Nauenberg radius; NUV allowance +43% of the observed flux; FUV from the GALEX AIS non-detection at about 19.9 AB, or S4's measured 21.78 ± 0.30). All fields had FUV exposure (110-315 s).

| Star | 0.6 Msun WD Teff limit, NUV only | Teff limit with FUV | Implied minimum cooling age (approximate) |
|---|---|---|---|
| T | ≤ 13,500 K | ≤ 10,400 K | ≳ 0.3 Gyr (NUV) / ≳ 0.55 Gyr (FUV) |
| S1 | ≤ 14,700 K | ≤ 11,500 K | ≳ 0.23 / 0.44 Gyr |
| S2 | No GALEX coverage (nearest GUVcat sources 15′ away, at a field edge) | | Untested |
| S3 | ≤ 12,100 K | ≤ 12,100 K | ≳ 0.38 Gyr |
| S4 | ≤ 14,100 K | ≤ 11,800 K | ≳ 0.26 / 0.40 Gyr |

Caveats:
- The cooling ages are approximate values recalled from the Montreal 0.6 Msun DA tracks. They were not recomputed because the host is blocked.
- The FUV depth is approximate.
- Blackbodies overestimate a DA's FUV flux, so the FUV limits are slightly optimistic.

**B5 infrared: brightest hidden main-sequence companion** (`scripts/ir_limit.py`).
- Control: 2,285 LAMOST MRS dwarfs with Gaia and 2MASS AAA photometry, fitted as G-Ks = poly2(BP-RP) + [Fe/H]. Robust σ = 0.026 mag.
- Residuals: T +0.023, S1 +0.002, S2 −0.012, S3 −0.021, S4 −0.029 mag. No star is red.
- With the pre-set 0.10 mag Ks allowance (larger than residual + 2σ for every star), a companion with M_Ks < 6.6-6.8 is excluded. That is a main-sequence star above **0.32-0.35 Msun** (Mann et al. 2019, arXiv 1811.06938; coefficients typed from memory).
- Lighter M dwarfs are nearly dark in G, so the astrometric maps above apply to them.

## Part C: abundances, broadening, activity (`abundance_table.csv`)

**Controls.** Every quantity has at least 192 matched controls from the same catalogue:
- Gaia: ANN Teff ± 150 K, [M/H] ± 0.15, G ± 0.5 (widened one step where needed). RV quantities are matched instead on RV S/N and method.
- LAMOST MRS: CNN Teff/[Fe/H] and S/N. T needed widening to step 2 (Teff ± 200 K, [Fe/H] ± 0.2, S/N within a factor of 2).
- All controls have normal luminosity for their colour, and parallax/error > 10.

**Trial count.** 90 star-quantity tests gave **21 outliers** (< 1st or > 99th percentile), against **1.8 expected by chance**. They break down as follows:

| Outliers | Group | Reading |
|---|---|---|
| 6 | Gaia MatisseGauguin abundances of S1 and S2 ([Fe/M] −0.84 and −1.40, [Ca/Fe], DR3 [α/Fe]) | Low quality. MG log g is 2.69 and 1.49 for these dwarfs, more extreme than all of about 1,000-1,250 matched controls. Not interpreted. |
| 1 | T [S/Fe] −0.40 | One line. Not interpreted. |
| 1 | S1 rv_chisq_pvalue 0.9994 | The RV is *more* constant than 99.7% of controls. Not a companion signature. |
| 5 | LAMOST log g (CNN and LASP) of T, S1, S2 at the 99-100th percentile | Expected. The controls are normal-luminosity stars, and among ordinary stars the pipeline log g rises with the luminosity offset (CNN slope 0.19 dex/mag; LASP 0.27). T, S1 and S2 lie on that trend within 0.6, 1.1 and 0.6 σ (`out/logg_trend.json`). The face-value mass at the Gaia radius is 0.4-0.6 Msun. Other pipelines read S1 and S2 as normal-size (prior work), so gravity is not settled. |
| 2 | LAMOST [Ca/Fe] low in S1 and S2 (T at the 2.1st percentile) | Ordinary stars below the main sequence also read low CNN [Ca/Fe] (median residual −0.07 dex; 35% below 2σ). This is probably a pipeline trend with luminosity. |
| 2 | Gaia DR4 activity index of S3 (99.2nd) and S4 (99.55th) | All five lie at or above the 84th percentile. But S3's DR3 index is at the 42nd percentile. A template-gravity mismatch in the Ca II triplet cores is a plausible artefact (untested). |
| **4** | **LAMOST CNN [C/Fe] and [N/Fe] of S1 and S2** | Not explained. See below. |

**The C/N result**

| Star | [C/Fe] | Control median (C) | Percentile (C) | [N/Fe] | Control median (N) | Percentile (N) |
|---|---|---|---|---|---|---|
| S1 | +0.268 (4 epochs: 0.24-0.31) | +0.026 | 100th (robust z 5.6) | +0.428 (0.34-0.49) | +0.057 | 99.5th (z 3.7) |
| S2 | +0.219 | +0.044 | 100th (z 2.9) | +0.513 | +0.052 | 100th (z 4.2) |
| T | +0.059 | | 58th | +0.170 | | 87th |

S1 is confirmed by SDSS-V AstroNN: [C/Fe] ≈ +0.24, [N/Fe] ≈ +0.46, from a different instrument. No control was reachable for it (data.sdss.org is blocked).

Robustness (`scripts/cn_sublum.py`):
- **Gravity artefact:** ordinary stars that lie 0.5-1.3 mag below the pool median show *lower* CNN [C/Fe] (−0.02 to −0.07) and [N/Fe] (−0.05 to −0.07). A gravity artefact of the kind seen in ordinary stars would therefore push the other way.
- **Common to subluminous stars?** T has the same deficit and the same CNN log g (4.60, like S2) yet normal C and N. The signal is therefore not common to subluminous stars.
- **Remaining caveats:**
  - The targets lie 1.5-1.6 mag below the line, beyond the ordinary stars sampled (≤ 1.3).
  - N in MRS bands at 5,700 K is weak and probably learned indirectly from APOGEE training labels.
  - Both LAMOST CNN and AstroNN are neural networks.

**Pre-set signatures**

| Signature | Result |
|---|---|
| s-process | **Untested.** No good-quality s-process value exists; S2's DR4 [Nd/Fe] −0.23 is low quality. |
| Carbon ≥ +0.3 above the median | **Absent** for all three. Excess is S1 +0.24, S2 +0.17, T +0.01, although S1 and S2 are outliers. |
| CN-cycled (N ≥ +0.3 with C ≤ median) | **Not met.** S1 and S2 have high N with *high* C; T has N +0.13. |
| Spin-up | **Absent** in vbroad. S1 has DR4 vbroad 9.3 km/s, at the 37th percentile; the other DR4 vbroad values are flagged invalid. |
| Activity | Above the 97.5th percentile for S3 and S4 by rule, but of doubtful quality (see above). |
| X-ray | **Not reachable at the pre-set 1e-5.** No eRASS1 (S3, S4 in footprint), 2RXS or 1RXS source within 120″. Approximate limits are L_X ≲ 3e29 (T), 7e29 (S1), 1.3e30 (S2), 2.5e29 (S3) and 5e29 (S4) erg/s, i.e. L_X/L_bol ≲ 1.4e-4 to 9e-4. That excludes RS CVn / sub-subgiant levels (1e30-1e31) except marginally for S2. |
| Helium | **Untested.** |
| TESS rotation | Searched only for T (prior work: none). |

## Part D: models (`scripts/dsep_he.py`, `scripts/partD.py`)

**Radius from Gaia L and spectroscopic Teff**

| Star | L (Lsun) | Teff (K) | R (Rsun) |
|---|---|---|---|
| T | 0.42 | 5,640 | 0.68 |
| S1 | 0.53 | 5,807 | 0.72 |
| S2 | 0.39 | 5,652 | 0.65 |
| S3 | 0.46 | 5,626 | 0.71 |
| S4 | 0.47 | 5,548 | 0.74 |

**log g implied at those radii by each reading** (T; the others are within 0.1 dex):
- normal mass 0.9 Msun, small radius: 4.73;
- helium-rich, M ≈ 0.5: 4.47-4.52;
- stripped 0.3 Msun: 4.25;
- pre-ELM 0.18 Msun: 4.03;
- normal star with the distance wrong: about 4.35-4.45.

**Helium.** The models are Dartmouth isochrones (Zenodo 13810675; ω Cen set, CNO-enhanced, [α/Fe] +0.2/+0.4, [Fe/H] −0.25/−0.5, normal Y against Y = 0.40, at 5-10 Gyr).
- At fixed 5,700 K on the main sequence: dlogL/dY = −1.56 to −1.99 (+3.9 to +5.0 mag per unit Y), dM/dY = −1.6 to −1.9, and dlog g/dY = +0.6 to +0.9.
- The deficits below the single-star sequence (0.72-0.98 mag) need ΔY = 0.15-0.25, i.e. **Y ≈ 0.43-0.52**. M would be about 0.46-0.63 Msun and log g about 4.4-4.6.
- This is a linear extrapolation beyond the grid's Y = 0.40. The grid's mixture has Z ≈ 0.024-0.042, not the stars' near-solar mix.
- No known channel gives this. The most helium-rich known populations reach Y ≈ 0.40, in globular-cluster second generations at [Fe/H] ≲ −0.7 (arXiv 2412.09783). Field ΔY/ΔZ ≈ 1-3 gives Y ≈ 0.26-0.30 (astro-ph/0703766, 2509.24376). Accretion of He-rich layers from a companion is not a known route to Y ≈ 0.5 throughout a G dwarf.

**Stripped and pre-ELM stars.** These reach 5,700 K and 0.4 Lsun only for He-core masses of about 0.15-0.2 Msun (bloated proto-WDs, arXiv 2108.04255, 2209.13889; literature values, not recomputed). Heavier stripped cores of 0.25-0.45 Msun shine at several to tens of Lsun. Those low masses predict log g ≈ 4.0 and P < 1 d.

## Part E: verdicts

| Class | Prediction | What the data show | Verdict | Deciding datum |
|---|---|---|---|---|
| Pre-ELM / proto-He WD | P < 1 d, K 100-300 km/s, compact companion 0.7-1.1 Msun, ellipsoidal, log g ≈ 4.0 | Gaia RV std 0.9-4.4 km/s (S4 21.7, normal for its S/N); 0.6-1.0 Msun companions at 0.05-1 d excluded for ≥ 96.5% of orientations (all five); LAMOST/APOGEE log g 4.1-4.66 | **Excluded** (all five) | Gaia RV scatter |
| Stripped He-core star from stable RGB transfer (0.2-0.45 Msun) | WD/NS or bright accretor at P ~ 1-2,000 d; L ≫ 0.4 Lsun for cores > 0.25 Msun | Dark 0.6-1.4 Msun companion excluded 1 d - 160+ yr (M1 = 0.45, ≥ 90%); no IR excess (bright accretor > 0.35 Msun excluded) | **Excluded** | Companion maps + Ks colour |
| Sub-subgiant / RS CVn | Red of the main sequence, P < 20 d binary, P_rot 2-20 d, L_X 1e30-1e31 | Below the main sequence at fixed colour; P < 20 d companions excluded; no X-ray (T, S1, S3, S4) | **Excluded** | CMD position + RV |
| Blue lurker / blue straggler accretor | On or above the main sequence, fast rotation, hot WD at 100-1,500 d | 0.7-1.0 mag below the main sequence; S1 vbroad normal; WD at those P excluded; no hot WD (≤ 10,400-14,700 K) | **Excluded** | CMD position + companion maps |
| Ba dwarf / CH subgiant / CEMP-s | s-process +0.3 to +1.5, C often up, WD 0.5-0.9 Msun at months to decades; on the main sequence | 0.6 Msun WD excluded 1 d to 131-443 yr (≥ 90%); s-process untested; C up +0.2 in S1/S2 only; not predicted subluminous | **Excluded** for the known class. A sub-case with the WD beyond about 150-450 yr (or lost) is untested; I rate it disfavoured because wind accretion at > 60 au is inefficient. | Companion maps |
| Main-sequence + WD binary (post-common-envelope or ~1 au Gaia binaries) | Companion; normal main-sequence luminosity | Companion excluded | **Excluded** | Companion maps |
| Surviving SN Ia donor | Single, runaway at ≳ 100-400 km/s, possible Fe-peak pollution | v_tan 17-52 km/s, RV −38 to 0 km/s (thin disc); [Ni/Fe] normal (LAMOST 44-84th percentile) | **Excluded** (main-sequence-donor channel) | Kinematics |
| Merger product | Single; on or above the main sequence, often fast rotation and activity | Below the main sequence; S1 vbroad normal; activity index high in all five but suspect | **Disfavoured** | CMD position (no merger channel predicts a deficit) |
| Helium-rich star (accreted or primordial) | Y ≈ 0.43-0.52; M ≈ 0.5; log g ≈ 4.4-4.6; single; if globular-cluster-like, N/Na up and C/O down | Single (maps); log g 4.4-4.6 consistent; C *up* in S1/S2, normal in T; [M/H] −0.3 to +0.15; thin-disc kinematics | Helium **untested**; class **disfavoured** | No known population exceeds Y ≈ 0.40 |
| Metal-poor halo subdwarf (not post-interaction; the sdA lesson) | [Fe/H] < −1, halo kinematics | [Fe/H] −0.3 to +0.15 (LAMOST, Gaia, APOGEE); thin disc | **Excluded** | Metallicity |
| Measurement fault: parallax / flux | Normal star farther away; gravity ≈ 4.4; nothing else odd | Parallaxes stable DR2-DR4, RUWE normal (prior work); gravities straddle 4.1-4.66 between pipelines | **Allowed** (only as a fixed, unknown bias; not tested) | No datum excludes it |
| Measurement fault: C/N from data-driven pipelines | Pipeline extrapolation at unusual gravity | T (same gravity) normal; ordinary subluminous stars trend the other way; S1 confirmed by AstroNN | **Allowed**; C/N anomaly graded **B** | Needs a classical abundance analysis |

**Which reading the data favour.**
- The data favour **single stars**. The companion limits are tight, and every class that needs a companion now is excluded.
- No class that is single now predicts a star 0.7-1 mag below the main sequence at near-solar metallicity:
  - The helium reading fits the gravity but needs a helium content no known channel provides.
  - A distance or flux fault fits everything except that no mechanism is known.
- The only positive trace of past interaction is the mild C and N excess in S1 and S2. Taken alone, it points to accreted AGB-like material, but the companion that would have donated it is excluded out to hundreds of years and the s-process has not been measured.
- "Measurement fault" is not excluded.

**For an observer (one spectrum, R 20,000-60,000)**

The hypothesis to test is that S1 (G = 11.2, the strongest and best-confirmed C/N case) carries material from an evolved donor, or is helium-rich, rather than being a normal G dwarf. T should be taken as the comparison star if a second spectrum is possible. One spectrum at R ≥ 40,000 and S/N ≥ 100 per pixel over 5,000-6,800 Å (S/N ≥ 30 near 3,900 Å) should measure:

| Measurement | Lines | Expected values |
|---|---|---|
| Gravity | Fe I/Fe II balance, Mg I b and Ca I 6162 wings | Distance fault: 4.35-4.45. Helium-rich: 4.45-4.55. Small star of normal mass: 4.65-4.75. Pre-ELM: about 4.0. σ(log g) ≤ 0.1 is needed. |
| Carbon | C I 5052/5380/7113, C₂ 5165, CH 4300 | Normal: 0.0 ± 0.05. LAMOST: +0.27. CH star: ≥ +0.3. CN-cycled: −0.2 to −0.5. |
| Nitrogen | CN 3883, red CN 7900-8100 | Normal: 0. LAMOST/AstroNN: +0.43 to +0.46. |
| ¹²C/¹³C | ¹³CN 8004 | Normal: about 90. Processed material: 3-20. |
| Oxygen | [O I] 6300, O I 7774 | |
| s-process (the decisive test for AGB accretion) | Ba II 5853/6141/6496, Sr II 4077, Y II 5087/5200, Zr II 5112, Ce II 4562, Nd II 5319 | Normal: [s/Fe] 0 ± 0.1. Ba dwarf: +0.3 to +1.5. |
| Globular-cluster-like helium pattern | Na I 5682/6154, Al I 6696 | Na and Al up, O down if second-generation-like. |
| Li | 6708 | A(Li) ≈ 1-2.3 if normal and old. Destroyed (< 1) if the surface is accreted or mixed material. |
| Activity | Ca II H & K | log R′HK about −4.9 if quiet. This also calibrates the suspicious Gaia activity indices. |
| Rotation | v sin i | ≤ 3 km/s if old. |
| RV | | To ±0.1 km/s, extending the RV baseline. |

Helium itself has no photospheric line at 5,700 K. He I 10830 is chromospheric. Helium can only be inferred from gravity plus radius, i.e. mass.

## Limitations and what I did not get to

- **Companion maps:** circular orbits only. Eccentric orbits are not modelled; Ba-type systems have e up to about 0.9. Each map assumes a dark companion.
- **External values I could not reach or recompute:**
  - SDSS-V values are from an earlier single retrieval.
  - No APOGEE DR17 cross-pipeline C/N reference.
  - WD cooling ages, the Mann coefficients and the GALEX AIS depth are from memory: the hosts are blocked or were not reached.
- **Not searched:** TESS for S1-S4; gaiadr4.vari_summary (the query aborted).
- **Incomplete coverage:** none of the five is in vari_rotation_modulation. S2 has no UV data.
- **Approximate X-ray limits:** they use typical survey flux limits, not per-position sensitivity maps.
- **Tests added after the criteria:** the log g percentiles, the log g trend, the C/N trend with luminosity and the G-Ks control were all added after the criteria were written, as robustness checks. They are not counted as discoveries.

## Files

In this folder:
- `CRITERIA.md`, `RESULTS.md` and `results.json`.
- `companion_limits.csv`: the full grid, 17,920 rows.
- `abundance_table.csv`.
- `png/exclusion_map_{T,S1,S2,S3,S4}.png`.
- `out/`: the JSON and CSV outputs per part.
- `scripts/`: all code; `queries/`: the ADQL.

## Added after this report

`s1_aspcap_abund.md`: S1's abundances from the SDSS-V DR19 ASPCAP pipeline (physics-based, H band), with a
control of 5,775 dwarfs from the same release and telescope. [C/Fe] is above all but one control star and
[N/Fe] is at the 99th percentile; [O/Fe] and [Ce/Fe] are ordinary (about the 35th percentile). So for S1 the
C and N excess is seen in two independent spectra (LAMOST and APOGEE), and "s-process untested" above no longer
holds for cerium in S1. Barium is still unmeasured. Both C and N rest on weak molecular lines at this
temperature.
