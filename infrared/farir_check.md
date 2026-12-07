# Far-infrared / microwave check for cold waste heat (lead, 2026-12-07 ~08:40Z)

Question: could stored or cold-radiated energy hide the waste heat of a screen taking half the light of TYC 1463-557-1?

Catalogue cone searches at TYC 1463-557-1 (206.4468585, +18.2510571), S1 (139.604266, +43.503143), S2 (18.692724, +37.876997):
IRAS PSC (II/125, 90"), IRAS FSC (II/156A, 90"), AKARI FIS (II/298, 60"), AKARI IRC (II/297, 20"), Planck PCCS2 (J/A+A/594/A26, 300"): no source at any of the three.
Positive control: each catalogue returns 2-63 sources within 2 degrees of each position. Herschel point-source catalogues also empty, but Herschel coverage of the positions is not established, so not used.
AllWISE at TYC: W1 9.162, W2 9.200, W3 9.161 +- 0.032, W4 8.724 +- 0.383 (S/N 2.8): no excess.

Limits for TYC (d = 99.0 pc; missing power if a normal-size star = 0.53 Lsun = 2.0e26 W; blackbody radiator; catalogue depths:
IRAS FSC 0.2 Jy at 25 and 60 um, 1.0 Jy at 100 um; AKARI 0.55 Jy at 90 um, 1.4 Jy at 140 um; Planck PCCS2 90% completeness 0.8 / 0.55 / 0.3 Jy at 350 / 550 / 850 um;
WISE W3 excess < 0.7 mJy, W4 excess < 3 mJy):

T (K)   max share of missing power   band            radius of a sphere radiating all of it (AU)
10      0.21%                        Planck 850 um   1128
15      0.51%                        Planck 850 um   501
20      0.98%                        Planck 350 um   282
25      1.47%                        Planck 350 um   181
30      1.75%                        AKARI 90 um     125
40      1.16%                        IRAS 60 um      71
50      0.85%                        IRAS 60 um      45
75      0.16%                        WISE W4         20
100     0.06%                        WISE W4         11
150     0.03%                        WISE W4         5.0
200-800 0.01-0.04%                   WISE W3         2.8-0.2
1200    0.11%                        WISE W3         0.1

Caveats: blackbody assumed; catalogue completeness figures are survey-wide values, not measured at these positions; no forced photometry on the maps.
Script: farir_check.py
