# S1: abundances from SDSS-V DR19 ASPCAP, with a control sample

Read from the public SDSS DR19 catalogue (SkyServer) on 7 December 2026 by an AI agent. One retrieval; not
re-derived a second time. "My note" below is that agent's own remark.

S1 (Gaia DR3 817780125554614912, sdss_id 57187273): SDSS DR19 astra 0.6.0 ASPCAP, SkyServer table aspcap_apogee_star, read 7 Dec 2026.
Spectrum: 1 APOGEE visit (MJD 60013, apo25m), S/N 124, grid apo25m_b_GKd.

PART 1: S1, every ASPCAP abundance ([X/H] +/- error; [X/Fe] = X_H - FE_H, both from the catalogue)
  C   +0.256 +/-0.033  [C/Fe] +0.439     Na  +0.518 +/-0.013  [Na/Fe] +0.702
  C I  no value (not run)                Mg  -0.120 +/-0.033  [Mg/Fe] +0.063
  N   +0.651 +/-0.016  [N/Fe] +0.834     Al  -0.145 +/-0.049  [Al/Fe] +0.038
  O   -0.216 +/-0.021  [O/Fe] -0.033     Si  -0.116 +/-0.027  [Si/Fe] +0.067
  Ca  -0.147 +/-0.034  [Ca/Fe] +0.037    Ce  -0.350 +/-0.047  [Ce/Fe] -0.167
  Fe -0.183+/-0.011; P -0.085+/-0.047; S -0.132+/-0.016; K -0.180+/-0.013; Ti -0.397+/-0.033 (Ti II none);
  V -0.421+/-0.050; Cr -0.110+/-0.014; Mn -0.230+/-0.013; Co +0.544+/-0.132; Ni -0.173+/-0.011;
  Cu -0.234+/-0.133; Nd +0.066+/-0.049; C12/C13 0.149+/-0.135.
Atmosphere: Teff 5756+/-42, logg 4.366+/-0.034, [M/H] -0.182+/-0.015, [alpha/M] +0.018+/-0.043,
  [C/M] +0.451+/-0.049, [N/M] +0.831+/-0.067, v_micro 0.32+/-0.29, v sin i 1.51+/-0.06 km/s.
Flags: every element flag = 0 (no upper-limit, grid-edge or Teff/[M/H] warning). result_flags 1568 =
  Teff within one grid step of an edge + v_micro within 1/8 step of the grid edge. flag_warn true, flag_bad false.

PART 2: control
Cuts: Teff 5600-5900, logg 4.1-4.6, m_h_atm -0.35 to 0.0, snr > 80, flag_bad false, S1 removed, best-S/N
spectrum per source. These gave 17,090 sources, more than the aim. The main control (A) keeps only
S1's release and telescope (sdss5, apo25m): 5,775 sources. Percentile = share of control below S1.

             n     2.5%    16%     med     84%    97.5%  |  S1     pct   control >= S1
ASPCAP C/Fe 5575  -0.267  -0.160  -0.068  +0.041  +0.172  | +0.439  100.0    1
ASPCAP N/Fe 5530  -0.484  -0.161  -0.007  +0.176  +0.565  | +0.834   99.2   45
ASPCAP Ce/Fe 5575 -0.850  -0.512  -0.017  +0.296  +0.466  | -0.167   35.7
AstroNN C/Fe 5746 -0.150  -0.105  -0.059  +0.009  +0.102  | +0.241   99.9    5
AstroNN N/Fe 5746 -0.208  -0.110  -0.022  +0.079  +0.286  | +0.460   99.3   41
ASPCAP Na/Fe 5530 -2.265  -0.637  +0.063  +0.333  +0.753  | +0.702   97.0  (extra)

Checks:
- All releases (15,793): C 100.0, N 99.7, Ce 30.1; AstroNN C 100.0, N 99.7.
- Matched to S1 within 100 K, 0.1 dex logg and 0.1 dex [M/H] (1,214, in the aimed size range): C 100.0
  (none >= S1), N 99.2, Ce 33.4; AstroNN C 99.9, N 99.3. [O/Fe] is ordinary (35th percentile).

PART 3: reliability
The DR19 pages make no element-specific statement on N or Ce for warm dwarfs. No control star carries the
"unreliable for this Teff" bit for N or Ce, and S1 passes all five upper-limit tests for C, N and Ce.
The astra 0.6.0 code censors dwarf N and Ce only below 4,250 K.

Notes:
1. C and N are not zero-point shifted in DR19: the code leaves them out of the solar-neighbourhood
   correction, and S1's c_h and n_h equal their raw values. Absolute [C/Fe] and [N/Fe] are therefore not on
   a solar scale. The percentiles are unaffected, because the control is treated the same way.
2. The AstroNN values are not independent: the DR19 docs say AstroNN was trained on ASPCAP DR17 labels, and
   it reads the same spectrum. LAMOST is the independent spectrum.
3. The fit quality is ordinary. The reduced chi-squared for the C and N fits is at the 31st percentile of
   control. 27% of control share S1's v_micro grid-edge flag, and their median [C/Fe] and [N/Fe] match the
   other control stars to within 0.02 dex.
4. Na is weak evidence: the control has a long low tail, and S1's Na fit chi-squared is at the 80th percentile.
5. My note, not from SDSS: in the H band, N comes mainly from CN lines and C from CO, both weak at 5,750 K, so
   one problem with the molecular lines could raise both. The astraStarASPCAP file stores the C and N
   model fits (model_flux_c_h, model_flux_n_h); I did not fetch it.

Sources: sdss.org/dr19/mwm/data/abundances/ ; sdss.org/dr19/mwm/astra/pipelines-in-astra/aspcap/ ;
github.com/sdss/astra tag 0.6.0 (models/aspcap.py, pipelines/aspcap/corrections.py).
The raw rows and the control sample are not in this repository; the cuts above reproduce them from the public table.
