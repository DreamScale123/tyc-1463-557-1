# ONE-phase Gaia query: DR4 astrometry/photometry for candidate + control stars (upload of DR3 ids), via dr3_neighbourhood.
import requests, time, re, sys, pandas as pd, numpy as np, io
D="."
TAP="https://gea.esac.esa.int/tap-server/tap"
H={"User-Agent":"astro-archive-client/1.0"}
s=pd.read_pickle(f"{D}/work/presel.pkl")
rng=np.random.default_rng(12345)
a=s[s.depth3>=0.5].sid
norm=s[s.depth3.abs()<0.25].sid; b=norm.sample(5000,random_state=1)
mid=s[(s.depth3>=0.25)&(s.depth3<0.5)].sid; c=mid.sample(3000,random_state=2)
ids=pd.Series(pd.concat([a,b,c]).unique(),name="sid")
pass
print("upload",len(ids),flush=True)
q="""select u.sid, n.source_id as sid4, n.angular_distance, n.magnitude_difference, n.probable_match,
g.parallax, g.parallax_error, g.ruwe, g.ipd_frac_multi_peak, g.phot_g_mean_mag, g.phot_bp_mean_mag, g.phot_rp_mean_mag, g.bp_rp,
g.astrometry_origin, g.unreliable_astrometry, g.astrometric_params, g.blended, g.astrometric_primary_flag,
g.rv_renormalised_gof, g.fraction_double_lined, g.rv_assumed_sb2, g.radial_velocity, g.radial_velocity_error, g.rv_nb_transits,
g.teff, g.logg, g.mh, g.ebpminrp, g.ag, g.phot_variable_flag, g.tentative_parallax_bias
from tap_upload.up as u join gaiadr4.dr3_neighbourhood as n on n.dr3_source_id=u.sid
join gaiadr4.gaia_source as g on g.source_id=n.source_id"""
def job(q, upload_csv, out):
    sess=requests.Session(); sess.headers.update(H)
    files={"up":("up.xml",open(upload_csv,"rb"),"application/x-votable+xml")} if upload_csv else None
    data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",PHASE="RUN",QUERY=q)
    if upload_csv: data["UPLOAD"]="up,param:up"
    r=sess.post(f"{TAP}/async",data=data,files=files,timeout=300,allow_redirects=False)
    loc=r.headers.get("Location")
    if not loc: raise RuntimeError(f"submit {r.status_code} {r.text[:400]}")
    loc=loc.replace("http://","https://"); print(loc,flush=True); t0=time.time()
    while True:
        ph=sess.get(f"{loc}/phase",timeout=60).text.strip()
        if ph in ("COMPLETED","ERROR","ABORTED"): break
        if time.time()-t0>1500: raise TimeoutError(loc)
        time.sleep(10)
    if ph!="COMPLETED":
        raise RuntimeError(re.sub(r"<[^>]+>"," ",sess.get(f"{loc}/error",timeout=60).text)[:600])
    with sess.get(f"{loc}/results/result",timeout=600) as rr:
        rr.raise_for_status(); open(out,"wb").write(rr.content)
    print("done",time.time()-t0,flush=True)
for attempt in range(2):
    try:
        job(q,f"{D}/work/dr4_upload_ids.xml",f"{D}/work/dr4_main.csv"); break
    except Exception as e:
        print("FAIL",attempt,repr(e)[:500],flush=True); time.sleep([30,60,120][attempt])
