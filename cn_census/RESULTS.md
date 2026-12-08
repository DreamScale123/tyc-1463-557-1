# RESULTS — cnclass: is the under-luminous near-solar group a CN-strong class?

Agent cnclass. 8 Dec 2026, 08:45-11:15 UTC. Every number below comes from files in this directory. Rules were
written down before measurement in `GATE.md` and `CRITERIA.md`, and anything decided afterwards is marked **post hoc**.
Uncertainties are 95% Wilson binomial intervals unless stated otherwise.

## Prior work and what is new here

**Prior work in the project.**
- bluecheck found that S1 and 7 other too-faint stars are CN-strong.
- The lead's bluehand found that 21 of 37 further too-faint stars exceed +0.15 mag in CN, against 0 of 141 controls.

**Literature (G1 in `GATE.md`).** No published class combines all three properties:
1. about 1 mag below the near-solar main sequence;
2. [Fe/H] > -0.4;
3. strong CN with normal CH and normal Ba.

Here is why the nearest published classes do not fit:
- CN-strong or N-rich field stars are metal-poor giants (Martell & Grebel 2010; Tang+2019; Leitinger+2026).
- Ba dwarfs and CH subgiants sit on or above the main sequence and are Ba-strong (Escorza+2019).
- Dwarf carbon stars are metal-poor halo stars dominated by C2 and CH bands.
- Evolved CV donors (El-Badry+2021) are Na-rich, but they are P < 6 h binaries with large ellipsoidal variability.
- He-rich main sequences are known only in globular clusters.

**What is new here.**
1. **The CN measurement scaled up.**
   - My own blue-index pipeline covers every clean too-faint star: 44 stars at D >= 0.75 and 101 stars with a spectrum at 0.65-0.75.
   - It also covers 700 stars just above the gap, 2,500 matched normal stars and 6,000 further random normal stars (N2).
   - This gives a two-way table, an onset in D and a reverse-direction rate.
2. **Gaia DR4 parallaxes** (post hoc, from files already on disk). Most too-faint stars that are not CN-strong are DR4 binaries whose DR3 parallaxes were too large. With DR4 distances, nearly every remaining too-faint star is CN-strong.
3. **Independent confirmation that the CN excess means more nitrogen**, from LAMOST MRS CNN [N/Fe], APOGEE (S1) and GSP-Spec. The excess is not a LAMOST artefact: a same-plate control and repeat epochs rule that out.
4. **A full chemical profile** of the members, a test of whether they are metal-poor stars with misread [Fe/H], kinematics, binarity, and pre-registered scoring of six explanations, including how much helium the faintness would need.
5. **A residue list** checked against DR4 and against same-Teff neighbours. The clean residue is empty.
6. **The normal-luminosity CN-strong stars** (0.13%) compared with the class. Their chemistry differs (post hoc).

## Verdict in brief

**Q1. Distinct, natural, chemically peculiar class? Yes.**
- **Too-faint stars are mostly CN-strong.** At D >= 0.75 with DR3 parallaxes, 20 of 34 decidable stars are CN-strong (59%, 42-74%). With DR4 parallaxes (post hoc), 19 of 22 are (86%, 67-95%).
- **Normal-luminosity stars almost never are.**
  - In normal-luminosity stars the rate is 10 of 7,994 (0.13%, 0.07-0.23%; N plus the N2 extension).
  - None reaches CN +0.25 (0 of 7,994, at most 0.05%), whereas 23 of the 27 too-faint members do.
  - In absolute numbers, about 210 (114-385) mildly CN-strong stars are expected among the pool's 167k normal-luminosity dwarfs, against 27 too-faint members. So **a too-faint star is almost always CN-strong, but a CN-strong star is usually not too faint.**
  - The normal-luminosity CN-strong stars are a different chemistry, though (post hoc). They are milder (median +0.17 against +0.30 mag) and show:
    - no Na (Na D z -0.07 against +3.0, p = 0.001);
    - no Mg b excess (0.0 against +2.3, p = 0.003);
    - no carbon depletion: at the same CN level, CH is -0.03 against -2.4 sigma (p = 0.003).
- **The onset is a step.** It sits at D0 = 0.716 mag (68% bootstrap: 0.690-0.732), with a width under 0.02 mag.
- **The excess is real nitrogen, not a LAMOST artefact.** It is confirmed as nitrogen by MRS and APOGEE. It does not cluster by plate (same-plate controls: 1 of 348 CN-strong). It repeats between epochs (chi2 = 4.8 for 10 dof, with spans up to 10 yr).
- **"Natural" follows from the coupling.** The photometric deficit comes with a photospheric chemical signature (N, Na and Mg up, C down at a fixed CN level). Something that only blocks light in front of the star would not change the star's line spectrum.

**Q2. Which known class? None.**
- **Chemistry.**
  - Strong signals: N is high (CN 3883 +0.30 mag median; MRS [N/Fe] +0.35) and Na D is strong (+3.1 sigma).
  - Mg b is mildly strong (+2.5 sigma), and part of that is a gravity effect.
  - Normal: s-process (Ba, Sr) and Fe.
  - Carbon is normal on average (CH, C2, MRS [C/Fe] +0.02), but it ranges from depleted to enhanced and rises with the CN strength. S1 is the C-richest member.
- **Population.** Disc kinematics, and no sign of binarity.
- **Scoring.** Every pre-registered explanation fails at least one decisive test.
  - The chemistry looks like hydrogen-burning ashes (CN- and NeNa-processed material), like second-generation globular-cluster stars.
  - But helium cannot make a star 0.75-1.1 mag fainter. That would need Y = 0.55-0.65, against the most extreme known Y of about 0.40.
  - A stripped or merged star is not supported either: there are no binary signs, and CH is not weak in most members. Post hoc, though, carbon does look depleted at a fixed CN level.
- **Conclusion.** The group looks undescribed, and the cause of its faintness is not identified.

**Q3. Residue (too faint, secure, CN-normal).**
- Under the pre-registered rule, 4 F stars qualify.
- Three of them are DR4 orbital binaries whose DR4 offsets fall to D4 = 0.05-0.37: they are not too faint.
- **One survives DR4: Gaia DR3 673111951850020352** (G = 12.56, 451 pc, D = 0.774, D4 = 0.776, [Fe/H] -0.27, CN normal at -0.00 ± 0.02 against same-Teff neighbours).
  - **But its spectrum is not ordinary.** Its CH G band is weak by 0.11 mag (z = -7.2) against 116 neighbours at the same Teff. For comparison, 21 normal stars at 6330-6460 K show a scatter of only 0.011, and none goes below -0.022.
  - That makes it carbon-poor. CN-cycling turns C into N, which keeps the CN band (roughly C × N) near normal while CH drops. So this is most likely a CN-processed relative of the class, not a residue star (grade C, post hoc).
  - It also has a DR4 acceleration (binary) solution, and D is just 0.026 mag above the threshold.
- **No too-faint star with a secure distance, near-solar iron and an ordinary spectrum remains: the clean residue is empty.**

**The five lead stars.** T, S2, S3 and S4 have no blue LRS spectrum.
- **S1:** a member (CN +0.63 mag, z = 14.8; APOGEE [N/Fe] +0.83).
- **S2:** CN-strong-like by MRS [N/Fe] (+0.51, 4.3 sigma closer to the members).
- **T:** undetermined.
  - XP U-B is red like the members (+0.067; only 0.25% of normal stars reach it).
  - MRS [N/Fe] = +0.17 is in between the two groups: 16% of normal stars and 80% of members reach that value or more.
  - GSP-Spec gravity is normal.
- **S3, S4:** XP only, and the XP proxy fails the pre-registered 2-sigma separation rule.

**If T is not CN-strong, T is itself the best residue candidate.** A blue spectrum of T would decide it.

**The lead's two widefaint stars** (post hoc, requested by the lead) are in section 6b.
- 661531620508355712 has an ordinary metal-poor spectrum.
- 1921656402176704512 is CN-enhanced below the cut and CH-weak, and it is Na-rich: the class pattern in a milder form.

## 1. Data and method (short)
**Spectra.**
- LAMOST DR10 v2.0 LRS, fetched with 2 connections (`scripts/fetch.py`), with 0 failures:
  - 3,692 new spectra for the main samples;
  - 5,957 for N2;
  - 4 at the lead's request.
- Read under `python3 -I` (`scripts/cnmeas.py`).

**Indices** are -2.5 log(band/continuum):
- CN 3883 (3861-3884 / 3894-3910) and its band head 3872-3882 / 3885-3893.
- CN 4216 and its head; CH G band; Ca K; HK; Sr II 4077; Ba II 4554.
- C2 4668 and C2 5165; Mg b; Mg2; Na D; Fe5270; Fe5335; Halpha; Hbeta.

**Reference model** (`scripts/zmodel.py`):
- Each index is fitted on the 2,500 matched normal stars (N): cubic in Teff, quadratic in [Fe/H], their cross term, and 1/(S/N).
- N's own residuals are out-of-fold.
- The total sigma is sqrt(s0^2 + (k·err)^2), calibrated on N. For CN 3883, s0 = 0.028 mag and k = 1.05.

**Star-level definitions.**
- **CN-strong:** Delta >= +0.15 mag and z >= 3.
- **Decidable:** sigma <= 0.05.
- **CN-normal:** Delta < 0.05 and sigma < 0.05.
- D = M_G minus the ridge at the star's BP-RP and [Fe/H] (from gravcensus), taken as the median over the star's clean rows.

**Gate (`GATE.md`): PASS.**
- S1: z = 14.8.
- 6 of 7 bluecheck E1 stars at >= 3 sigma (the 7th reaches +0.31 mag but z = 2.4).
- 0 of 500 normal stars at >= 3 sigma.

## 2. Stage 1 — the two-way table (`twoway.csv`, `out/stage1.json`)
DR3 parallaxes; only stars inside the model's range (in support).

| D bin (mag) | CN-strong / decidable | fraction | 95% Wilson | median CN Delta | CN-normal |
|---|---|---|---|---|---|
| \|D\| < 0.3 (N) | 2 / 2225 | 0.09% | 0.02-0.33% | +0.000 | 2085 |
| 0.45-0.55 | 1 / 268 | 0.4% | 0.07-2.1% | -0.021 | 261 |
| 0.55-0.65 | 0 / 394 | 0% | 0-0.97% | -0.030 | 391 |
| 0.65-0.70 | 3 / 65 | 4.6% | 1.6-12.7% | -0.028 | 60 |
| 0.70-0.75 | 2 / 8 | 25% | 7-59% | +0.060 | 4 |
| 0.75-0.85 | 9 / 13 | 69% | 42-87% | +0.287 | 0 |
| 0.85-1.00 | 6 / 13 | 46% | 23-71% | +0.109 | 1 |
| 1.00-3.00 | 5 / 8 | 62.5% | 31-86% | +0.267 | 1 |

**Onset.** A logistic fit to 2,994 decidable stars gives:
- floor f0 = 0.10% (0.03-0.17%);
- plateau f1 = 0.58 (0.47-0.69);
- D0 = 0.716 (0.690-0.732);
- width w = 0.017 mag (0.005-0.019).

The intervals are 68% bootstrap intervals. The rise is a step at about 0.72 mag. The pre-registered "sharp onset" rule asks for a jump from <= 5% to >= 30% between two adjacent bins whose intervals exclude each other. It is formally **not met**, only because the 0.70-0.75 bin holds just 8 stars (25%, 7-59%). Comparing 0.65-0.70 (4.6%) with 0.75-0.85 (69%) does satisfy it.

**Gaia DR4 re-binning (post hoc; `scripts/stage1_dr4b.py`, `out/stage1_dr4b.json`).**
- I recomputed the offset with DR4 parallaxes: D4 = D + 5 log10(plx_DR4/plx_DR3), using the NSS parallax for DR4 binary solutions.
- Of the 16 decidable non-member F stars:
  - 10 are DR4 NSS binaries (8 orbits, 2 accelerations);
  - their median offset change is -0.46 mag;
  - only 3 of the 16 stay at D4 >= 0.75.
- The members barely move:
  - 24 of 27 have all-source (single-star) DR4 astrometry, 2 have accelerations and 1 has no DR4 row;
  - the median offset change is -0.03 mag;
  - 23 of 26 stay at D4 >= 0.75.

| D4 bin (decidable F+A stars with DR4) | CN-strong | fraction |
|---|---|---|
| < 0.65 | 3 / 70 | 4% (1.5-12%) |
| 0.65-0.75 | 4 / 10 | 40% (17-69%) |
| >= 0.75 | **19 / 22** | **86% (67-95%)** |

The 3 non-CN-strong stars at D4 >= 0.75:
- 658298094249747968 (CN +0.096, z = 3.3);
- 1424686938946762624 (CN +0.070; LAMOST logg 3.84, Mg b -5.4 sigma, an odd star);
- 673111951850020352 (CN +0.023; the residue star).

**The plateau below 100% seen with DR3 parallaxes is mostly binaries whose DR3 parallaxes were too large.** It is not evidence for a CN-normal under-luminous population.

Going the other way, no star with a DR4 parallax on disk becomes too faint under DR4:
- B: 84 such stars;
- Cc: 30;
- N: 46.

None of them reaches D4 >= 0.65.

**Reverse direction.**
- In N, 2 of 2,225 decidable stars are CN-strong:
  - 830037824780918400: Delta +0.177, z = 6.3, CN 4216 z = 3.8, [Fe/H] -0.35, D = -0.18;
  - 3080516472168659584: Delta +0.169, z = 3.5, S/N 34.
- Both have normal CH, Ba, Sr, C2 and Na. They are mild versions of the member chemistry, not a different kind of star.
- Another 12 N stars reach z >= 3 with Delta < 0.15.
- **No N star reaches Delta >= +0.25** (0 of 2,225; 23 of the 27 F members do).

**N2 extension** (`scripts/select_n2.py`, `scripts/stage1_n2.py`, `out/stage1_n2.json`; rules in `CRITERIA.md`, 09:56 UTC).
- **Why it was run (post hoc).** With N alone, the normal-luminosity CN-strong rate could not say whether strong CN implies faintness.
- **Sample.** 6,000 random clean normal-luminosity stars (S/N_g >= 40, inside the model range), measured against the frozen N model. 5,769 are decidable.
- **N2 result:** 8 CN-strong (0.14%, 0.07-0.27%), consistent with N.
- **Combined N + N2:** 10 of 7,994 (0.125%, 0.068-0.230%). Delta >= +0.25: **0 of 7,994** (95% upper bound 0.048%).
- **Scaled to the 167k clean normal-luminosity stars in the pool:**
  - CN-strong at normal luminosity: 209 (114-385) stars;
  - Delta >= 0.25 at normal luminosity: < 80 stars;
  - for comparison, 27 too-faint members, 23 of them with Delta >= 0.25.
- **Pre-registered interpretation.** The upper bound (80) is not below 23. So "CN-strong stars at normal luminosity may be as numerous as the under-luminous ones" holds for Delta >= 0.25. For Delta >= 0.15 they are clearly more numerous, by about 8 to 1.

**The normal-luminosity CN-strong stars are not the same chemistry (post hoc; `scripts/compare_normal_strong.py`, `out/normal_strong.json`).** I compared the 10 normal-luminosity CN-strong stars (Delta +0.15 to +0.25) with the 34 members. Members restricted to the same CN range number 6, and their medians are in brackets.

| index | normal-luminosity CN-strong | members (same-CN members) | p (all; same CN) |
|---|---|---|---|
| CN 3883 Delta | +0.17 | +0.30 (+0.23) | <1e-4; 0.18 |
| CN 4216 z | +2.5 | +9.0 (+4.4) | 5e-4; 0.26 |
| CH z | -0.03 | -0.62 (**-2.4**) | 0.64; **0.003** |
| Na D z | **-0.07** (1 of 10 >= 3) | **+3.0** (17 of 34 >= 3) (+2.4) | **9e-4**; 0.09 |
| Mg b z | 0.0 | +2.3 (+3.3) | 0.003; **5e-4** |
| Fe5270 z | -0.3 | +0.2 | 0.03; 0.04 |

At normal luminosity, a CN excess comes without Na, without Mg and without carbon depletion. In the too-faint stars it comes with all three. **The too-faint group is not just the faint tail of the normal-luminosity CN-strong dwarfs: it has its own chemistry.** This finding is post hoc, and the normal-luminosity group has only n = 10.

**Unclean too-faint stars U** (`out/stage1_u.json`). 146 of the 150 random unclean stars (S/N > 50, D >= 0.75) are decidable.
- Only **2 of 146 are CN-strong (1.4%, 0.4-4.9%)**, against 59-86% among clean too-faint stars.
- They fail mostly on astrometry or blending:

| failed rule | decidable U stars failing it |
|---|---|
| RUWE >= 1.2 | 132 |
| parallax/error < 20 | 126 |
| \|C*\| >= 3 sigma | 120 |
| ipd > 2 | 111 |
| \|dT_colour\| >= 150 K | 74 |

- Both CN-strong U stars fail the dT_colour rule.
- **The unclean too-faint stars are a different population: bad distances or blends, not the CN class.**

## 3. Stage 2 — what the members are (`members.csv`, `out/stage2.json`, `out/stage2_compare.csv`)
- **Membership.** 27 members in F (CN-strong at D >= 0.75) plus 7 edge members in A (0.65-0.75 bin).
- **Medians are z against the N model.** Comparisons are members against the 16 decidable CN-normal or intermediate F non-members, and against N. They use Mann-Whitney tests, with p < 0.01 counted as a difference.

| quantity | members (n = 27) | F non-members (16) | N | note |
|---|---|---|---|---|
| CN 3883 Delta (mag) | +0.30 (5-95%: 0.23-0.51) | — | 0 | 23 of 27 >= +0.25 |
| CN 3883 z | 8.5 | 2.2 | 0.0 | |
| CN 3883 band head z | 6.9 (25 of 27 >= 3) | 1.7 | 0.0 | sharp head, so a real band |
| CN 4216 z | 8.1 (25 of 27 >= 3) | 0.6 | 0.0 | second CN system |
| CH 4300 z | -0.6 (7 at <= -3, 3 at >= +3) | 0.0 | -0.1 | C normal on average |
| C2 4668 / 5165 z | -0.04 / -0.04 | | | no carbon-star bands |
| Ba II 4554 z | +0.30 (2 at >= 3) | +0.60 | 0.0 | no s-process |
| Sr II 4077 z | -0.31 (0 at >= 3) | +0.45 | 0.0 | no s-process |
| Na D z | **+3.06** (14 at >= 3) | +0.74 | -0.09 | p = 3e-5 against non-members, 3e-16 against N |
| Mg b z | **+2.54** (9 at >= 3) | +0.15 | -0.04 | p = 0.003 against non-members |
| Fe5270 / Fe5335 z | +0.36 / +0.37 | +0.26 / -0.15 | 0.0 | iron normal |
| HK / Ca K z | -0.85 / -0.64 | -0.89 / -0.83 | | |
| Hbeta z | -0.94 | +0.06 | 0.0 | |
| LAMOST [Fe/H] | -0.04 | -0.24 | -0.18 | p = 0.003 against N |
| LAMOST logg | 4.46 | 4.31 | 4.26 | p = 0.001 against non-members, 5e-13 against N |
| Teff (K) | 5874 | 5816 | 5888 | matched |
| RUWE (DR3) | 1.019 | 1.085 | 1.005 | non-members are higher (binaries) |
| DR3 to DR4 parallax change (sigma) | -1.1 | -4.9 | -1.5 | p = 1e-4 against non-members |
| Toomre speed (km/s) | 36 | 34 | 48 | 20 thin and 7 thick disc; N is 80% thin |

**Gravity check (post hoc).**
- In N, the Na D, Mg b and Hbeta residuals change with LAMOST logg by +1.7, +4.4 and -3.8 sigma per dex.
- The members' 0.19 dex higher logg therefore explains:
  - 0.3 of the 3.1 sigma Na excess;
  - 0.85 of the 2.5 sigma Mg b excess;
  - 0.7 of the -0.9 sigma Hbeta deficit.
- A truly 1-mag-fainter star of the same Teff and mass would be about 0.4 dex denser. That would account for most of the Mg b and Hbeta signal, but still only about 0.7 sigma of Na.
- **The Na enhancement is intrinsic; the Mg b excess is plausibly gravity.**

**Is the faintness physical? (post hoc)**
- LAMOST logg is measured from the spectrum, independently of the parallax. It is higher for members (+0.19 dex against N) and rises with D4 within the members (Spearman rho = +0.38, p = 0.04).
- That is the direction of genuinely smaller, denser stars, and the opposite of how strong CN would bias a pipeline (CN-strong spectra look giant-like, i.e. lower logg). GSP-Spec, whose RVS window holds CN lines, does give lower logg for 4 of 6 members.
- Caveats:
  - Mg b drives gravity in pipelines, so part of the LAMOST logg rise may be the Mg b excess itself.
  - +0.19 dex is about half of the +0.4 dex that a 1-mag-fainter star of the same mass would need.
- **CN strength does not scale with the offset within the members** (CN Delta against D4: rho = +0.26, p = 0.16). The relation is a step, not a ramp. Over all 102 decidable F+A stars the correlation is rho = +0.45, carried by the step.

**Kinematics in more detail (post hoc).**
- U, V, W from LAMOST RV, Gaia DR3 proper motions and 1/parallax.
- Members have a smaller vertical velocity dispersion than N: sd(W) = 17 against 23 km/s (KS p = 0.004). U differs mildly (KS p = 0.02); V does not (p = 0.98).
- Together with their 0.14 dex higher [Fe/H], this hints that the members are a kinematically cooler, possibly younger, thin-disc group. This is weak (3 components tested, n = 34).
- **No moving group.** The closest velocity pair (2.6 km/s) is not unusual for 34 random N stars (5th percentile 2.8 km/s), and its two stars are 160 degrees apart on the sky.
- The Fe5270/Fe5335 residuals (+0.36 and +0.37 sigma, about +0.04 dex) show that LAMOST [Fe/H] is not inflated for members. So the [Fe/H] used for the ridge cannot be the source of their D.

**Binarity.**
- No member has an LAMOST RV spread > 15 km/s. The 7 members with 2-5 epochs, spanning up to 10 yr, are constant.
- Gaia DR3: 0 of 5 members with rv_chisq have p < 0.01 (N: 2.8%). The median Gaia RV error is 2.5 km/s, like N's 2.3.
- No DR3 NSS solutions. In DR4, 24 of 27 are single-star astrometry and 2 are accelerations (a long-period companion is possible).
- **No close-binary signature.**

**Metal-poor misread test.** I put 200 genuinely metal-poor stars (-0.8 to -0.45) through the N model with their [Fe/H] raised by 0.5 dex. This shows what a 0.5 dex misread looks like:

| index | 0.5 dex misread | members |
|---|---|---|
| Fe5270 | -4.8 sigma | +0.36 ± 0.20 |
| Fe5335 | -4.1 sigma | +0.37 ± 0.15 |
| Mg b | -2.3 sigma | +2.5 |
| CH | -3.0 sigma | -0.6 |

**Members are not metal-poor stars with an inflated [Fe/H].**

**Instrument check (plate control; `out/plate_check.json`).**
- 588 same-plate, same-spectrograph, same-night normal stars around 55 of 56 F spectra, measured with the same pipeline.
- Around member spectra (348 controls): median CN residual +0.003, and 1 of 348 CN-strong (0.3%).
- The members' excess does not track their plate's control median (Spearman rho = -0.09, p = 0.64).
- At most 2 members share a plate.
- Repeat spectra of the 7 multi-epoch members agree (chi2 = 4.8 for 10 dof).

**Independent instruments.**
- LAMOST MRS CNN [N/Fe] (a different spectrograph and resolution): members +0.35 (n = 5; 16-84%: +0.24 to +0.44). CN-normal F/A stars: -0.02 (n = 28). N: +0.07 (n = 291).
- APOGEE: S1 [N/Fe] = +0.83.
- GSP-Spec [N/Fe]: +0.79 and +0.31 for the 2 members that have it.

**Carbon varies within the class (post hoc).**
- Among the 34 members (F + A), the CN excess rises with the CH residual: Spearman rho = +0.68, p < 0.001. The general CN-CH correlation in N is only +0.25.
- CH runs from -9 sigma (651313309195592704, CN +0.17) to +8.5 sigma (S1, CN +0.63). S1 also has C2 4668 at +10.8 sigma, but Ba at +0.2 and Sr at -0.7.
- The CN band scales roughly with C × N. So N is raised in every member, while carbon differs:
  - the weakest-CN members have lost carbon (CN-cycled material);
  - the strongest (S1, 3687917653471188096, 1192350133317162880) have extra carbon too.
- **S1 is an extreme member: rich in C and N, normal in s-process elements.**

**UV and IR (post hoc model; `scripts/uvir.py`, `out/uvir.json`).** GALEX GUVcat AIS and AllWISE, via the VizieR Harvard mirror. Residuals are taken at fixed BP-RP and [Fe/H], fitted on CN-normal N stars.
- **NUV - G:** members -0.024 median (n = 16; mean -0.04 ± 0.03), against an N scatter of 0.11; p = 0.19. No member has an NUV excess beyond 3 sd. **No ultraviolet excess, so no sign of a hot white-dwarf companion or strong chromospheric activity.**
- **G - W1:** members -0.008 ± 0.004 (n = 33; p = 0.009 against N, not significant once 3 tests are counted). This is a 0.6 sd blueward offset, as expected if CN absorption reddens BP-RP by about 0.005 mag. That would make D *smaller* by about 0.03 mag, not larger.
- **W1 - W2:** members -0.002 ± 0.003; p = 0.31. **No infrared excess, so no dust and no cool companion.**
- **The five:** NUV - G is -0.05 for T, +0.06 for S1 and +0.48 for S3 (S3's [Fe/H] comes from GALEX, so its value is circular). G - W1 and W1 - W2 are within ±0.04 for all five.

## 4. Stage 3 — hypotheses (predictions in `CRITERIA.md`, written before Stage 2)

**Helium needed.** I used the homology relation of Portinari, Casagrande & Flynn (2010, eq. 1) at fixed Teff. It gives about 0.24 mag fainter per +0.1 in Y.

| offset | Y needed |
|---|---|
| 0.75 mag | 0.55 |
| 1.0 mag | 0.62 |
| 1.1 mag | 0.65 |

The most He-rich populations known (omega Cen, NGC 2808) reach Y of about 0.40. **This is unphysical as the whole explanation.** Surface pollution alone, being diluted, changes no luminosity.

| hypothesis | decisive test (pre-registered) | result | score |
|---|---|---|---|
| (a) Ba / CH dwarf | Ba and Sr normal and CH normal in most | Ba +0.3, Sr -0.3, CH -0.6 sigma (2, 0 and 3 of 27 at >= 3) | **fails** |
| (b) dwarf carbon star | C2 and CH normal | C2 -0.04 / -0.04, CH -0.6; near-solar, disc | **fails** |
| (c) He- and N-rich (H-burning ashes) | Na normal and CH raised; or Y unphysical | Na +3.1 sigma, CH not raised; **but Y = 0.55-0.65 needed**; Mg not low | **fails** (chemistry partly fits) |
| (d) stripped star or merger product | no close-binary signs and CH not weak | no RV variation, no NSS orbits, DR4 single-star astrometry for 24/27; CH median -0.6 sigma (weak in only 7/27) | **fails** (N and Na up and higher logg fit; a long-ago merger with no companion left is not excluded by these tests) |
| (e) metal-poor star misread | Fe and Mg indices normal | Fe +0.36 / +0.37, Mg b +2.5 | **fails** |
| (f) LAMOST instrumental | sharp heads, repeat epochs agree, no plate clustering | all three hold, and MRS and APOGEE confirm N | **fails** |
| (g) none of these | | | **adopted** |

**Carbon budget (post hoc remark).** For the typical member, [N/Fe] = +0.35 needs about 30% of the star's carbon converted to nitrogen, giving [C/Fe] of about -0.15. That is within the CH and MRS [C/Fe] scatter. S1 is different. APOGEE [N/Fe] = +0.83 means 1.45 times the star's total carbon has gone into nitrogen. Yet S1's carbon is *raised*, not lowered:
- CH +8.5 sigma;
- C2 4668 +10.8 sigma;
- MRS [C/Fe] +0.25.

**For S1, both C and N must have been added from outside, in material that is poor in s-process elements.** A massive (hot-bottom-burning) AGB donor would fit that, but it would leave a massive white dwarf. S1 shows no UV excess, no RV variation and single-star DR4 astrometry, so only a very wide or lost companion would be allowed.

## 5. Stage 4 — the five lead stars (`out/stage4.json`, `out/p1_xp_resid.csv`)
- **P1, Gaia XP U-B at fixed BP-RP and [Fe/H]** (fitted on 396 CN-normal N stars).
  - Members +0.049 ± 0.034; N -0.002 ± 0.026.
  - The separation is 1.65 pooled sd (leave-one-out accuracy 0.88). This is below the pre-registered 2-sigma rule, so P1 is formally **undetermined** for every star.
  - Values for the five:

    | star | U-B |
    |---|---|
    | T | +0.067 ± 0.018 |
    | S1 | +0.095 |
    | S2 | +0.111 |
    | S3 | +0.088 (+0.20 if [Fe/H] = -0.16) |
    | S4 | +0.091 to +0.122 |

  - All five sit above the N 99.5th percentile (+0.054). T is matched or exceeded by only 1 of 396 N stars, and by 30% of members.
  - Post hoc member/N likelihood ratios: T 8, S1 132, S2 173, S3 38, S4 76.
  - The reddening-free Q residual gives a separation of 1.78. It shows the same ordering but is weaker for T (+0.034 to +0.055) and S4 (-0.003 to +0.035).
- **P2, GSP-Spec.**
  - [N/Fe] exists for none of the five. GSP-Spec gravity comes out low for members: logg_GSP - logg_LAMOST < -0.5 in 4 of 6 members, against 10 of 212 CN-normal N stars (Fisher p = 1.5e-4; post hoc and small).
  - S1 (3.14) and S2 (2.43) are low like the members. T (4.52) and S3 (4.29) are normal. S4 has no GSP-Spec values.
- **P3, LAMOST MRS CNN [N/Fe].**
  - Members +0.335 ± 0.120 (n = 5); N +0.077 ± 0.099 (n = 291). The separation is 2.34 pooled sd, which passes the rule, but with only 5 members.
  - Each star is judged by its own error, taken as S1's epoch scatter of 0.06 dex:
    - **S2 +0.51: CN-strong-like** (4.3 sigma closer to the members);
    - **S1 +0.43: CN-strong-like** (the check works);
    - **T +0.17: undetermined** (1.2 sigma closer to N). 15.5% of N reach +0.17, and 4 of 5 members do; the weakest member, at +0.16, has CN Delta = +0.40.
- **APOGEE:** S1 [N/Fe] = +0.83. T and S2 are not in APOGEE.
- **Gaia DR4:** all five have single-star (all-source) astrometry. Their offsets change by only -0.013 to -0.061 mag, so they stay under-luminous.

| star | in the class? | basis |
|---|---|---|
| S1 | **member** | LRS CN +0.63 mag; APOGEE and MRS N-rich |
| S2 | **probable member** | MRS [N/Fe] +0.51 (passes the rule); XP and GSP-Spec member-like |
| S3 | suggestive | XP only (fails the rule); [Fe/H] uncertain |
| S4 | suggestive | XP only (fails the rule); [Fe/H] uncertain |
| T | **undetermined** | XP member-like (LR 8, fails the rule); MRS in between; GSP-Spec normal |

## 6. Residue (`residue.csv`; DR4 columns post hoc, `scripts/residue_dr4.py`)
The pre-registered rule: F star (clean, near-solar, D >= 0.75), CN Delta < 0.05 with sigma < 0.05. 4 stars qualify.

| Gaia DR3 | G | D (DR3) | DR4 astrometry | D4 | CN Delta ± sigma | grade |
|---|---|---|---|---|---|---|
| 665365239597582080 | 15.36 | 0.875 | NSS orbit | 0.107 | +0.022 ± 0.031 | X (not too faint) |
| 1459709167430394240 | 14.70 | 1.121 | NSS orbit | 0.051 | +0.023 ± 0.034 | X |
| 3966264313442458112 | 13.79 | 1.339 | NSS orbit | 0.372 | -0.094 ± 0.042 | X |
| **673111951850020352** | 12.56 | 0.774 | NSS acceleration (plx 2.2197 ± 0.009 against DR3 2.2177) | **0.776** | +0.023 ± 0.028 (neighbours: -0.004 ± 0.022) | **C** (peculiar: weak CH) |

**About 673111951850020352:**
- Distance 451 pc; parallax/error 104; RUWE 1.08; ipd 0.
- [Fe/H] -0.27, with -0.29 to -0.25 over 3 LAMOST rows; Fe indices normal (+0.33 and +0.26 sigma).
- RVs: LAMOST catalogue -7, +3 and +3 km/s (±4); Gaia DR3 8.9 ± 2.2; DR4 11.9 ± 0.9. A slow drift fits the acceleration solution.
- Thin disc.

**The pre-registered rule passes it** (CN-normal). The pre-registered residue check also says "any |z| >= 3 index", and it fails that:
- **CH 4300 is weak by -0.113 mag (z = -7.2)** against 116 normal stars within ±120 K and ±0.15 dex (post hoc neighbour method, `scripts/lead_stars.py`). The N-model value was z = -8.7.
- I first put this down to extrapolation, since Teff = 6393 K is beyond the model range. A post hoc test rules that out: 21 normal reference stars at 6330-6460 K, put through the same leave-one-out comparison, have a CH residual scatter of 0.011 mag and none below -0.022.
- **The G band is therefore genuinely weak: the star is carbon-poor.** Converting C to N leaves the CN band (roughly C × N) near normal while CH falls. This is how the weakest-CN members look too (for example 651313309195592704: CN +0.17, CH -9 sigma).
- So this star is more likely a CN-processed relative of the class whose CN index happens not to rise at 6400 K than an ordinary star that is missing light. It also has a DR4 acceleration solution, and D is only 0.026 mag above the threshold.
- **Grade C (post hoc): not a clean residue.**

**Residue verdict: 0 stars with a secure distance, near-solar iron and an ordinary spectrum.**
- The 3 DR3 residue stars that DR4 shows to be binaries are not too faint.
- The fourth has a peculiar (carbon-poor) spectrum.
- Not residue by rule, but not members either: two intermediate stars.
  - **658298094249747968** (CN +0.10, z = 3.3; D4 0.80) also has CN 4216 +3.4 sigma, **CH -8.3 sigma**, Na +1.9 and Mg b +2.7. That is the member pattern.
  - **1424686938946762624** (CN +0.07; D4 0.86; logg 3.84) has CN 4216 +4.8 sigma but Mg b -5.4 sigma. It is odd in other ways.
- **All 22 decidable stars that stay at D4 >= 0.75 show the class's CN-processed chemistry, apart from the odd 1424686938946762624, which still has strong CN 4216.** The 22 are 19 CN-strong, 2 CN-enhanced with weak CH (the two above) and 1 CH-weak with normal CN (673111951850020352). Like the grade-C call, this count is post hoc.
- T remains the open case (section 5).

## 6b. Lead's widefaint stars (post hoc, requested by the lead; `scripts/lead_stars.py`, `out/lead_stars.json`)
Method (written in `CRITERIA.md` before measuring): compare with neighbouring normal-luminosity stars (N, N2, MP) within ±120 K and ±0.15 dex of the assumed parameters. Delta is the star minus the neighbours' median; sigma combines the neighbours' robust scatter with the star's error. The local-linear neighbour fit agrees within 0.02 mag in every case.

| star (spectra, S/N) | assumed Teff / [Fe/H] (neighbours) | CN 3883 Delta (z) | CH 4300 Delta (z) | other (z) | verdict |
|---|---|---|---|---|---|
| 661531620508355712 (3: 523212090, 733812090, 980008237; S/N 37-50) | LAMOST 5788 / -0.65 (65 MP stars) | +0.027 ± 0.031 (+0.9) | +0.009 ± 0.017 (+0.5) | CN4216 -0.6, Na D +0.2, Mg b -0.5, Fe5270 +0.8, Fe5335 +0.3 | **CN-normal; an ordinary metal-poor spectrum** |
| 1921656402176704512 (1: 270910180; S/N 77) | LAMOST 6364 / -0.23 (189: 143 N2, 46 N) | +0.099 ± 0.026 (+3.8) | **-0.092 ± 0.016 (-5.6)** | CN4216 +1.2, **Na D +4.2**, Mg b +2.8, Fe -0.3/-1.1 | not CN-strong (below +0.15); CN-enhanced, CH-weak, Na-rich |
| same star | colour Teff 5942 / -0.23 (1,503 N, N2) | +0.033 ± 0.038 (+0.9) | **-0.170 ± 0.022 (-7.7)** | CN4216 +3.4, Na D +2.5, Mg b -0.9, Fe -2.0/-2.3 | not CN-strong; CH very weak |

**About 661531620508355712.**
- Its three spectra agree (CN 0.010-0.014; CH 0.232-0.249). Its Fe and Mg indices match metal-poor neighbours, so the LAMOST [Fe/H] of about -0.65 is supported by the spectrum.
- It is outside this study's near-solar sample. Its D, computed at the LAMOST [Fe/H], is 0.73-0.79 (bluecheck pool rows), and parallax/error is 15.6, below the clean cut.
- **Nothing in the blue spectrum is peculiar.**
- RVs are 36.3, 33.9 and 29.9 km/s, which is constant within LAMOST errors.

**About 1921656402176704512.**
- Whichever Teff is assumed, the G band is far too weak (-0.09 to -0.17 mag, z -5.6 to -7.7). At the LAMOST Teff, CN is mildly raised (+0.10, z = 3.8) and Na D is strong (+4.2 sigma). This is the member pattern (N up, C down, Na up) in a milder form.
- A weak G band also makes a spectrum look hotter, which may be why the LAMOST Teff is 420 K above the colour Teff.
- I would class it as a CN-processed relative of the group, not as an ordinary too-faint star. It is not CN-strong under the Stage 1 rule, however.
- It shares the very weak CH of the one residue star above, and both are about 6400 K by LAMOST.

## 7. What is weak
- **Onset rule.** The pre-registered adjacent-bin onset rule is formally unmet, because the 0.70-0.75 bin has 8 stars. The step is shown by the logistic fit and the non-adjacent bins.
- **DR4 result is post hoc.** The DR4 analysis that turns 59% into 86% was decided after seeing the data. It also relies on gravcensus files; DR4 covers 46 of the N stars, 1 of them an NSS binary. I did not check DR4 for normal stars generally.
- **Too few members in the cross-checks.** MRS [N/Fe] has 5 members; GSP-Spec has 6 members with parameters and 2 with [N/Fe]. The P3 separation of 2.34 rests on n = 5.
- **XP proxy fails its own rule.** The XP proxy fails the pre-registered rule (1.65 < 2), so S3, S4 and T remain formally undetermined. The likelihood ratios are post hoc.
- **Na and Mg.** These are line-strength indices, not abundances. Mg b is plausibly gravity.
- **Kinematics.** RV-based kinematics use LAMOST LRS velocities (about 5 km/s).
- **Model range.** Stars outside the model range are excluded from the fractions. The residue star is one of them.
- **Helium estimate.** It uses homology scaling at fixed Teff, not stellar models. The conclusion (Y >> 0.4) is robust to a factor of about 1.5 in the scaling.
- **Cause of faintness.** Nothing here explains why the members are under-luminous. A long-ago merger with no surviving companion is not excluded by any test I ran.
- **Post hoc chemistry results.** The normal-luminosity CN-strong comparison rests on 10 stars and was decided after seeing interim N2 numbers. So were the carbon findings: the weak CH of 673111951850020352 and 1921656402176704512, and the CN-CH correlation among members. The CH-weak calls are robust as measurements (7-8 sigma, checked against 21 same-Teff normal stars). Reading them as CN-processing is interpretation.
- **Normal-luminosity CN-strong pool.** The pool scaling (about 210 such stars) assumes that the S/N >= 40 N2 sample represents the whole 167k pool.
- **UV/IR.** The UV/IR residual model was chosen post hoc. GALEX NUV covers only 16 members.
- **Single-epoch stars.** The lead's star 1921656402176704512 and the residue star each have one blue spectrum in my set.

## Files
All paths are under `./`.
- **Rules:** `GATE.md`, `CRITERIA.md`.
- **Deliverables:** `results.json`, `twoway.csv`, `members.csv`, `residue.csv`, `figs/cn_vs_D.png`.
- **Scripts:** `scripts/`, run in this order:
  1. `select`, `fetch`, `measure_list`;
  2. `stage1`, `stage1_u`, `stage2`, `plate_check`, `stage1_dr4`, `stage1_dr4b`;
  3. `fetch_viz`, `stage4`, `fetch_viz2`, `uvir`, `augment_members`;
  4. `select_n2`, `stage1_n2`, `compare_normal_strong`;
  5. `lead_stars`, `residue_dr4`, `figure`, `compile_results`.
- **Intermediate outputs:** `out/`.
