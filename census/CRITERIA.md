# All-Gaia census of TYC 1463-557-1-like stars. Written 12:50Z 7 Dec, before the query result was opened.

Question: with no ground-based spectroscopic survey involved, how many clean Sun-like stars within 300 pc sit as far
below the main sequence as TYC 1463-557-1 (T) with near-solar metal content, and do they cluster at ecliptic
latitude 25-30 deg (the post-hoc pattern from the LAMOST census)?

Sample (query.adql): Gaia DR3, parallax > 3.3333 mas, parallax S/N > 50, 0.65 <= BP-RP <= 1.00, RUWE < 1.4, G < 14,
left-joined to astrophysical_parameters (GSP-Spec from Gaia's own RVS spectra).
Clean: RUWE < 1.2, non_single_star = 0, ipd_frac_multi_peak <= 2, ipd_gof_harmonic_amplitude < 0.1, |C*| < 0.03,
duplicated_source false, |b| > 20 deg.
Metal content: mh_gspspec with the first 13 characters of flags_gspspec all '0' and (upper - lower)/2 < 0.2 dex.
Ridge: M_G = quintic(BP-RP) + a [M/H] + b [M/H]^2 fitted to the clean stars with good metal content, 3-sigma clipped
twice. D = M_G - ridge (positive = too faint).
Flag: D >= 0.70 mag, [M/H] > -0.5, clean. (0.70, not 0.87, because the metal scale differs from LAMOST's.)
Positive control: T (Gaia DR3 1247688175582546688) must be flagged; if it is not, the census is blind and I say so.
S1 and S2 are reported whether or not they have good GSP-Spec values.
Recovery: dim random clean stars by 0.87 mag and count the share flagged.
Follow-up of flagged stars: tangential speed (halo stars > 150 km/s are set aside), DR4/DR3 parallax ratio
(within 3%), DR4 RUWE and non-single flag, GSP-Spec gravity, whether already in LAMOST/APOGEE/GALAH.

Tests fixed now:
1. Rate = flagged-and-surviving / clean stars with good metal content, compared with the LAMOST census
   (1.6 per 10^4, 95% 0.3-4.7).
2. Ecliptic latitude: share of surviving flagged stars with 25 <= |beta| < 30 against the share of the clean parent
   sample in that band; one-sided binomial p. T is excluded from this test (it defined the band).
   Secondary, reported but not used for a verdict: the narrower band 26-28 deg.
3. Shape of the faint tail: number of clean near-solar stars with D in 0.5-0.7, 0.7-0.9, 0.9-1.1, > 1.1 mag. A separate
   clump near 0.87 would point to a distinct kind of star; a smoothly falling tail would point to errors.
What each outcome means: many flagged stars spread over all latitudes = a real, if rare, kind of star.
Flagged stars concentrated at 25-30 deg = something tied to how Gaia scans. T alone = no population in Gaia's own
spectroscopy, and the LAMOST look-alikes need another look.

## Amendments, 14:15Z 7 Dec. Made after a test run on the first third of the sky (chunks 0-7), where I saw:
the positive control T fail the metal-content flag rule; a ridge scatter of 0.34 mag; and 8 flagged stars, none of them
T, most with GSP-Spec temperatures 300-600 K hotter than their colour. These are post-hoc changes and are reported as such.
A1. Flag rule relaxed: each of the first 13 characters of flags_gspspec must be '0' or '1', and the 8th (extrapolation)
    must be '0'. Reason: T has vbroadM = 1 and fluxNoise = 1; under the original rule the census cannot see the one star
    it must see. Uncertainty limit stays 0.2 dex.
A2. The GSP-Spec temperature must agree with the colour: within 250 K of the sample's median teff_gspspec at that BP-RP.
    Reason: RVS spectra trade temperature against metal content; a star read too hot is also read too metal-rich, which
    inflates its predicted brightness and fakes a deficit.
A3. Ridge fitted on unevolved stars only: after a first pass, stars more than 0.5 mag brighter than the ridge are left
    out of the fit (they stay in the sample). Reason: subgiants widened the scatter.
The flag threshold (D >= 0.70, [M/H] > -0.5), the clean cuts and the ecliptic test are unchanged.
The original-rule result is kept and reported next to the amended one.
