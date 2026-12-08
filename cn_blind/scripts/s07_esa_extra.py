# Same ESA phase: DR4 NSS table membership for all uploaded DR4 ids, and DR3 spot-check of 20 random catalogue stars.
import requests, time, re, pandas as pd, numpy as np
from astropy.table import Table
D="."
TAP="https://gea.esac.esa.int/tap-server/tap"; H={"User-Agent":"astro-archive-client/1.0"}
def job(q, upload, out):
    sess=requests.Session(); sess.headers.update(H)
    data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",PHASE="RUN",QUERY=q); files=None
    if upload: data["UPLOAD"]="up,param:up"; files={"up":("up.xml",open(upload,"rb"),"application/x-votable+xml")}
    r=sess.post(f"{TAP}/async",data=data,files=files,timeout=300,allow_redirects=False)
    loc=r.headers.get("Location")
    if not loc: raise RuntimeError(f"submit {r.status_code} {r.text[:400]}")
    loc=loc.replace("http://","https://"); t0=time.time()
    while True:
        ph=sess.get(f"{loc}/phase",timeout=60).text.strip()
        if ph in ("COMPLETED","ERROR","ABORTED"): break
        if time.time()-t0>900: raise TimeoutError(loc)
        time.sleep(5)
    if ph!="COMPLETED": raise RuntimeError(re.sub(r"<[^>]+>"," ",sess.get(f"{loc}/error",timeout=60).text)[:600])
    with sess.get(f"{loc}/results/result",timeout=600) as rr:
        rr.raise_for_status(); open(out,"wb").write(rr.content)
    print("done",out,time.time()-t0,flush=True)
g=pd.read_csv(f"{D}/work/dr4_main.csv")
Table({"sid4":g.sid4.unique().astype(np.int64)}).write(f"{D}/work/dr4_ids4.xml",format="votable",overwrite=True)
for tab in ["nss_two_body_orbit","nss_non_linear_spectro","nss_acceleration_astro"]:
    try: job(f"select u.sid4, t.* from tap_upload.up as u join gaiadr4.{tab} as t on t.source_id=u.sid4", f"{D}/work/dr4_ids4.xml", f"{D}/work/dr4_{tab}.csv")
    except Exception as e: print("FAIL",tab,repr(e)[:400],flush=True)
st=pd.read_pickle(f"{D}/work/stars.pkl").sample(20,random_state=7)
st[["sid","ra","dec","b","G","BP","RP","bprp","plx","plx_err","ruwe","ipd","nss","plx4","plx4_err","ruwe4"]].to_csv(f"{D}/work/spot20_table.csv",index=False)
ids=",".join(str(int(x)) for x in st.sid)
try: job(f"select source_id, ra, dec, b, phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag, bp_rp, parallax, parallax_error, ruwe, ipd_frac_multi_peak, non_single_star from gaiadr3.gaia_source where source_id in ({ids})", None, f"{D}/work/spot20_gaiadr3.csv")
except Exception as e: print("FAIL dr3",repr(e)[:400],flush=True)
# DR4 values for the same 20 (to check plx4 column where present)
try: job(f"select n.dr3_source_id, n.source_id, g.parallax, g.parallax_error, g.ruwe from gaiadr4.dr3_neighbourhood as n join gaiadr4.gaia_source as g on g.source_id=n.source_id where n.dr3_source_id in ({ids})", None, f"{D}/work/spot20_gaiadr4.csv")
except Exception as e: print("FAIL dr4spot",repr(e)[:400],flush=True)
