# TYC 1463-557-1 and four similar stars

> **Status, 8 December 2026, second revision.** New today: a census of the CN band at 3883 Å in LAMOST
> low-resolution spectra (`cn_census/`), a second count made blind to the first (`cn_blind/`) and a check of one
> member in an SDSS spectrum (`cn_sdss/`). Near-solar-metallicity dwarfs that lie 0.75 mag or more below the main
> sequence are CN-strong far more often than dwarfs of normal luminosity (see "A shared chemical signature").
> TYC 1463-557-1 has no blue spectrum, so whether it shares the signature is not known. Earlier the note went
> through two rounds of independent re-checks, each derived blind and compared with it afterwards (`recheck/`,
> and "What the re-checks changed" below). Where a re-check disagreed with the first pass, the more cautious
> value is used here and in the note. Nothing here has been peer reviewed.

Queries, code and tables behind a one-page note that asks for two high-resolution optical spectra
(`note/TYC-1463-557-1-note.pdf`).

## The observation

TYC 1463-557-1 (Gaia DR3 1247688175582546688) is a Sun-like star, 99 pc away, that sits 0.9 mag below
the single-star main sequence for its colour (1.1 mag below the median star of that colour, which is pulled
bright by binaries and evolved stars). One LAMOST medium-resolution spectrum, Gaia's RVS and its ultraviolet
flux put its metallicity near [M/H] = −0.3, where a subdwarf this faint would need [M/H] ≲ −1.

A count over 131,839 clean Sun-like stars within 300 pc in Gaia (tangential speed below 60 km/s) finds 38
that are at least 0.8 mag below the median line. Nine of them are not metal-poor in Gaia RVS and keep their
parallax in DR4. Four of the nine are 1.6–2.2 times too bright in GALEX NUV for that metallicity, so they
are probably metal-poor after all. Five remain, about 1 in 26,000. `five_stars.csv` lists them.

Unless the survey metallicities are wrong, three readings are left. These may be compact stars of normal
mass (R ≈ 0.65–0.7 R☉ at 5,700 K, log g ≈ 4.7–4.8), which no single-star model of this metallicity produces.
They may be compact stars of low mass, as a helium-rich star would be (about 0.5 M☉, log g ≈ 4.45–4.55), which
needs as much helium as the most helium-rich globular-cluster stars have, or more, at ten times their
metallicity. Or they are normal-size stars with about half their light
missing at every wavelength from 0.5 to 4.6 µm and not re-emitted, or with a distance error not yet found
(log g ≈ 4.45). A spectrum at R ≳ 40,000 and S/N ≳ 100 tests the gravity, the metallicity, and whether the
surface carries processed material (C, N, Na, Ba, Li). Gravity gives mass over radius squared, so it tests the
first reading against the other two; it cannot separate the second from the third, which differ in mass and
mean density. No such spectrum exists in the ESO, Keck, CADC or GALAH
archives.

The likeliest outcome is ordinary: a measurement fault not yet caught, or a rare kind of small star. The
survey gravities that exist do not decide it (see "Gravity" below).

The test is the one proposed by Zackrisson, Korn, Wehrhahn & Reiter (2018, ApJ 862, 21): compare the
distance from parallax with the distance implied by the spectrum. Their candidate, TYC 6111-1162-1, turned
out to be a spectroscopic binary whose orbit had spoiled the Gaia DR1 parallax. That failure mode is the
first thing checked here (see "Distance" below).

The claim is only that the five stars are unexplained by the checks listed.

## A shared chemical signature (added 8 December)

The stars of this kind that have blue spectra share a strong CN band.

- **First census (`cn_census/`).** In LAMOST DR10 low-resolution spectra, among dwarfs with [Fe/H] > −0.4 that
  lie 0.75 mag or more below a metallicity-dependent main sequence on Gaia DR4 parallaxes, 19 of 22 are
  CN-strong at 3883 Å. Among 7,994 dwarfs of normal luminosity it is 10. The 27 members (`cn_census/members.csv`,
  with 7 edge cases at 0.65–0.75 mag) also show the CN band at 4216 Å, stronger Na D (3σ as a group), a normal
  G band (CH), and normal iron, barium and strontium features. Five with LAMOST medium-resolution spectra read
  [N/Fe] ≈ +0.3 (controls +0.08). They show no radial-velocity variation, and 24 have single-star DR4
  astrometry. Of 16 CN-normal stars that looked this faint on DR3 parallaxes, 13 are not this faint on DR4
  parallaxes, and 8 of those have DR4 orbital solutions: the CN-normal too-faint stars were mostly binaries with
  spoiled DR3 parallaxes.
- **Second count, blind (`cn_blind/`).** A second analysis was given the question and not the first one's
  numbers, star list or band definition. Its criteria were fixed, with a recorded hash, before any too-faint
  spectrum was downloaded. It finds 13 of 129 too-faint dwarfs CN-strong against 7 of 2,545 dwarfs of normal
  luminosity matched in temperature, metallicity and signal-to-noise (one-sided Fisher p = 2.5 × 10⁻¹³; 12 of 129
  against 5 of 2,555 when matched on Gaia colour). Its main-sequence line has no metallicity term, so 117 of
  its 129 are mildly metal-poor dwarfs (−0.4 to −0.2) that sit below it for the ordinary reason; 3 of those are
  CN-strong. At [Fe/H] > −0.2 it is 10 of 12 against 1 of 215. That split was made after the main count. The
  CN-strong fraction is at most 0.7% in every shallower bin of depth and rises only at 0.75 mag. The excess
  survives same-plate controls, repeat spectra (3 of 4), a false band 140 Å away and Ca II K.
- **Comparison of the two (`cn_blind/lead_check/`).** A third measurement of the band on the blind count's
  spectra, with different windows and no model, picks the same 13 stars. Nine of the 13 are in the first
  census's list and 4 are new. Every first-census star that passed the blind cuts was CN-strong again (9 of 9).
- **A second instrument, one star (`cn_sdss/`).** One member (Gaia DR3 1021249390839501184) has a SEGUE-1
  spectrum from 2006. Measured against 599 dwarfs from other plates and 239 on its own plate, its CN 3883 is
  8.6σ high (8.5σ in LAMOST), with CN 4216 and Na D high and CH, Ca K, Mg b and iron normal.
- **The five.** S1 is a member (CN index +0.63 mag). S2 has no low-resolution spectrum; its medium-resolution
  [N/Fe] of +0.51 makes it a probable member. S3 and S4 have no blue spectrum. TYC 1463-557-1 has no spectrum
  blueward of 4,950 Å, and its medium-resolution [N/Fe] of +0.17 is reached by 15% of normal stars. It is
  undecided, which is what the requested spectrum would settle.

We found no published class that combines near-solar metallicity, a position about a magnitude below the main
sequence and strong CN with normal CH and barium (`cn_census/GATE.md` and `cn_blind/RESULTS.md` list the
nearest classes and how they differ). That is a statement about our search, not a claim that none exists.
The band says the surfaces are probably nitrogen-rich. It does not explain why the stars are faint.

## Check the basics in two minutes

In the [Gaia archive](https://gea.esac.esa.int/archive/):

```sql
SELECT source_id, parallax, parallax_error, ruwe, phot_g_mean_mag, bp_rp,
       phot_g_mean_mag + 5*LOG10(parallax/100) AS m_g, radial_velocity, rv_nb_transits
FROM gaiadr3.gaia_source
WHERE source_id IN (1247688175582546688, 817780125554614912, 369906845803082880,
                    4991372058087030144, 5040370900425205760)
```

M_G comes out at 5.4–5.7 for BP − RP = 0.77–0.84. The median star of those colours has M_G ≈ 4.3–4.7 and
single stars cluster about 0.2 mag fainter than that.

## What is here

| Folder | Contents |
|---|---|
| `note/` | The one-page note, its figure and the scripts that build them. |
| `cn_census/` | First census of the CN 3883 Å band in LAMOST low-resolution spectra of too-faint and normal dwarfs. `GATE.md` and `CRITERIA.md` were written before measurement; `RESULTS.md` has the answer and marks what was decided afterwards; `members.csv` lists the 27 members and 7 edge cases with every index; `residue.csv` lists the too-faint stars without the band; `scripts/`, `out/` and `figs/` hold the code and small outputs. |
| `cn_blind/` | The second, blind count: `CRITERIA.md` (fixed first, hash in `LOG.md`), `RESULTS.md`, `members.csv` (every too-faint star with all measurements and flags), `normals.csv` (the matched normal dwarfs), `scripts/`, `figs/`. `lead_check/` holds a third, model-free measurement of the band on the same spectra and the star-by-star comparison with the first census. |
| `cn_sdss/` | The CN band of one member in an SDSS (SEGUE-1) spectrum, against SEGUE-1 dwarfs from other plates and from the same plate. `RULES.md` was written first. |
| `five_stars.csv` | Position, photometry, distance, deficit against both reference lines, metallicity, kinematics and distance-refit summary for the five stars. Built by `make_five_stars.py`. |
| `recheck/` | Reports of two independent re-checks of the note. Each checker worked from the selection rules and raw catalogue pulls, derived every number blind, and only then compared with the note. `gaia_side.md` covers Gaia; `external_catalogues.md` covers everything else. They audit the note as it stood before correction (first commit of this repository). `companions/` and `abundances/` are the second round (8 December): blind re-derivations of `interaction/`, each with its criteria, report, code, small outputs and the list of first-pass claims it was compared with (`CLAIMS.md`). |
| `gravity_census/` | A calibrated gravity test on 972,546 LAMOST dwarfs and 116,667 APOGEE dwarfs: does the spectrum-only gravity of a too-faint star follow its faintness (compact star) or not (light missing, or wrong distance)? `CRITERIA.md` was written first; `RESULTS.md` has the answer; `out/lamost_selected_stars.csv` lists the 1,893 too-faint stars. |
| `interaction/` | Are these post-interaction stars? `CRITERIA.md` was written first. `RESULTS.md` has companion limits from Gaia DR4 epoch astrometry and radial velocities (`companion_limits.csv`, maps in `png/`), ultraviolet and infrared limits on hidden companions, control percentiles for 90 abundance, activity, gravity and velocity quantities (`abundance_table.csv`), the helium a single star would need, and a verdict per class. `s1_aspcap_abund.md` adds S1's SDSS-V abundances with a control sample. This is the first pass; `recheck/companions/` and `recheck/abundances/` say what did and did not reproduce. |
| `census/` | The all-sky count. `CRITERIA.md` was written before the query result was opened and records every later change. `query.adql` and `fetch.py` pull the sample; `analyse.py` fits the colour–metallicity ridge and flags stars; `lowv.py` and `vet.py` run the second count (≥ 52% short, tangential speed < 60 km/s) and vet its 38 stars (`lowv_vet.csv`); `cand.py` and `uv.py` build the candidate tables with GALEX and WISE; `deficit_reference.py` measures each deficit against the median and against the single-star sequence; `sixth_star/` holds the checks on a slightly milder sixth case; `uvw.py` tests for shared space motion; `arch_search.py` and `arch_control.py` search the spectrum archives. |
| `census/epoch/` | Distance test on Gaia DR4 individual astrometric measurements. `fetch_ea.sh` downloads them, `refit.py` refits the parallax in subsets of the data and searches for acceleration and periodic wobble. The DR4 measurements for the five stars are in `data/`. |
| `plxfit/` | The fitting library used by `refit.py`, and the first version of the same test for TYC 1463-557-1. |
| `infrared/` | Far-infrared and millimetre limits on re-emitted power (`farir_check.md`). |
| `galah/` | First version of the gravity test, on GALAH DR4. Its control group works, but its result on look-alikes rests on three stars and did not survive the re-check (see below). Superseded by `gravity_census/`. |
| `earlier_rounds/` | Working notes from the two rounds that came before the all-sky count: the first analysis of TYC 1463-557-1 and the LAMOST count that found S1 and S2. They include the table of existing spectroscopic gravities. Where they disagree with the note, the note is later. |

## The checks, in brief

- **Distance.** Parallaxes from Gaia DR2, DR3 and DR4 agree to about 1% for each star. Refitting the DR4
  individual measurements gives the same parallax from halves of the data split by time, scan angle and field
  of view (largest deviation 0.1–0.8%) and no periodic wobble above 0.04–0.07 mas outside periods near one
  year. Acceleration is under 2σ for three stars; S1 shows 2.5σ and S4 about 3σ in one component, which would
  mean a distant companion and does not move the parallax. A star with a known wrong DR3 distance, run as a
  control, fails every part of the same test. A second, independent refit reproduces this (`recheck/gaia_side.md`).
- **Companions.** RUWE below 1.2 in DR3 and 0.99–1.05 in DR4, no non-single-star solution in DR4, and Gaia
  radial velocities of TYC 1463-557-1 and S1 constant within errors (29 and 32 transits, scatter about
  1 km/s). TYC 1463-557-1 shows no second set of lines in its one LAMOST spectrum. A companion would add light.
  `interaction/` and `recheck/companions/` turn this into limits. A dark 0.6 M☉ companion on a circular orbit is
  excluded from 1 d to 131–306 yr depending on the star (for 90% of orientations or more; the lower of two
  derivations). At eccentricity 0.9 the upper edge falls to about 110–140 yr for four of the stars and to about
  60 yr for S4, which drops below a century from e ≈ 0.6. GALEX shows no white dwarf hotter than about
  12,000 K (four of the five covered; S2 has no GALEX data). Infrared colours exclude a main-sequence companion
  of 0.36–0.68 M☉. A lighter one can hide, and a near twin is not tested by colours but would make the pair
  brighter, not fainter.
- **Past interaction.** Without a companion, the known post-mass-transfer classes do not fit: pre-ELM and
  stripped stars, sub-subgiants, blue lurkers, Ba dwarfs and main-sequence + white-dwarf binaries. A merger is
  disfavoured, because we found no channel that leaves a star below the sequence (first pass only; the
  re-check did not test mergers). A helium-rich single star would need Y ≈ 0.40–0.50 (both passes extrapolate
  beyond the model grid, which ends at 0.40). That is as high as or higher than the most helium-rich
  populations known (Y ≈ 0.38–0.44 in ω Centauri and NGC 2808), which are all about ten times more
  metal-poor. A measurement fault is still allowed; none has been identified.
- **Abundances.** S1's carbon and nitrogen depend on the pipeline. ASPCAP fits its one SDSS-V APOGEE spectrum
  with log g 4.37, [C/Fe] +0.44 and [N/Fe] +0.83, above all of about 2,900 and 99.6% of about 1,300 matched
  dwarfs, with oxygen, cerium and neodymium ordinary. LAMOST's neural network, which is trained on APOGEE
  labels, gives [C/Fe] +0.24 to +0.31 and [N/Fe] +0.34 to +0.49 on four optical spectra. Two analyses not tied
  to ASPCAP's labels disagree: The Payne fits the same APOGEE spectrum with Teff 6,076 K, log g 4.68 and
  [C/Fe] +0.11 (90th percentile; nitrogen still high), and SPCANet reads normal carbon and nitrogen in the
  same LAMOST spectra. In a data-driven model of the APOGEE spectrum the carbon excess disappears if log g is
  set to 4.7, the value a normal-mass star of S1's radius would have; oxygen, which should then also read
  high, does not. So either S1 is rich in carbon and nitrogen, or its gravity is near 4.7 and the excess is an
  artefact of fitting it with too low a gravity. S2 reads +0.22 and +0.51 in one LAMOST spectrum through one
  pipeline. TYC 1463-557-1 is normal. S3 and S4 have no measurement. Barium in S1 is slightly low in one
  catalogue, so there is no sign of s-process material. Details: `recheck/abundances/RESULTS.md`.
- **Dust.** The deficit is flat to within 5% from 0.5 to 4.6 µm (G, BP, RP, H, Ks, W2). The GALEX NUV flux is
  used as a metallicity indicator and is not part of this test. Catalogue limits from WISE, IRAS, AKARI and
  Planck put re-emission at about 2% or less of the missing power for a blackbody at 10–50 K and under 0.2%
  at 75–1,200 K around TYC 1463-557-1. A grey foreground screen confined to the line of sight is not excluded.
- **Variability.** For TYC 1463-557-1, decade medians of 1,368 Harvard plates (DASCH, 1892–1989) agree within
  0.02 mag, and two TESS sectors (23 and 50) show no periodic signal above 0.02% at 0.2–13 d.
- **Gaia's own fit.** GSP-Phot in DR3 published no solution for any of the five, nor for the four doubtful
  stars. It published one for 98.5% of ordinary stars in the sample and for 365 of the 383 stars that are at
  least 0.8 mag faint, which it fits as metal-poor (median [M/H] −1.5). GSP-Phot withholds a result when its
  fitted distance differs from the parallax by more than ten times the parallax error or its predicted G is off
  by more than 0.1 mag (Andrae et al. 2023, section 3.3), so this is probably the same mismatch seen from the
  pipeline's side; which filter applied is not published. Of the 18 faint stars with no solution, nine are the
  stars above, one has a wrong DR3 parallax, one is a cooler star already examined (4680412027810359424), and
  seven are metal-poor. DR4 does publish fits for the five: Teff 15–195 K below the RVS neural-network value,
  [M/H] −0.25 to −0.43, log g 4.61–4.63. Those values are tied to isochrones and are not independent of the
  luminosity. Scripts: `census/gspphot_base.py`, `census/gspphot_faint_nofit.py`. By brightness, the no-solution
  rate for ordinary stars runs from 0.8% at G ≈ 10.6 to 3.0% at G ≈ 12.9 (`census/gspphot_by_magnitude.py`). No
  issue that ESA documents for DR3 or DR4 applies to the five (`census/gaia_known_issues.md`).
- **Gravity.** Survey gravities do not decide between the readings.
  - TYC 1463-557-1 has one LAMOST medium-resolution observation (R ≈ 7,500, one night, S/N ≈ 190). Two
    pipelines give log g = 4.60 and 4.66, between the normal-size and the compact, normal-mass values. Three Gaia RVS
    pipelines give 3.9 to 4.5.
  - S1 (normal size 4.30–4.40, compact 4.53–4.71) has one SDSS-V DR19 APOGEE spectrum, which ASPCAP fits with
    4.37 and The Payne with 4.68, and LAMOST low- and medium-resolution spectra. Published values span 2.7–4.7. In `gravity_census/`,
    its LAMOST low-resolution gravity, calibrated against 972,546 dwarfs, lies 3.4σ from the compact
    prediction and 1.8σ from the normal-size one. Between 1% and 5% of ordinary stars read as low.
  - As a group, 500 milder LAMOST stars (at least 0.5 mag too faint for their temperature and metallicity,
    near-solar metallicity, clean astrometry) read as compact. One by one, 251 classify as compact, 246 are
    undecided and 5 read as normal size, where 4.5 of the last kind are expected from noise. So normal-size
    stars with half their light missing are rare if they exist: fewer than about 6 per 100,000 dwarfs (95%).
  - None of the five is in APOGEE DR17 or GALAH DR4.

## What the re-checks changed

Two checkers re-derived the note's numbers without seeing it. Most reproduced. These did not, and are fixed
here and in the note:

- **Size of the deficit.** The first version quoted 1.06 mag, measured from the median star of that colour.
  Against the single-star main sequence it is 0.9 mag (0.7–1.0 for the five).
- **The count.** Gaia alone leaves nine stars, not five. GALEX removes four.
- **TYC 1463-557-1's spectra.** "LAMOST (×2)" was one medium-resolution observation processed by two
  pipelines. There is no low-resolution spectrum.
- **S1's "APOGEE" spectrum** is SDSS-V DR19, not APOGEE DR17. Its 4.37 ± 0.03 carried a formal error only.
- **Gravity ranges** left out Gaia's uncalibrated values (3.90 for TYC 1463-557-1; 3.14 and 2.69 for S1).
- **GALAH.** The claim that three milder GALAH stars "read as compact" does not hold up: the three were
  picked after the fact, one of them reads the other way, and a stricter clean sample contains none.
- **Ultraviolet.** The GALEX NUV metallicity for TYC 1463-557-1 is −0.33 ± 0.13, not −0.5 ± 0.2, and the NUV
  cannot serve both as a metallicity indicator and as part of the flat-deficit test.
- **Smaller items.** Wobble limit 0.07 mas, not 0.05. Coordinates are now all at epoch 2016. Far-infrared
  limit about 2% at 10–50 K. "Single-lined" now says what was actually observed.

One item could not be re-fetched by the checkers and rests on a single retrieval: the DASCH plate photometry.
The SDSS-V DR19 values for S1 were re-fetched in the second round and are identical.

### Second round (8 December): companions, classes, abundances

Two more checkers re-derived the results in `interaction/` blind (`recheck/companions/`, `recheck/abundances/`).
The raw quantities reproduced: astrometric fits, radial-velocity scatter, catalogue abundances and their
percentiles, radii, the gravity each reading predicts, and the verdicts on the classes that were tested. These
did not, and are corrected above and in the note:

- **How far out a companion is excluded.** The first pass gave 443, 362 and 362 yr for TYC 1463-557-1, S2 and
  S3 (circular orbit). The re-check gives 306, 206 and 251 yr. The first pass excluded an orbit when it would
  have produced more signal than was observed; the re-check required that the orbit be detected outright. S1
  (241 yr) and S4 (131 yr) agree. The lower value is used for each star.
- **Eccentric orbits** were not modelled in the first pass. They shorten the range by about a factor of two
  at e = 0.9, which takes S4 below a century.
- **Very low-mass companions.** The first pass excluded a 0.08 M☉ companion over continuous ranges up to
  39–107 yr. The re-check finds gaps at 15–110 d and upper edges of 35–77 yr. That claim is withdrawn.
- **White-dwarf temperature limit.** From NUV alone the first pass gave 12,100–14,700 K; the re-check, with a
  wider allowance for the star's own ultraviolet scatter, gives 17,500–19,750 K. With FUV added both give
  8,000–12,000 K. The limit quoted is now 12,000 K and depends on the FUV non-detections.
- **Main-sequence companion.** "None above 0.35 M☉" overstated the test, which cannot see a near twin. It
  excludes 0.36–0.68 M☉.
- **Radial-velocity scatter.** The 2.05 km/s quoted for S3 uses 44 selected transits; all 47 give 6.45 km/s
  (2.14 after one outlier is clipped). S4's 21.7 km/s comes from one epoch that Gaia flags as an outlier;
  without it the scatter is 5.1 km/s and S4 is constant.
- **"Two independent survey spectra" for S1's carbon and nitrogen.** The spectra are independent; the analyses
  are not, because the LAMOST network was trained on APOGEE labels. Two analyses on other label scales find
  normal carbon in the same data, and the excess goes away at log g 4.7.
- **Helium.** "Above any known population" was wrong. The range needed overlaps the upper end of what is
  claimed for ω Centauri's metal-rich giants (Hema et al. 2020).
- **TYC 1463-557-1's nitrogen** sits at the 98th percentile with narrow comparison windows (87th in the first
  pass, which widened them). It still counts as normal under the rule set in advance.

Not covered by the second round: merger channels, surviving supernova donors, and the white-dwarf side of
main-sequence + white-dwarf binaries beyond the limits above.

## Known weaknesses

- Several rules were changed after seeing data. Each change is logged in the `CRITERIA.md` files: three
  quality rules in the census, the low-speed cut of the second count, the selection rule in the GALAH test,
  and three amendments in the gravity census (one of them post hoc, for APOGEE).
- The metallicities rest on survey spectra (LAMOST at R ≈ 1,800 and 7,500, Gaia RVS at R ≈ 11,500) and
  GALEX. If they are wrong by 0.7 dex these are ordinary subdwarfs. For S3 and S4 the only usable value is
  Gaia's RVS neural network; Gaia's other pipeline gives +0.55 for S3 and is flagged for S4.
- S1, the one star with a calibrated gravity, reads nearer normal size than compact. If S1 is a normal-size
  star, the open question for it is the missing light or an undetected fault, not an unusual radius.
- There are milder cases the 0.8 mag cut leaves out. Gaia DR3 1150102120571406208 (0.77 mag below the median
  line, [M/H] −0.12, 239 pc) passes the same distance refit and also has no GSP-Phot solution
  (`census/sixth_star/`). Gaia DR3 3089561600274495360 (0.72 mag) is similar but closer to the Galactic plane
  than the sample allows.
- Four further stars pass the distance test but are 1.6 to 2.2 times too bright in the ultraviolet, which
  points to low metallicity. They are listed as doubtful in `census/candidates9.csv`.
- The companion maps assume a dark companion; a luminous one moves the photocentre less. Range edges are
  quoted at grid points a factor of 1.22 apart. S2 has no ultraviolet data, so it has no white-dwarf limit.
  Companions of 0.05–0.1 M☉ are excluded only at short periods.
- The helium figure extrapolates one model grid beyond its last point (Y = 0.40).
- Every carbon and nitrogen value is a pipeline label that rests on weak molecular features at this
  temperature; no line-by-line analysis exists. S1's excess rests on one APOGEE visit and one four-night LAMOST
  run, and S2's on one spectrum. The test that shows the excess vanishing at higher gravity was run after the
  blind comparison and has low power.
- Three of the five were first found in LAMOST, more than its share of the sky predicts (chance about 3%).
- The gravity census has not had an independent second pass; its sample counts, classes and S1's row were
  re-counted from its star table.
- The two CN counts are not independent data. Both use LAMOST DR10 low-resolution spectra and Gaia parallaxes,
  and 9 of the blind count's 13 CN-strong stars are stars the first census had already found. What the second
  count tests is the selection and the band measurement. A census in a second instrument has not been done; one
  star has been checked in SDSS.
- The CN class is small: 27 members in the first census, 13 CN-strong stars in the blind count. Only 4 of the 13
  have a repeat spectrum. The blind count's metallicity split (10 of 12 at [Fe/H] > −0.2) is post hoc. At
  R ≈ 1,800 a strong CN band with a normal G band points to nitrogen, but carbon and nitrogen are not measured
  separately.
- Whether TYC 1463-557-1 belongs to the CN class is not known. Nor is the reason these stars are faint.
- In `cn_census/`, `cn_blind/` and `cn_sdss/` the scripts are the working scripts as they were run. Paths that
  begin `WORKDIR/` point at downloaded spectra and catalogue pulls that are not included (about 1.8 GB), and at
  tables from earlier steps (`WORKDIR/gravcensus` is `gravity_census/` here). They document what was done and
  will not run unchanged from a fresh clone; the fetch scripts say what was downloaded.
- The scripts are the working scripts as they were run, with paths rewritten to this layout. Run them from the
  repository root. The bulk query results (about 450 MB) are not included; the queries that produce them are.
  Only `census/epoch/refit.py` has been re-run from this layout.

## How this was done

The analysis was run with an AI model (Claude) directed by the author: the AI wrote the queries, scripts and
working notes, and the author chose the questions. Treat it accordingly and check anything you intend to use.

## Data sources

Gaia DR2, DR3 and DR4 (ESA/Gaia/DPAC), LAMOST DR10 and DR11, SDSS-V DR19 (for S1), SDSS DR18 SEGUE-1 spectra (for `cn_sdss/`), APOGEE DR17 (SDSS-IV,
as a control sample), GALAH DR4, GALEX, 2MASS,
AllWISE, IRAS, AKARI, Planck PCCS2, ROSAT 2RXS, eROSITA eRASS1, TESS, Harvard DASCH, the Dartmouth
helium-enhanced isochrones (Zenodo 13810675), and the VizieR, SDSS SkyServer, ESO, KOA and CADC archive
services.

This work has made use of data from the European Space Agency (ESA) mission Gaia
(https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC).

## Contact

Open an issue on this repository.
