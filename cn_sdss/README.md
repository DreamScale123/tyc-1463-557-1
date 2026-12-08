# Lead's instrument cross-check: the CN band of a class member in SDSS (8 Dec 2026, 15:50-16:00Z)

Rule written first: `RULES.md`. Scripts: `fetch.py` (SAS spec-lite, two connections), `measure.py` (cnclass index
definitions, own reader for SDSS files), `analyse.py` (`analyse.out`), `look.py` (`look.png`).
Downloads (untrusted, read with python3 -I): `dl_cnsdss/` (not in this repository) (839 SEGUE-1 spec-lite files, about 145 MB).

- Search: 34 members (`cn_census/members.csv`) and T, S1, S2 against SDSS DR18 specObjAll within 3 arcsec (SkyServer).
  One hit: Gaia DR3 1021249390839501184 = SEGUE-1 plate 2384, MJD 53763 (Jan 2006), fibre 415, S/N 42, class F9;
  SSPP Teff 5577, log g 4.37, [Fe/H] -0.32. (Three queries were refused with HTTP 403 at 0.4 s spacing and returned
  no rows when repeated 4 s apart.)
- Comparison stars, SEGUE-1 only: 599 dwarfs from other plates (Teff 5280-5680, [Fe/H] -0.6 to +0.05, log g > 4,
  S/N 28-60, specObjID % 5 = 2) and 239 dwarfs on the same plate and night.
- Result (residual about a fit in Teff and [Fe/H]; z against comparison stars of similar blue S/N):
  CN3883 +0.364 mag, z +8.6 (LAMOST: +0.388, z 8.5); above all 588 other-plate stars (their maximum 0.259, 99th
  percentile 0.139) and all 236 same-plate stars (maximum 0.168).
  CN4216 +0.081, z +7.9 (LAMOST z 7.7); above all 580 and all 236.
  NaD +0.052, z +4.7 (LAMOST z 5.0); above 588 of 589 and all 238 same-plate (so not interstellar: same sightline).
  CH4300 z -1.2 (LAMOST -0.6); CaK -0.1; Mgb +0.7; Fe5270 0.0; Fe5335 -0.2; Hbeta -1.3.
- By eye (`look.png`): the member follows the median of 278 similar dwarfs redward of 3884 A and drops below their
  5-95% range from the band head to 3840 A; it is low across 4130-4216 A and normal in the G band.
- Verdict by the rule: CONFIRMED in a second instrument, for one star. The band, the sodium line and the normal iron
  lines are in the star, not in LAMOST. The two spectra are years apart (2006 and LAMOST's later date), so it is stable.
- Not done: a census in SDSS. sppParams (DR18) holds 23,678 dwarfs with Teff 5300-6300, [Fe/H] > -0.4, S/N >= 20;
  expected yield under one member. DESI's public data hosts are not reachable from this machine.
