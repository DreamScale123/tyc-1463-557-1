# Lead's instrument cross-check of the CN band in SDSS (written 8 Dec 2026 ~16:00Z, before any SDSS spectrum was measured)

One of the 34 LAMOST class members has an SDSS spectrum: Gaia DR3 1021249390839501184 = SEGUE-1 plate 2384, MJD 53763,
fibre 415 (S/N 42; SSPP Teff 5577, log g 4.37, [Fe/H] -0.32). LAMOST (agent cnclass): CN3883 excess 0.39 mag (z 8.5),
CN4216 z 7.7, CH4300 z -0.6, NaD z 5.0. The other 33 members and T, S1, S2 have no SDSS spectrum (2.9 arcsec search, DR18).

Test: measure the same indices (definitions copied from cnclass/scripts/cnmeas.py) on the SDSS spectrum and on SEGUE-1
comparison dwarfs: (a) dwarfs on the same plate, (b) 600 dwarfs from other plates with SSPP Teff 5280-5680,
[Fe/H] -0.6 to +0.05, log g > 4, S/N 28-60 (specObjID % 5 = 2, so not chosen by me). Residual = index minus a fit in
(Teff, [Fe/H]) on the comparison stars; z = residual / robust scatter of comparison residuals.

Fixed before measuring:
- CONFIRMED in a second instrument if CN3883 residual >= 0.15 mag and z >= 3 (the census rule), measured against (b),
  and also above every same-plate comparison star's 99th percentile.
- NOT CONFIRMED if z < 2. Between 2 and 3: undecided.
- Secondary, reported whatever they show: CN4216, CH4300, NaD, Mgb, Fe5270.
- A full repeat of the census in SDSS is not attempted: sppParams holds 23,678 dwarfs with Teff 5300-6300,
  [Fe/H] > -0.4, S/N >= 20, against a rate of roughly 1 in 40,000 in LAMOST: expected yield under one star.
