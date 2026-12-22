"""Erzeugt lern-hoehenlinien.tex: Höhenlinien einer glatten Zufallslandschaft über die ganze A4-Seite (TikZ-Pfade in cm).
Aufruf: python3 hoehenlinien.py [seed] [anzahl_linien]"""
import sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
seed=int(sys.argv[1]) if len(sys.argv)>1 else 7; n=int(sys.argv[2]) if len(sys.argv)>2 else 22
rng=np.random.default_rng(seed); W,H=21.0,29.7; res=0.1
x=np.arange(-1,W+1,res); y=np.arange(-1,H+1,res)
z=gaussian_filter(rng.normal(size=(len(y),len(x))),sigma=45)+0.35*gaussian_filter(rng.normal(size=(len(y),len(x))),sigma=18)
cs=plt.contour(x,y,z,levels=n)
out=["%% erzeugt von hoehenlinien.py (seed=%d, linien=%d)"%(seed,n)]
for seg_list in cs.allsegs:
    for seg in seg_list:
        if len(seg)<8: continue
        pts=seg[::3]
        out.append(r"\draw plot[smooth] coordinates {"+" ".join("(%.2f,%.2f)"%(a,b) for a,b in pts)+"};")
open("lern-hoehenlinien.tex","w").write("\n".join(out)+"\n"); print(len(out)-1,"Linien")
