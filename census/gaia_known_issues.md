# Gaia known issues and GSP-Phot filters, checked 7 December 2026

A reading of ESA's public Gaia pages (known issues for DR3 and DR4, FAQs, and the DR3 documentation on GSP-Phot
filtering), summarised and not quoted. One reading by an AI agent; not independently re-read.

- No documented issue applies to the five stars. Checked: duplicate sources, wrongly flagged unreliable G
  photometry, binary-star astrometry, neighbouring-source issues. All five have clean flags, astrometry from the
  main solution, and no other Gaia source within 5 arcsec.
- The only documented "much fainter than expected" problem is from EDR3 (5.4 million sources whose brightness was
  removed from the catalogue). The five have published brightnesses, so they are not in it.
- GSP-Phot filters (DR3 documentation): a source is dropped entirely with no parallax or too few BP/RP transits
  (the five pass both). Each of the four model libraries is dropped separately if the fit barely converged,
  implied a distance far from the parallax, or predicted a G more than 0.1 mag from the observed one. All
  libraries were dropped for all five. Gaia does not publish which filter acted.
- Base rate by brightness (`gspphot_by_magnitude.py`, output in `gspphot_by_magnitude.txt`): among ordinary stars
  (within 0.2 mag of the sequence) the no-solution rate is 0.4-0.8% at G 9-11, 1.3-1.7% at G 11-12.5, 3.0% at
  G 12.5-13 and 2.1% at G < 8; 1.47% overall. At the five stars' brightnesses that is about 0.8%
  (TYC 1463-557-1), 1.7% (S1, S2, S3) and 3.0% (S4). Among stars at G 10.5-13 that are at least 0.8 mag faint,
  12 of 291 (4.1%) have no solution; the rest are fitted, mostly as metal-poor. "1.5% of ordinary stars" stands
  as an average.
