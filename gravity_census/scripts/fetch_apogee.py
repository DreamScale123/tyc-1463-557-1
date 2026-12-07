"""Fetch APOGEE DR17 allStar rows (VizieR III/286/catalog) for FGK/early-M dwarfs and subgiants. Slices in Teff to keep each request modest."""
import sys, time
sys.path.insert(0, "gravity_census/scripts")
from viz import viz_query
W = "gravity_census/data/apogee"
cols = ("APOGEE,Tel,Field,RAJ2000,DEJ2000,GLON,GLAT,Jmag,e_Jmag,Hmag,e_Hmag,Ksmag,e_Ksmag,Ak,E(B-V),Nvis,SNR,SNREV,SFlag,HRV,s_HRV,e_HRV,"
        "TeffRV,loggRV,Ncomp,GaiaEDR3,plx,e_plx,Gmag,BPmag,RPmag,RV,e_RV,Chi2,AFlag,EFlag,PMm,Teff,e_Teff,logg,e_logg,[M/H],e_[M/H],[a/M],"
        "Vmicro,Vsini,TeffSp,loggSp,[Fe/H],e_[Fe/H],[Mg/Fe]")
edges = [3500, 4000, 4400, 4800, 5100, 5400, 5700, 6000, 6300, 6900]
for a, b in zip(edges[:-1], edges[1:]):
    p = {"-source": "III/286/catalog", "-out": cols, "-out.max": "unlimited", "TeffSp": f"{a}..{b-0.001}", "loggSp": ">3.0", "SNR": ">=30", "plx": ">0.3"}
    t = time.time(); n = viz_query(p, f"{W}/ap_{a}_{b}.tsv", timeout=1800)
    print(a, b, n, round(time.time() - t, 1), flush=True); time.sleep(3)
