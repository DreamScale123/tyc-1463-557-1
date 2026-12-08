# SEALED until your Part A is written. Claims of the first pass (abundances, models, classes), to compare against.

Stars: T = Gaia DR3 1247688175582546688; S1 = 817780125554614912; S2 = 369906845803082880;
S3 = 4991372058087030144; S4 = 5040370900425205760.

A1. LAMOST medium-resolution neural-network (CNN) abundances, against matched controls of normal luminosity:
    S1 [C/Fe] +0.268 (4 epochs, 0.24-0.31; control median +0.026; 100th percentile), [N/Fe] +0.428 (99.5th);
    S2 [C/Fe] +0.219 (100th), [N/Fe] +0.513 (100th);
    T  [C/Fe] +0.059 (58th), [N/Fe] +0.170 (87th).
A2. SDSS-V DR19 for S1 (one APOGEE visit, MJD 60013, S/N 124):
    ASPCAP: Teff 5756, log g 4.366, [M/H] -0.182, v sin i 1.51 km/s; C_H +0.256 +/- 0.033, N_H +0.651 +/- 0.016,
    FE_H -0.183, O_H -0.216, CE_H -0.350, NA_H +0.518. AstroNN: [C/H] +0.165, [N/H] +0.384, [Fe/H] -0.075.
    Control (same release and telescope, Teff 5600-5900, log g 4.1-4.6, [M/H] -0.35 to 0, S/N > 80, not flagged
    bad; 5,775 stars): S1 percentile [C/Fe] 100.0 (one control star at or above S1), [N/Fe] 99.2, [Ce/Fe] 35.7,
    [O/Fe] about 35, [Na/Fe] 97.0. AstroNN: [C/Fe] 99.9, [N/Fe] 99.3.
    Stated caveats: C and N are not zero-point corrected in DR19; AstroNN is trained on ASPCAP labels and reads
    the same spectrum; C comes from CO and N from CN lines, both weak at 5,750 K.
    Wording: "S1 reads high in C and N in two independent survey spectra, LAMOST ([C/Fe] +0.27, [N/Fe] +0.43) and
    SDSS-V APOGEE (both above 99% of some 5,500 comparison dwarfs), with O and Ce normal. S2 reads the same in
    LAMOST; TYC 1463-557-1 is normal."
A3. Of 90 star-quantity tests, 21 outliers (1.8 expected by chance); 17 put down to low-quality values or pipeline
    trends; left unexplained: C and N in S1 and S2.
A4. Ordinary sub-luminous (metal-poor) stars read LOWER in C and N in the same LAMOST catalogue, so the excess is
    not a generic artefact of being below the main sequence.
A5. S1 line broadening (Gaia vbroad) 9.3 km/s, 37th percentile: no spin-up.
A6. Radii from Gaia luminosity and spectroscopic Teff: T 0.68 Rsun (L 0.42 Lsun, 5,640 K); S1 0.72 (0.53, 5,807);
    S2 0.65 (0.39, 5,652); S3 0.71 (0.46, 5,626); S4 0.74 (0.47, 5,548).
A7. Surface gravity each reading predicts for T: normal mass (0.9 Msun) at the small radius 4.73; helium-rich star
    of about 0.5 Msun 4.47-4.52; stripped 0.3 Msun 4.25; pre-ELM 0.18 Msun 4.03; normal star with a wrong
    distance 4.35-4.45.
A8. A helium-rich single star needs Y = 0.43-0.52 (linear extrapolation of Dartmouth helium-enhanced isochrones
    beyond their Y = 0.40), mass 0.46-0.63 Msun. Most helium-rich known populations: Y about 0.40.
    Wording: "A helium-rich single star needs Y ~ 0.45-0.5, above any known population."
A9. Class verdicts. Excluded: pre-ELM / proto-He white dwarf; stripped He-core star from stable RGB transfer;
    sub-subgiant / RS CVn; blue lurker / blue-straggler accretor; Ba dwarf / CH subgiant / CEMP-s (known class);
    main-sequence + white-dwarf binary; surviving SN Ia donor; metal-poor halo subdwarf.
    Disfavoured: merger product; helium-rich star. Allowed: parallax or flux fault (no mechanism known);
    pipeline artefact behind C and N.
    Wording: "Without a companion the known post-mass-transfer classes do not fit (stripped and pre-ELM stars,
    sub-subgiants, blue lurkers, Ba dwarfs, MS + WD pairs), and no merger channel is known to leave a star below
    the sequence."
A10. The pattern (C and N both up, O and Ce normal) is neither the carbon-star pattern (s-process up) nor the
    CN-cycled pattern (N up, C down).
