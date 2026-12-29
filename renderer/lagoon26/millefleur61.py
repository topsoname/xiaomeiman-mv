"""Registration study for the negative on the day dial and the print cel.
All six laminated ellipses pass through the actor's own optical field.
The print and the passing contact shadow keep their original animation.
"""
from paper import *
from functools import lru_cache
import numpy as np,math
import beachglass41 as beach,printhalo41 as halo
import daystrip as day, motion,lastslot as slot
from floret30 import lenses
from touchspring30 import covpath
from indicate import turn,xy
origin=np.array([804.,210.])
@lru_cache(None)
def rig():
 R=motion._Rig('print')
 return R
def project(pts,t):
 # Film frame of the small brooch at the time of the match.
 r=rig();maps=[]
 for u in r.fields:
  x,y,w,h=u.rect
  if x>930 or y>313 or x+w<690 or y+h<100:continue
  g=u.evaluate(t,u.buf)
  maps.append((g-u.base,x,y,w,h))
 # Invert the rig's four actual lattice displacements at a subpixel.
 q=pts.copy()
 for _ in range(7):
  d=np.zeros_like(q)
  for a,x,y,w,h in maps:
   p=q-[x+.5,y+.5]
   r,s=p.T
   k=np.logical_and.reduce((r>=0.,r<w-1,s>=.0,s<h-1))
   if k.any():
    f,b=p[k].astype(int).T
    m,n=(p[k]%1).T[:,:,None]
    d[k]+=(1.-m)*((1.-n)*a[b,f]+n*a[b+1,f])+m*((1.-n)*a[b,f+1]+n*a[b+1,f+1])
  q=pts-d
 x,y,H,angle=slot.portrait(t)
 out=959.+536j+.94*(x+1j*y+turn(angle)*(q[:,0]+q[:,1]*1j-768.-1024j)*H/1024.)
 return np.column_stack([out.real,out.imag])
def roots(G):
 d=np.sqrt(np.linalg.det(G))
 return (G+d[:,None,None]*np.eye(2))/np.sqrt(G[:,0,0]+G[:,1,1]+2*d)[:,None,None]
@lru_cache(56)
def keep(t):
 q=halo.atlas.plans[5];M,L,shadow=beach.turn(t,q)
 C0,A,G=lenses(M)
 dirs=np.arange(32)*np.pi/16.
 root=np.stack([np.cos(dirs),np.sin(dirs)])
 # Fit the once-folded projected perimeter instead of just adjusting centres.
 edges=C0[:,None,:]+(A@root).transpose(0,2,1)
 scene=project(edges.reshape(-1,2)*q.size+origin,t).reshape(6,32,2)
 ctr=scene.mean(axis=1)
 b=scene-ctr[:,None,:]
 cov=roots(b.transpose((0,2,1))@b/16.)
 return ctr,cov
def circles(t):
 hub,a,z=day.sprig(t)
 g=[];C0=[]
 for x,y,u,v,r in day.PETAL:
  n=turn(a+r)
  R=np.array([[n.real,-n.imag],[n.imag,n.real]])
  g.append(R@np.diag([u*z,v*z])@R.T)
  C0.append(xy(hub+complex(x,y)*turn(a)*z))
 return np.array(C0+[xy(hub)]),np.array(g+[np.eye(2)*19.15*z])
def film(t):
 n=t*60.
 C0,A=circles(t)
 if n<5670.42:return C0,A
 t2=max(n,5685.)/60.
 B,U=keep(t2)
 # The negative holds on its own arc. Land the centre and the planes
 # in two steps, reaching the common projected pose before the page edge.
 u=S(n,5670.42,5687.55)
 z=S(n,5671.16,5687.15)
 c=C0[5]+z*(B[5]-circles(t2)[0][5])
 scale,p,r=day.sprig(t)
 rg=turn(p*(1.-u))
 R=np.array([[rg.real,-rg.imag],[rg.imag,rg.real]])
 h=c+lerp(C0-C0[5],(B-B[5])@R.T,u)
 l=lerp(A,R@U@R.T,u)
 return h,l
def path(c,a):
 p=covpath(c[5],a[5]*1.985)
 for j in range(5):p.addPath(covpath(c[j],a[j]))
 return p
