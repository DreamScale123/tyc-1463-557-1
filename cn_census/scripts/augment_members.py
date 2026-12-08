"""POST HOC (10:06 UTC): add DR4 (astrometry origin, NSS-aware parallax, D4) and GALEX/WISE residuals (out/uvir.csv) to members.csv.
Idempotent: drops the added columns before re-adding."""
import pandas as pd
W = "."
ADD = ["astrometry_origin", "plx4b", "D4", "NUV_G_res", "G_W1_res", "W1_W2_res"]
m = pd.read_csv(f"{W}/members.csv"); m = m[[c for c in m.columns if c not in ADD]]
d4 = pd.read_csv(f"{W}/out/FA_dr4b.csv").set_index("sid")[["astrometry_origin", "plx4b", "D4"]]
uv = pd.read_csv(f"{W}/out/uvir.csv", index_col=0)[["NUV_G_res", "G_W1_res", "W1_W2_res"]]
m = m.join(d4, on="gaia_dr3").join(uv, on="gaia_dr3")
m.round(4).to_csv(f"{W}/members.csv", index=False)
print(m[["gaia_dr3", "kind", "D_star", "D4", "astrometry_origin", "CN3883_d", "NUV_G_res", "G_W1_res", "W1_W2_res"]].round(3).to_string())
