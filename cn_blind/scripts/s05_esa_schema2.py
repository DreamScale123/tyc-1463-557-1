import requests
TAP="https://gea.esac.esa.int/tap-server/tap/sync"
q="select t.table_name, t.description from tap_schema.tables as t where t.table_name like 'gaiadr4.nss%'"
r=requests.post(TAP,data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",QUERY=q),headers={"User-Agent":"astro-archive-client/1.0"},timeout=180)
print(r.status_code); print(r.text[:3000])
