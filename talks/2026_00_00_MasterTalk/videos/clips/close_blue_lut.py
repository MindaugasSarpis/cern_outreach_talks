# 3D LUT: gold/orange/red (hue 345..65 deg, saturated) -> light blue (hue 218), value kept.
# Writes the LUT for close_blue.sh: python3 close_blue_lut.py OUT.cube
import numpy as np, sys, colorsys
N=65
out=sys.argv[1]
def ss(e0,e1,x):
    t=np.clip((x-e0)/(e1-e0),0,1); return t*t*(3-2*t)
g=np.linspace(0,1,N)
b,gg,r=np.meshgrid(g,g,g,indexing='ij')  # cube order: r fastest
rgb=np.stack([r,gg,b],-1).reshape(-1,3)
mx=rgb.max(1); mn=rgb.min(1); d=mx-mn
R,G,B=rgb.T
with np.errstate(divide='ignore',invalid='ignore'):
    h=np.where(d==0,0,np.where(mx==R,((G-B)/d)%6,np.where(mx==G,(B-R)/d+2,(R-G)/d+4)))*60
    s=np.where(mx==0,0,d/mx)
hw=np.where(h>180,h-360,h)          # -180..180, warm band -15..65
wh=ss(-45,-26,hw)*(1-ss(62,78,hw))
w=wh*ss(0.12,0.32,s)
ns=0.18+0.37*s; nh=218/360.0; v=mx
# hsv->rgb for constant hue 218 (between cyan and blue sector)
hh=nh*6; i=int(hh); f=hh-i  # i=3: (p, q, v) ; 218/60=3.633 -> sector 3: r=p,g=q,b=v
p=v*(1-ns); q=v*(1-ns*f)
nr,ng,nb=p,q,v
o=np.stack([R+(nr-R)*w, G+(ng-G)*w, B+(nb-B)*w],1)
with open(out,'w') as fh:
    fh.write(f'TITLE "warm to light blue"\nLUT_3D_SIZE {N}\n')
    for row in o: fh.write(f'{row[0]:.6f} {row[1]:.6f} {row[2]:.6f}\n')
print('ok', out)
