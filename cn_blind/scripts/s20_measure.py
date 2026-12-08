# Measure CN3883 and control indices on LAMOST DR10 spectra. Args: list.csv (obsid,rv) out.csv ; resumable (skips done obsids).
import sys, os, numpy as np, pandas as pd
from astropy.io import fits
D="."; SPEC=f"{D}/raw/spec"
C=299792.458
def a2v(l):
    l=np.asarray(l,float); s2=(1e4/l)**2
    return l*(1+8.34254e-5+2.406147e-2/(130-s2)+1.5998e-4/(38.9-s2))
# S-type indices: name -> (band, cont) in air
SIDX={"CN3883":((3861,3884),(3894,3910)),"FALSE":((4001,4024),(4034,4050)),"CAK":((3926,3941),(3894,3910))}
# Lick: name -> (index, blue, red, type)
LICK={"CN1":((4142.125,4177.125),(4080.125,4117.625),(4244.125,4284.125),"mag"),
      "G4300":((4281.375,4316.375),(4266.375,4282.625),(4318.875,4335.125),"A"),
      "Mgb":((5160.125,5192.625),(5142.625,5161.375),(5191.375,5206.375),"A"),
      "Fe5270":((5245.650,5285.650),(5233.150,5248.150),(5285.650,5318.150),"A"),
      "Fe5335":((5312.125,5352.125),(5304.625,5315.875),(5353.375,5363.375),"A"),
      "NaD":((5876.875,5909.375),(5860.625,5875.625),(5922.125,5948.125),"A")}
def win(w,lo,hi): lo,hi=a2v([lo,hi]); return (w>=lo)&(w<hi)
def measure(path,rv):
    h=fits.open(path,memmap=False); d=h[1].data
    w=d["WAVELENGTH"][0].astype(float); f=d["FLUX"][0].astype(float); iv=d["IVAR"][0].astype(float); am=d["ANDMASK"][0]
    hdr=h[0].header
    if not np.isfinite(rv) or rv<-9000: rv=0.0
    w=w/(1+rv/C)
    good=(iv>0)&(am==0)&np.isfinite(f)
    out={"planid_h":hdr.get("PLANID"),"spid_h":hdr.get("SPID"),"snru_h":hdr.get("SNRU"),"snrg_h":hdr.get("SNRG"),"ra_h":hdr.get("RA"),"dec_h":hdr.get("DEC")}
    for k,(b,c) in SIDX.items():
        mb=win(w,*b); mc=win(w,*c)
        gb=mb&good; gc=mc&good
        fb=gb.sum()/max(mb.sum(),1); fc=gc.sum()/max(mc.sum(),1)
        if gb.sum()<3 or gc.sum()<3: out[k]=np.nan; out[k+"_e"]=np.nan; out[k+"_fgood"]=min(fb,fc); continue
        Fb=f[gb].mean(); Fc=f[gc].mean(); eb=np.sqrt((1/iv[gb]).sum())/gb.sum(); ec=np.sqrt((1/iv[gc]).sum())/gc.sum()
        out[k]=-2.5*np.log10(Fb/Fc) if Fb>0 and Fc>0 else np.nan
        out[k+"_e"]=1.0857*np.sqrt((eb/Fb)**2+(ec/Fc)**2) if Fb>0 and Fc>0 else np.nan
        out[k+"_fgood"]=min(fb,fc)
        if k=="CN3883": out["sn_cont"]=np.median(f[gc]*np.sqrt(iv[gc]))
    for k,(ib,bb,rb,typ) in LICK.items():
        mi=win(w,*ib)&good; mb=win(w,*bb)&good; mr=win(w,*rb)&good
        if mi.sum()<3 or mb.sum()<2 or mr.sum()<2: out[k]=np.nan; continue
        lb=a2v(np.mean(bb)); lr=a2v(np.mean(rb)); Fb=f[mb].mean(); Fr=f[mr].mean()
        cont=Fb+(Fr-Fb)*(w[mi]-lb)/(lr-lb)
        dl=np.gradient(w)[mi]; ratio=f[mi]/cont
        if typ=="mag": out[k]=-2.5*np.log10(np.sum(ratio*dl)/np.sum(dl)) if np.sum(ratio*dl)>0 else np.nan
        else: out[k]=np.sum((1-ratio)*dl)
    return out
if __name__=="__main__":
    lst=pd.read_csv(sys.argv[1]); out=sys.argv[2]
    done=set(pd.read_csv(out).obsid) if os.path.exists(out) else set()
    rows=[]
    for _,r in lst.iterrows():
        if r.obsid in done: continue
        p=f"{SPEC}/{int(r.obsid)}.fits"
        if not os.path.exists(p): continue
        try: o=measure(p,r.rv)
        except Exception as e: o={"err":repr(e)[:100]}
        o["obsid"]=int(r.obsid); rows.append(o)
    if rows:
        df=pd.DataFrame(rows)
        df.to_csv(out,mode="a",header=not os.path.exists(out),index=False)
    print("measured",len(rows))
