# TYC 1463-557-1 and four similar stars

> **Draft, 7 December 2026.** An independent re-check of every number in the note is in progress. Until this line is
> removed, treat the figures as provisional.

Queries, code and tables behind a one-page note that asks for two high-resolution optical spectra
(`note/TYC-1463-557-1-note.pdf`).

## The observation

TYC 1463-557-1 (Gaia DR3 1247688175582546688) is a Sun-like star, 99 pc away, that sits 1.06 mag below
the main sequence for its colour. Low-resolution spectra and its ultraviolet flux put its metallicity near
[M/H] = −0.3, where a subdwarf this faint would need [M/H] ≲ −1. A count over 131,839 clean Sun-like stars
within 300 pc in Gaia (tangential speed below 60 km/s) finds four more stars that pass the same checks. `five_stars.csv` lists all five.

Two readings are left. Either these are compact stars (R ≈ 0.65 R☉ at 5,700 K, log g ≈ 4.7–4.85), which no
single-star model of this metallicity produces, or they are normal-size stars with about half their light
missing at every wavelength from 0.23 to 4.6 µm and not re-emitted (log g ≈ 4.45). The metallicities could
also be wrong. A spectrum at R ≳ 40,000 and S/N ≳ 80 tests all three. No such spectrum exists in the ESO,
Keck, CADC or GALAH archives.

The test is the one proposed by Zackrisson, Korn, Wehrhahn & Reiter (2018, ApJ 862, 21): compare the
distance from parallax with the distance implied by the spectrum. Their candidate, TYC 6111-1162-1, turned
out to be a spectroscopic binary whose orbit had spoiled the Gaia DR1 parallax. That failure mode is the
first thing checked here (see "Distance" below).

Nothing in this repository has been peer reviewed. The claim is only that the five stars are unexplained
by the checks listed.

## Check the basics in two minutes

In the [Gaia archive](https://gea.esac.esa.int/archive/):

```sql
SELECT source_id, parallax, parallax_error, ruwe, phot_g_mean_mag, bp_rp,
       phot_g_mean_mag + 5*LOG10(parallax/100) AS m_g, radial_velocity, rv_nb_transits
FROM gaiadr3.gaia_source
WHERE source_id IN (1247688175582546688, 817780125554614912, 369906845803082880,
                    4991372058087030144, 5040370900425205760)
```

M_G comes out at 5.4–5.7 for BP − RP = 0.77–0.84. Sun-like stars of those colours have M_G ≈ 4.3–4.7.

## What is here

| Folder | Contents |
|---|---|
| `note/` | The one-page note, its figure and the scripts that build them. |
| `five_stars.csv` | Position, photometry, distance, deficit, metallicity, kinematics and distance-refit summary for the five stars. Built by `make_five_stars.py`. |
| `census/` | The all-sky count. `CRITERIA.md` was written before the query result was opened and records every later change. `query.adql` and `fetch.py` pull the sample; `analyse.py` fits the colour–metallicity ridge and flags stars; `lowv.py` and `vet.py` run the second count (≥ 52% short, tangential speed < 60 km/s) and vet its 38 stars (`lowv_vet.csv`); `cand.py` and `uv.py` build the candidate tables with GALEX and WISE; `uvw.py` tests for shared space motion; `arch_search.py` and `arch_control.py` search the spectrum archives. |
| `census/epoch/` | Distance test on Gaia DR4 individual astrometric measurements. `fetch_ea.sh` downloads them, `refit.py` refits the parallax in subsets of the data and searches for acceleration and periodic wobble. The DR4 measurements for the five stars are in `data/`. |
| `plxfit/` | The fitting library used by `refit.py`, and the first version of the same test for TYC 1463-557-1. |
| `infrared/` | Far-infrared and millimetre limits on re-emitted power (`farir_check.md`). |
| `galah/` | Gravity test on GALAH DR4: spectrum-only gravity against the gravity implied by luminosity, with a control group of stars whose parallax is known to be wrong. `CRITERIA.md`, `RESULTS.md`, and the scripts in the order they were run. |
| `earlier_rounds/` | Working notes from the two rounds that came before the all-sky count: the first analysis of TYC 1463-557-1 and the LAMOST count that found S1 and S2. They include the table of existing spectroscopic gravities. Where they disagree with the note, the note is later. |

## The checks, in brief

- **Distance.** Parallaxes from Gaia DR2, DR3 and DR4 agree to about 1% for each star. Refitting the DR4
  individual measurements gives the same parallax from every subset of the data (largest deviation 0.1–0.8%)
  and no periodic wobble above 0.03–0.05 mas outside periods near one year. Acceleration is under 2σ for three
  stars; S1 shows 2.6σ and S4 3.2σ in one component, which would mean a distant companion and does not move
  the parallax. A star with a known wrong DR3 distance, run as a control, fails every part of the same test.
- **Companions.** RUWE below 1.2 in DR3 and 0.99–1.05 in DR4, no non-single-star solution in DR4, and radial
  velocities of TYC 1463-557-1 and S1 constant to under 2 km/s. A companion would add light.
- **Dust.** The deficit is flat to within 10% from GALEX NUV to WISE W2. Catalogue limits from WISE, IRAS,
  AKARI and Planck put re-emission under 2% of the missing power for a blackbody between 10 and 1,200 K
  around TYC 1463-557-1. A grey foreground screen confined to the line of sight is not excluded by that limit.
- **Variability.** TYC 1463-557-1 is constant to about 0.1 mag since 1892 on Harvard plates and shows no
  periodic signal above 0.02% in two TESS sectors.
- **Gaia's own fit.** GSP-Phot in DR3 published no solution for any of the five, nor for the four doubtful
  stars. It published one for 98.5% of ordinary stars in the sample and for 365 of the 383 stars that are at
  least 0.8 mag faint, which it fits as metal-poor (median [M/H] −1.5). GSP-Phot withholds a result when its
  fitted distance differs from the parallax by more than ten times the parallax error or its predicted G is off
  by more than 0.1 mag (Andrae et al. 2023, section 3.3), so this is probably the same mismatch seen from the
  pipeline's side; which filter applied is not published. Of the 18 faint stars with no solution, nine are the
  stars above, one has a wrong DR3 parallax, one is a cooler star already examined (4680412027810359424), and
  seven are metal-poor. DR4 does publish fits for the five: Teff 15–195 K below the RVS neural-network value,
  [M/H] −0.25 to −0.43, log g 4.61–4.63. Those values are tied to isochrones and are not independent of the
  luminosity. Scripts: `census/gspphot_base.py`, `census/gspphot_faint_nofit.py`.
- **Gravity.** Survey pipelines disagree by 0.3–0.4 dex for these stars, which is the size of the effect being
  looked for. In GALAH DR4, three clean stars that are 0.6–0.8 mag faint have spectrum-only gravities that
  match a compact star. GALAH contains none of the five.

## Known weaknesses

- Several rules were changed after seeing data. Each change is logged in the `CRITERIA.md` files: three
  quality rules in the census, the low-speed cut of the second count, and the selection rule in the GALAH test.
- The metallicities rest on low-resolution spectra, Gaia's RVS neural-network value and GALEX. If they are
  wrong by 0.7 dex these are ordinary subdwarfs.
- Four further stars pass the distance test but are 1.6 to 2.2 times too bright in the ultraviolet, which
  points to low metallicity. They are listed as doubtful in `census/candidates9.csv`.
- Three of the five were first found in LAMOST, more than its share of the sky predicts (chance about 3%).
- An independent re-calculation reproduced the numbers of the earlier rounds. The all-sky count and the GALAH
  test have not had that second pass.
- The scripts are the working scripts as they were run, with paths rewritten to this layout. Run them from the
  repository root. The bulk query results (about 450 MB) are not included; the queries that produce them are.
  Only `census/epoch/refit.py` has been re-run from this layout.

## How this was done

The analysis was run with an AI model (Claude) directed by the author: the AI wrote the queries, scripts and
working notes, and the author chose the questions. Treat it accordingly and check anything you intend to use.

## Data sources

Gaia DR2, DR3 and DR4 (ESA/Gaia/DPAC), LAMOST DR11, APOGEE DR17 (SDSS-IV), GALAH DR4, GALEX, 2MASS,
AllWISE, IRAS, AKARI, Planck PCCS2, TESS, Harvard DASCH, and the VizieR, ESO, KOA and CADC archive services.

This work has made use of data from the European Space Agency (ESA) mission Gaia
(https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC).

## Contact

Open an issue on this repository.
