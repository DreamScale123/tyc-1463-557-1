"""2MASS (II/246) and AllWISE (II/328) photometry for the five stars from VizieR (Harvard mirror)."""
import sys, json
sys.path.insert(0, "recheck/abundances/code")
import net
from vz_parse import parse

B = "recheck/abundances"
STARS = {"T": (206.4468, 18.2512), "S1": (139.6043, 43.5031), "S2": (18.6927, 37.877),
         "S3": (2.8407, -44.6289), "S4": (21.8701, -24.0633)}
out = {}
for s, (ra, de) in STARS.items():
    out[s] = {}
    for src, cols in [("II/246/out", "Jmag,e_Jmag,Hmag,e_Hmag,Kmag,e_Kmag,Qflg,Cflg"),
                      ("II/328/allwise", "W1mag,e_W1mag,W2mag,e_W2mag,W3mag,e_W3mag,W4mag,e_W4mag,ccf,ex,qph")]:
        txt = net.vizier(src, cols="_r," + cols, extra={"-c": f"{ra}{de:+.4f}", "-c.rs": "4", "-sort": "_r"})
        t = [r for tt in parse(txt) for r in tt["rows"]]
        out[s][src] = t[0] if t else None
        print(s, src, t[0] if t else None)
json.dump(out, open(f"{B}/q/phot.json", "w"), indent=1)
