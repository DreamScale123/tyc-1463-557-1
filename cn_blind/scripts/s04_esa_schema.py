import requests, sys
TAP="https://gea.esac.esa.int/tap-server/tap/sync"
q="select table_name, column_name, datatype, unit, description from tap_schema.columns where table_name in ('gaiadr4.gaia_source','gaiadr4.dr3_neighbourhood')"
r=requests.post(TAP,data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",QUERY=q),headers={"User-Agent":"astro-archive-client/1.0"},timeout=180)
print(r.status_code, len(r.content))
open("./work/dr4_schema.csv","wb").write(r.content)
