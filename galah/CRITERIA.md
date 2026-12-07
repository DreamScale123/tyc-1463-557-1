# GALAH DR4 gravity test of stars too faint for their colour — rules written 2026-12-07 ~16:25Z, before pulling any comparison sample

What I have already seen (cannot be un-seen): for the two usable GALAH look-alikes from the earlier survey control,
4707021274353786112 (logg_spec 4.437 vs brightness-based logg 4.634) and 5673611704497251968 (4.342 vs 4.595).
I have NOT seen the distribution of (logg_spec - logg) for ordinary stars, so I do not know whether -0.20/-0.25 is unusual.

Data: galah_dr4.mainspectable (per-spectrum analysis; `logg_spec` = gravity from the spectrum alone, `logg` = from mass, Teff and bolometric luminosity).

## Sample (control)
flag_sp = 0, flag_red = 0, snr_px_ccd2 >= 30, 5000 <= teff <= 6200, logg >= 4.2, ruwe < 1.2, parallax/e_parallax > 50,
rv_comp_nr = 1 (no second set of lines), logg_spec not null. One spectrum per star (highest S/N).

## Quantity
d = logg_spec - logg. Residual r = d - (median d of controls in the same cell of Teff (100 K) x [Fe/H] (0.2 dex) x S/N (30-50, 50-80, >80)).
sigma = 1.4826 x MAD of r over controls, per S/N band.

## Does logg_spec carry any gravity information? (must pass before any target is read)
S1. Subgiants: same cuts but 3.8 <= logg < 4.2. At fixed Teff cell, median logg_spec must be lower than for dwarfs; recovered slope
    d(logg_spec)/d(logg) between the two groups reported. If slope < 0.3 the test has no power: stop, report "not feasible".
S2. Wrong-distance stars (positive control for a false luminosity deficit): GALAH stars whose Gaia DR4 parallax differs from the DR3 one used
    by GALAH by > 8% (DR4 smaller). Predicted r = -2 log10(plx_DR3/plx_DR4). Report the regression of r on prediction.
    (Needs ESA TAP; if it cannot be run, say so.)

## Targets
T1 (named in advance): 4707021274353786112 and 5673611704497251968. (6650400860908095360 is excluded: S/N 3-5, flags set.)
T2 (population): controls with fe_h >= -0.4 whose brightness-based logg exceeds the 97.5th percentile of logg in their Teff x [Fe/H] cell by
    >= 0.10 dex (i.e. at least ~20% less luminous than essentially every ordinary star of the same temperature and heavy-element content),
    and whose Gaia DR4 parallax agrees with the GALAH one within 2% and which have no DR4 companion solution.
    Deficit of each: delta = logg - (cell median logg).

## Predictions
Small-star reading (the star really is that small): r ~ 0.
Missing-light reading (normal size, light missing or mis-measured): r ~ -delta x slope from S1.

## Decision rule (population T2, N stars)
mean r with standard error sigma/sqrt(N) (bootstrap as a check).
- "Supports missing light" if mean r is > 3 s.e. below 0 AND closer to the missing-light prediction than to 0.
- "Supports small star" if mean r is > 3 s.e. above the missing-light prediction AND closer to 0.
- Otherwise undecided. Report N, mean, s.e., both predictions.
Selection effect to quantify: choosing on high brightness-based logg picks up stars whose logg scattered high. Estimate by the same selection applied
to a mock where logg gets Gaussian noise of the size implied by parallax, photometry, Teff and mass errors (expected <= 0.05 dex) and no real anomaly.
Also report r for the metal-poor ([Fe/H] < -0.8) stars selected the same way against the SOLAR cell medians: these are known small stars and should
show r near zero against their own-metallicity cells.

## Grades
A = cannot be explained by any natural cause I can test. B = unexplained. C = explained. "Unexplained" is the strongest word used.

## Amendment A1 (16:45Z, after running T2 as written)
T2 as written returned 8 stars and all are a fitting fault, not the stars this test is about: their fitted temperatures (5,800-6,200 K) are
300-700 K hotter than their colours allow (BP-RP 0.72-0.98), and a too-hot fit makes a star look under-luminous for its temperature while also
driving logg_spec up (r = +0.16 to +0.49 for 7 of 8). Recorded as run; not used as evidence either way.
Replacement selection T3 (post hoc, so it carries less weight than a rule fixed in advance): the definition used everywhere else in this project,
too faint for COLOUR and heavy-element content.
 - M_G from GALAH parallax; no extinction correction (uncorrected reddening can only make a star look brighter for its colour); ebv < 0.10.
 - ridge = median M_G of the dwarf controls in cells of BP-RP (0.02) x [Fe/H] (0.2 dex); D = M_G - ridge.
 - sane fit: fitted Teff within 150 K of the median Teff of controls at the same colour and [Fe/H] cell.
 - targets: D >= 0.60 (42% short) and [Fe/H] >= -0.4; second tier 0.40 <= D < 0.60. Astrometry check in Gaia DR4 as before.
 - delta, r, predictions and decision rule unchanged.
