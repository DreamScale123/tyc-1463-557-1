# GALAH DR4 gravity test — results (lead, 2026-12-07)

Question: for stars too faint for their colour, does a gravity measured from the spectrum alone agree with the gravity their faintness implies
(a really small star), or does it read normal (a normal-size star whose light is missing or whose distance is wrong)?

Data: galah_dr4.mainspectable. `logg_spec` = spectrum only; `logg` = from mass, temperature and luminosity (verified: reproduces the formula to 1e-7).

1. Sensitivity (pre-registered S1): passes. Between dwarfs and subgiants of the same temperature, logg_spec follows real gravity with slope 0.74-0.88.
   Scatter of the residual r for ordinary dwarfs: 0.11 (S/N 20-30), 0.084 (30-50), 0.067 (50-80), 0.059 (>80) dex. 120,849 control dwarfs.
2. Positive control (S2, done with RUWE and Gaia DR4): 85 near-solar GALAH stars that look too faint only because an orbit spoiled their DR3 distance.
   Their brightness-based gravity is too high by +0.23 dex on average; logg_spec does not follow: mean r = -0.160 +/- 0.009, slope of r on apparent deficit -0.96.
   So a false or "missing-light" deficit shows up clearly.
3. T2 as pre-registered: 8 stars, all spectrum-fit faults (temperature 300-700 K hotter than colour allows). Not usable. Amendment A1 logged.
4. Colour-based selection on the all-sky census yardstick (post hoc): GALAH's clean sample has no star as extreme as TYC 1463-557-1 (D_solar >= 0.8 with near-solar metals,
   clean DR4 astrometry, usable spectrum): 3 clean stars at D_solar 0.61-0.80, 22 more whose DR4 parallax moved 2-5%.
   clean (3):   mean r = -0.03 +/- 0.04; missing-light prediction -0.14; small-star prediction 0.
   unclear (22): mean r = -0.043 +/- 0.019; missing-light prediction -0.12 (and the 4% parallax shift alone predicts about -0.03).
   Best single case: Gaia DR3 2914653940525697792 (G 11.9, D_solar 0.80, [Fe/H] +0.13, S/N 75): r = +0.03 +/- 0.07 against -0.22 predicted for missing light. It is compact.
5. The two stars named in advance: 4707021274353786112 r = -0.15 (sigma 0.07-0.08; only D_solar 0.38 on the census yardstick, so not a TYC-level star);
   5673611704497251968 r = -0.12 (sigma 0.11; DR4 moves it 4% farther; GALAH flags its metal content). Neither decides anything.

Verdict: the method works, and in GALAH the few clean too-faint near-solar stars read as really compact, not as normal stars with light missing. Grade C for those stars
(explained as small stars, cause of the smallness unknown). GALAH contains none of the five solid TYC-level stars, so this does not test them directly.
Caveats: post hoc selection; N = 3 strictly clean; logg_spec has metal-dependent offsets (0.3-0.5 dex low for metal-poor dwarfs), handled only by comparing within cells.
