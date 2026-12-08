"""cnclass: own reader and index set for LAMOST DR10 v2.0 LRS spectra. Read FITS only under python3 -I.
Index = -2.5 log10( mean band flux / weighted mean continuum flux ), mean over good pixels (IVAR > 0 and ANDMASK == 0),
rest frame from the header redshift, vacuum -> air (Morton 2000 / IAU). Errors: analytic propagation of IVAR.
Frozen before Stage 1 measurement (see CRITERIA.md)."""
import os, numpy as np, warnings
from astropy.io import fits
warnings.filterwarnings("ignore")
RAWDIRS = ["./raw/lrs",
           "WORKDIR/bluecheck/data/raw/lrs",
           "WORKDIR/_lead/bluehand/raw"]
C = 299792.458
def vac2air(w):
    s2 = (1e4 / w) ** 2
    return w / (1 + 0.0000834254 + 0.02406147 / (130 - s2) + 0.00015998 / (38.9 - s2))
def path(ob):
    for d in RAWDIRS:
        p = os.path.join(d, f"{int(ob)}.fits.gz")
        if os.path.exists(p) and os.path.getsize(p) > 20000: return p
    return None
def read(ob):
    p = path(ob)
    if p is None: return None
    with fits.open(p) as h:
        hd = h[0].header; d = h[1].data
        w = np.ravel(d["WAVELENGTH"]).astype(float); f = np.ravel(d["FLUX"]).astype(float)
        iv = np.ravel(d["IVAR"]).astype(float); am = np.ravel(d["ANDMASK"]).astype(np.int64)
        z = hd.get("Z"); meta = dict(z=z, z_err=hd.get("Z_ERR"), snru=hd.get("SNRU"), snrg=hd.get("SNRG"), snrr=hd.get("SNRR"),
                                    planid=hd.get("PLANID"), spid=hd.get("SPID"), fiberid=hd.get("FIBERID"), mjd=hd.get("MJD"),
                                    lmjd=hd.get("LMJD"), subclass=hd.get("SUBCLASS"), vacuum=hd.get("VACUUM"))
    zz = z if (z is not None and np.isfinite(z) and abs(z) < 0.003) else 0.0
    wr = w / (1 + zz)
    if meta["vacuum"] in (True, "T", 1, None): wr = vac2air(wr)
    ok = (iv > 0) & np.isfinite(f) & (am == 0)
    meta["rv"] = zz * C if zz != 0.0 else np.nan
    return wr, f, iv, ok, meta
IDX = {
    # primary CN 3883 (Harbeck, Smith & Grebel 2003 S(3839) windows)
    "CN3883": dict(band=[(3861, 3884)], cont=[(3894, 3910)], wts=[1.0]),
    # CN 3883 band-head step (sharp red edge of the (0,0) head)
    "CN3883head": dict(band=[(3872, 3882)], cont=[(3885, 3893)], wts=[1.0]),
    # CN 4216: S(4142) Harbeck et al. 2003 and a head step
    "CN4216": dict(band=[(4120, 4216)], cont=[(4055, 4080), (4240, 4280)], wts=[0.4, 0.6]),
    "CN4216head": dict(band=[(4200, 4215)], cont=[(4217, 4232)], wts=[1.0]),
    # CH G band (Harbeck et al. 2003)
    "CH4300": dict(band=[(4285, 4315)], cont=[(4240, 4280), (4390, 4460)], wts=[0.5, 0.5]),
    # Ca II K core and broad H+K
    "CaK": dict(band=[(3927.7, 3939.7)], cont=[(3903, 3923), (4000, 4020)], wts=[0.5, 0.5]),
    "HK": dict(band=[(3910, 4020)], cont=[(4020, 4130)], wts=[1.0]),
    # Sr II 4077
    "SrII4077": dict(band=[(4074.5, 4080.5)], cont=[(4064, 4070), (4084, 4090)], wts=[0.5, 0.5]),
    # Ba II 4554 (blended at R~1800)
    "BaII4554": dict(band=[(4550.0, 4558.0)], cont=[(4536.0, 4545.0), (4560.0, 4568.0)], wts=[0.5, 0.5]),
    # C2: Lick C2_4668 (Swan Delta v=+1) and a Swan 5165 index blueward of the (0,0) head, avoiding Mg b
    "C2_4668": dict(band=[(4634.0, 4720.25)], cont=[(4611.5, 4630.25), (4742.75, 4756.5)], wts=[0.5, 0.5]),
    "C2_5165": dict(band=[(5130, 5164)], cont=[(5070, 5120)], wts=[1.0]),
    # Mg b, Mg2 (Lick), Na D (Lick), iron blends Fe5270, Fe5335 (Lick)
    "Mgb": dict(band=[(5160.125, 5192.625)], cont=[(5142.625, 5161.375), (5191.375, 5206.375)], wts=[0.5, 0.5]),
    "Mg2": dict(band=[(5154.125, 5196.625)], cont=[(4895.125, 4957.625), (5301.125, 5366.125)], wts=[0.5, 0.5]),
    "NaD": dict(band=[(5876.875, 5909.375)], cont=[(5860.625, 5875.625), (5922.125, 5948.125)], wts=[0.5, 0.5]),
    "Fe5270": dict(band=[(5245.65, 5285.65)], cont=[(5233.15, 5248.15), (5285.65, 5318.15)], wts=[0.5, 0.5]),
    "Fe5335": dict(band=[(5312.125, 5352.125)], cont=[(5304.625, 5315.875), (5353.375, 5363.375)], wts=[0.5, 0.5]),
    # H alpha (core + wings) and H beta
    "Halpha": dict(band=[(6554, 6572)], cont=[(6520, 6540), (6580, 6600)], wts=[0.5, 0.5]),
    "Hbeta": dict(band=[(4848, 4877)], cont=[(4827, 4847), (4877, 4892)], wts=[0.5, 0.5]),
}
def _mean(w, f, iv, ok, lo, hi):
    m = (w >= lo) & (w <= hi)
    if m.sum() < 3: return np.nan, np.nan
    mm = m & ok
    if mm.sum() < 0.8 * m.sum(): return np.nan, np.nan
    n = mm.sum()
    return f[mm].mean(), np.sqrt((1.0 / iv[mm]).sum()) / n
def index(w, f, iv, ok, name):
    d = IDX[name]
    b = [_mean(w, f, iv, ok, lo, hi) for lo, hi in d["band"]]
    c = [_mean(w, f, iv, ok, lo, hi) for lo, hi in d["cont"]]
    fb = np.mean([x[0] for x in b]); eb = np.sqrt(np.sum([x[1] ** 2 for x in b])) / len(b)
    wts = np.array(d["wts"]); fc = np.dot(wts, [x[0] for x in c]); ec = np.sqrt(np.sum((wts * np.array([x[1] for x in c])) ** 2))
    if not np.isfinite(fb + fc) or fb <= 0 or fc <= 0: return np.nan, np.nan
    return -2.5 * np.log10(fb / fc), 1.0857 * np.hypot(eb / fb, ec / fc)
def measure(ob):
    r = read(ob)
    if r is None: return None
    w, f, iv, ok, meta = r
    out = dict(spec=int(ob), rv=meta["rv"], snru=meta["snru"], snrg=meta["snrg"], planid=meta["planid"], spid=meta["spid"], fiberid=meta["fiberid"], lmjd=meta["lmjd"])
    for k in IDX:
        v, e = index(w, f, iv, ok, k); out[k] = v; out[k + "_e"] = e
    # blue S/N per pixel near 3880 A
    m = (w > 3860) & (w < 3910) & ok
    out["snr3880"] = float(np.median(f[m] * np.sqrt(iv[m]))) if m.sum() > 5 else np.nan
    return out
