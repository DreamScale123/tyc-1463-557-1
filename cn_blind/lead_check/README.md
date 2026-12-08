# Check of the blind count against the first census (8 Dec 2026)

"Agent" below is the blind second analysis in the parent folder; "my" is the project lead's own re-measurement.

Agent result: 13 of 129 too-faint dwarfs CN-strong (z > 4) against 7 of 2,545 Teff-matched normals (p 2.5e-13);
colour matching 12 of 129 against 5 of 2,555; [Fe/H] > -0.2: 10 of 12 against 1 of 215 (split found after the main
count); switches on at 0.75 mag (at most 2 of ~290 in each shallower bin). Criteria frozen 16:52 UTC before any
too-faint spectrum was downloaded (sha256 in its LOG.md).

My checks:
1. Recount from its members.csv / normals.csv: 129 usable, 13 with z > 4; 12 with [Fe/H] > -0.2 of which 10 strong;
   117 at -0.4..-0.2 of which 3. Agrees.
2. My own measurement on its raw spectra (`mycn.py`; medians not means, different windows 3862-3884 / 3895-3912, no
   model: each star against its own matched normals, robust sigma of the normals' offsets 0.034 mag): z > 4 in 13 of 128
   too-faint against 7 of 2,545 normals (Fisher p 2.2e-13); the SAME 13 stars; z > 5: 12 against 5. Near-solar 10 of 12.
   Ca K with the same recipe: 1 of 128, and the CN-strong stars' median z is -0.5. Table: `my_cn_check.csv`.
3. Cross-match with the first census (`cn_census/members.csv`, 27 members + 7 edge): 9 of the blind 13 are in it (8 members,
   1 edge member); 4 are new (1443899667691528192, 3250799865182627584, 3272792090603037056, 3743222882190533248).
   Every first-census star that passed the blind cuts was CN-strong again (9 of 9; z 6.3-27.3 against 6.0-22.2 before).
   The other 19 members never entered the blind sample: 9 fall at 0.50-0.74 mag on its ridge (it has no metallicity
   term, and these are mostly metal-rich), 8 fail its blue S/N floor (snru < 10), 1 has [Fe/H] -0.400, and 3 fail its
   DR4 flags (2 acceleration solutions the first census already listed; 2860377030053811200 has an "OrbitalAlternative"
   two-body solution, period 3.19 d, significance 5.7, which its DR4 radial velocities (amplitude 3.2 km/s over 31
   transits) do not support).
4. The two near-solar too-faint stars that are NOT CN-strong: 658298094249747968 (z 3.0, just under the cut; RV change
   20 km/s) and 948262361583467136 (a catalogued eclipsing binary, CRTS J072136.0+403327).
5. Why 13 of 129 here and 19 of 22 before: the blind ridge is a plain colour-magnitude line, so 117 of its 129 are
   mildly metal-poor dwarfs (-0.4 to -0.2) that sit below it for the ordinary reason; among those only 3 are CN-strong.
   At [Fe/H] > -0.2 the rates agree (10 of 12 = 83%; first census 19 of 22 = 86%).

Verdict: reproduced. "Derived twice, independently" is now true of the CN excess. Weak points to carry: 13 stars;
the metallicity split is post hoc in the blind run; only 4 of the 13 have a repeat spectrum (3 of 4 repeat).
