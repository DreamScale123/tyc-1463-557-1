# TYC 1463-557-1 and four similar stars

> **Status, 7 December 2026.** Two independent re-checks of the note are done and their corrections are in
> (`recheck/`, and "What the re-checks changed" below). Added later the same day, with one pass only and no
> independent re-check: companion limits, a comparison with post-interaction classes and an abundance check
> (`interaction/`); the note was revised to include them. Nothing here has been peer reviewed.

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
needs more helium than any known population has. Or they are normal-size stars with about half their light
missing at every wavelength from 0.5 to 4.6 µm and not re-emitted, or with a distance error not yet found
(log g ≈ 4.45). A spectrum at R ≳ 40,000 and S/N ≳ 100 tests the gravity, the metallicity, and whether the
surface carries processed material (C, N, Ba, Li). No such spectrum exists in the ESO, Keck, CADC or GALAH
archives.

The likeliest outcome is ordinary: a measurement fault not yet caught, or a rare kind of small star. The
survey gravities that exist do not decide it (see "Gravity" below).

The test is the one proposed by Zackrisson, Korn, Wehrhahn & Reiter (2018, ApJ 862, 21): compare the
distance from parallax with the distance implied by the spectrum. Their candidate, TYC 6111-1162-1, turned
out to be a spectroscopic binary whose orbit had spoiled the Gaia DR1 parallax. That failure mode is the
first thing checked here (see "Distance" below).

The claim is only that the five stars are unexplained by the checks listed.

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
| `five_stars.csv` | Position, photometry, distance, deficit against both reference lines, metallicity, kinematics and distance-refit summary for the five stars. Built by `make_five_stars.py`. |
| `recheck/` | Reports of two independent re-checks of the note. Each checker worked from the selection rules and raw catalogue pulls, derived every number blind, and only then compared with the note. `gaia_side.md` covers Gaia; `external_catalogues.md` covers everything else. They audit the note as it stood before correction (first commit of this repository). |
| `gravity_census/` | A calibrated gravity test on 972,546 LAMOST dwarfs and 116,667 APOGEE dwarfs: does the spectrum-only gravity of a too-faint star follow its faintness (compact star) or not (light missing, or wrong distance)? `CRITERIA.md` was written first; `RESULTS.md` has the answer; `out/lamost_selected_stars.csv` lists the 1,893 too-faint stars. |
| `interaction/` | Are these post-interaction stars? `CRITERIA.md` was written first. `RESULTS.md` has companion limits from Gaia DR4 epoch astrometry and radial velocities (`companion_limits.csv`, maps in `png/`), ultraviolet and infrared limits on hidden companions, control percentiles for 90 abundance, activity, gravity and velocity quantities (`abundance_table.csv`), the helium a single star would need, and a verdict per class. `s1_aspcap_abund.md` adds S1's SDSS-V abundances with a control sample. One pass only. |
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
  `interaction/` turns this into limits: a dark 0.6 M☉ companion on a circular orbit is excluded from 1 d to at
  least a century for each of the five (to 131–443 yr depending on the star, for 90% of orientations or more);
  no white dwarf hotter than about 15,000 K shows in GALEX (four of the five covered) and no main-sequence
  companion above 0.35 M☉ in 2MASS. Eccentric orbits were not modelled.
- **Past interaction.** Without a companion, the known post-mass-transfer classes do not fit: pre-ELM and
  stripped stars, sub-subgiants, blue lurkers, Ba dwarfs and main-sequence + white-dwarf binaries. A merger is
  disfavoured, because no channel is known to leave a star below the sequence. A helium-rich single star would
  need Y ≈ 0.43–0.52 (a linear extrapolation beyond the model grid); the most helium-rich known populations
  reach about 0.40. A measurement fault is still allowed; none has been identified.
- **Abundances.** Of 90 quantities compared with matched controls, the ones left unexplained are carbon and
  nitrogen in S1 and S2. S1 reads [C/Fe] +0.27 and [N/Fe] +0.43 in LAMOST's neural-network abundances (four
  epochs), and lies above 99% of some 5,500 comparison dwarfs in both elements in SDSS-V ASPCAP, where oxygen
  and cerium are ordinary. S2 reads +0.22 and +0.51 in LAMOST. TYC 1463-557-1 is normal. Both elements rest on
  weak molecular lines at this temperature, and barium is unmeasured.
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
  - S1 (normal size 4.30–4.40, compact 4.53–4.68) has one SDSS-V DR19 APOGEE spectrum, which gives 4.37, and
    LAMOST low- and medium-resolution spectra. Twelve published values span 2.7–4.6. In `gravity_census/`,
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

Two items could not be re-fetched by the checkers and rest on a single retrieval: the SDSS-V DR19 values for
S1 (the SDSS data server refused connections) and the DASCH plate photometry.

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
- `interaction/` has had one pass and no independent re-check. Its companion maps assume circular orbits and
  a dark companion. The white-dwarf cooling ages, the GALEX FUV depth and the mass–luminosity coefficients it
  uses were not re-fetched. The helium figure is a linear extrapolation beyond the model grid. Several
  robustness tests were added after its criteria were written.
- The carbon and nitrogen excess in S1 rests on two survey spectra and on weak molecular lines; the SDSS-V
  values come from one retrieval, and the LAMOST values from a neural network.
- Three of the five were first found in LAMOST, more than its share of the sky predicts (chance about 3%).
- The gravity census has not had an independent second pass; its sample counts, classes and S1's row were
  re-counted from its star table.
- The scripts are the working scripts as they were run, with paths rewritten to this layout. Run them from the
  repository root. The bulk query results (about 450 MB) are not included; the queries that produce them are.
  Only `census/epoch/refit.py` has been re-run from this layout.

## How this was done

The analysis was run with an AI model (Claude) directed by the author: the AI wrote the queries, scripts and
working notes, and the author chose the questions. Treat it accordingly and check anything you intend to use.

## Data sources

Gaia DR2, DR3 and DR4 (ESA/Gaia/DPAC), LAMOST DR10 and DR11, SDSS-V DR19 (for S1), APOGEE DR17 (SDSS-IV,
as a control sample), GALAH DR4, GALEX, 2MASS,
AllWISE, IRAS, AKARI, Planck PCCS2, ROSAT 2RXS, eROSITA eRASS1, TESS, Harvard DASCH, the Dartmouth
helium-enhanced isochrones (Zenodo 13810675), and the VizieR, ESO, KOA and CADC archive services.

This work has made use of data from the European Space Agency (ESA) mission Gaia
(https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC).

## Contact

Open an issue on this repository.
