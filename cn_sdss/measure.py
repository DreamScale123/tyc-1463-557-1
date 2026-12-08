#!/usr/bin/env python3
"""Measure cnclass-style indices on SDSS spec-lite files. Usage: python3 -I measure.py <dir with spec-*.fits> <list.csv> [...] > meas.csv
Reads FITS only (untrusted downloads: run with -I, script kept outside the download directory)."""
import sys, os, numpy as np, pandas as pd, warnings
from astropy.io import fits
warnings.filterwarnings("ignore")
C = 299792.458
IDX = {
    "CN3883": dict(band=[(3861, 3884)], cont=[(3894, 3910)], wts=[1.0]),
    "CN3883head": dict(band=[(3872, 3882)], cont=[(3885, 3893)], wts=[1.0]),
    "CN4216": dict(band=[(4120, 4216)], cont=[(4055, 4080), (4240, 4280)], wts=[0.4, 0.6]),
    "CH4300": dict(band=[(4285, 4315)], cont=[(4240, 4280), (4390, 4460)], wts=[0.5, 0.5]),
    "CaK": dict(band=[(3927.7, 3939.7)], cont=[(3903, 3923), (4000, 4020)], wts=[0.5, 0.5]),
    "Mgb": dict(band=[(5160.125, 5192.625)], cont=[(5142.625, 5161.375), (5191.375, 5206.375)], wts=[0.5, 0.5]),
    "NaD": dict(band=[(5876.875, 5909.375)], cont=[(5860.625, 5875.625), (5922.125, 5948.125)], wts=[0.5, 0.5]),
    "Fe5270": dict(band=[(5245.65, 5285.65)], cont=[(5233.15, 5248.15), (5285.65, 5318.15)], wts=[0.5, 0.5]),
    "Fe5335": dict(band=[(5312.125, 5352.125)], cont=[(5304.625, 5315.875), (5353.375, 5363.375)], wts=[0.5, 0.5]),
    "Hbeta": dict(band=[(4848, 4877)], cont=[(4827, 4847), (4877, 4892)], wts=[0.5, 0.5]),
}
def vac2air(w):
    s2 = (1e4 / w) ** 2
    return w / (1 + 0.0000834254 + 0.02406147 / (130 - s2) + 0.00015998 / (38.9 - s2))
def mean(w, f, iv, ok, lo, hi):
    m = (w >= lo) & (w <= hi)
    if m.sum() < 3: return np.nan, np.nan
    mm = m & ok
    if mm.sum() < 0.8 * m.sum(): return np.nan, np.nan
    return f[mm].mean(), np.sqrt((1.0 / iv[mm]).sum()) / mm.sum()
def index(w, f, iv, ok, name):
    d = IDX[name]
    b = [mean(w, f, iv, ok, lo, hi) for lo, hi in d["band"]]
    c = [mean(w, f, iv, ok, lo, hi) for lo, hi in d["cont"]]
    if any(not np.isfinite(x[0]) for x in b + c): return np.nan, np.nan
    fb, eb = b[0]
    fc = sum(wt * x[0] for wt, x in zip(d["wts"], c)); ec = np.sqrt(sum((wt * x[1]) ** 2 for wt, x in zip(d["wts"], c)))
    if fb <= 0 or fc <= 0: return np.nan, np.nan
    return -2.5 * np.log10(fb / fc), 1.0857 * np.hypot(eb / fb, ec / fc)
D = sys.argv[1]
lst = pd.concat([pd.read_csv(f, comment="#") for f in sys.argv[2:]]).drop_duplicates("specObjID")
rows = []
for r in lst.itertuples():
    p = os.path.join(D, f"spec-{int(r.plate):04d}-{int(r.mjd)}-{int(r.fiberID):04d}.fits")
    if not os.path.exists(p): continue
    try:
        with fits.open(p) as h:
            t = h[1].data
            w = 10 ** t["loglam"].astype(float); f = t["flux"].astype(float); iv = t["ivar"].astype(float); am = t["and_mask"].astype(np.int64)
            z = float(h[2].data["Z"][0])
    except Exception as e:
        continue
    rv = r.ELODIERVFINAL if np.isfinite(r.ELODIERVFINAL) and abs(r.ELODIERVFINAL) < 900 and r.ELODIERVFINAL != -9999 else z * C
    wr = vac2air(w) / (1 + rv / C)
    ok = (iv > 0) & np.isfinite(f) & (am == 0)
    o = dict(specObjID=r.specObjID, plate=r.plate, mjd=r.mjd, fiber=r.fiberID, teff=r.TEFFADOP, logg=r.LOGGADOP, feh=r.FEHADOP, snr=r.SNR, rv=rv, zpipe=z * C,
             wmin=float(wr.min()), snr_3900=float(np.nanmedian((f * np.sqrt(iv))[(wr > 3860) & (wr < 3910) & ok])) if ((wr > 3860) & (wr < 3910) & ok).sum() > 5 else np.nan)
    for k in IDX:
        o[k], o[k + "_e"] = index(wr, f, iv, ok, k)
    rows.append(o)
pd.DataFrame(rows).to_csv(sys.stdout, index=False)
