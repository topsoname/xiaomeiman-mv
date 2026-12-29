"""The five folds sit behind a single cream rivet. The final red of
the first lens is exactly the plate colour of the opening blossom."""
from paper import *
import dewstart30 as ink,filmseed30 as film
from relay import ray,pool,tint
import softstop26 as cues
import numpy as np
from touchspring30 import matrix,covpath,edge
import calyx30 as f
plain=ink.sign
def enamel(v,k,c,a,m,L,u):
 # In the sphere's coordinates, directions of the eye and the lamp
 # determine the projected terminator. Use a clean two-colour crescent
 # on the far side and a smaller one by the key on the near side.
 M=m[:3,:3];image=M[:2,:].copy();image[1]*=-1.
 axes=np.linalg.solve(a,image)
 lamp=np.linalg.solve(M,L);lamp=lamp/np.linalg.norm(lamp)
 view=np.linalg.solve(M,[0.,0.,1.]);view/=np.linalg.norm(view)
 proj=axes@lamp
 beta=degrees(atan2(proj[1],proj[0]))
 facing=view@lamp
 load=style.shade*k
 fall=.32+.61*sat(.93-facing)
 with v.at():
  v.c.concat(matrix(a,c))
  v.disc(0.,0.,1.)
  v.c.rotate(beta)
  # a single terminator arc, with the inside edge only
  t=max(-1.,min(1.,facing))
  r=1.331*t
  v.curve([(0.,-1.),(-r,-1.,-r,1.,0.,1.),(-1.2,1.1),(-1.2,-1.1),()],0xffcc301f,a=fall*load)
  # Faint reflection on the rim closest to the moon.
  l=.104+.122*sat(.631+.63*facing)
  v.curve([(.474,-.889),(.474+.48,-.615,1.28,-.04,.833,.578),
    (1.08-l,.015,1.08-l,-.406,.474,-.889),()],0xffffb75f,a=load*(.23+.43*sat(facing)))
  occ=sat(2.8*(facing-.15))
  v.curve([(.864,-.405),(.951,-.309,.972,-.094,.924,-.021),
      (.922,-.182,.902,-.302,.864,-.405),()],C,a=load*occ*.785)

def mark(v,t,k,w,c,a,L):
 # Ground the boss on the foreground foil. Behind it the tip highlights
 # stay on the moving material, following the surface, never the dial.
 x,y=c[5]
 ax=a[5]
 d=f.ramp(t,.203,.57)*(1.-f.ramp(t,1.629,1.922))
 fade=1.-S(t,1.875,2.018)
 if d>.0:
  v.path(covpath(c[5]+np.array([.018,-.021]),ax*1.092),0xffcd301f,a=.336*d)
 if fade>.001:v.path(covpath(c[5],ax*fade),C)
 if d>.001:
  with v.at(x,y):
   v.oval(0.,.012,.381,.384,0xffffc575,k*style.ghost*.398,.027)
   pool(v,-.104,-.126,.261,.27,0xffffcf77,.66*k*style.ghost)
   v.dot(-.02,-.024,.119,WH,k*.49)
   h=cues.e(t,.627,1.017,1.233)
   if h>.0:
    ray(v,.0,.0,3./max(w,.01)+.122,h*.77,-7.,1.03)
def sign(v,t,r,z0,spin,c):
 w=r/z0*(1.-.57*S(t,1.742,2.052)*(1.-c.hand))
 m,L=read(t)
 c0,a,g=f.lenses(m)
 k=style.gleam*S(t,.148,.539)*(1.-S(t,1.652,1.953))
 with v.at(.0,.0,w,-spin):
  edge(v,c0,a,R)
  for i in np.argsort(m[:5,2,3]):
   if k<=.0001:break
   # Each ink accent is laid once. The joins of the five plates are
   # marked with a short almond, becoming invisible as the iris shuts.
   with v.at():
    v.disc(0.,0.,.348+.102*S(t,.408,.812),True)
    enamel(v,k,c0[i],a[i],m[i],L,t)
   phi=f.spin(t)+72.*i
   h=(.635+.36*cos(radians(phi+42.)))
   p=c0[i]*2.04
   where=degrees(atan2(p[1],p[0]))+90.
   with v.at(0.,0.,sqrt(float(p@p)),where):
    v.curve([(.145,-.226),(.168,-.419,.246,-.483,.264,-.571),
      (.19,-.422,.147,-.29,.145,-.226),()],0xffb9281e,0.,k*style.rim*.574)
   if style.rim>.0:
    with v.at():
     v.c.concat(matrix(a[i],c0[i]))
     with v.at(0.,0.,1.,where):
      v.curve([(-.883,-.263),(-.783,-.767,-.187,-.997,.091,-.923),
       (-.484,-.822,-.74,-.635,-.883,-.263),()],0xffffdbac,a=.87*k*h*style.rim)
  mark(v,t,k,r,c0,a,L)
def painted(v,t,u,z,r):
 if t<.14 or t>ink.stock.start:return ink.optic(v,t,u,z,r)
 if t>=1.081:
  ink.outer(v,t,u,z,r)
 with v.at(0,0,1./z):sign(v,t,r,1.,0.,ink.stock)
def plan(id,provider=None):
 global style,read
 film.install()
 if id==0:
  ink.sign=plain
  ink.lens.optic=ink.optic
  return
 style=f.tests[id]
 read=provider if provider is not None else lambda t:(f.matrices(t,0.,0.,style),f.light(t))
 ink.lens.optic=painted
 ink.sign=sign
def install():plan(1)
