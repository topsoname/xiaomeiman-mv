"""A small comb in the upwind lock. This drawing is added to the live
face before the articulated head tilt and the shift of the shoulder."""
from paper import *
from types import SimpleNamespace
import motion,motion_eyes
import touchspring30 as ink, camellia40 as hair
from voyage_whale import pathxy
def bed(v):
 for x,y,w in [(653.,153.6,15.93),(679.,139.37,16.69),(700.93,159.2,16.34),
                (658.3,181.,16.72),(689.36,185.,16.93),(676.,163.,24.8)]:
  v.dot(x,y,w,0xff152542)
def model(u,q):
 m=hair.transform(u,q)
 l=hair.lamp(u,q)
 return m,l,hair.shadow(m,l,u,q)
def enamel(v,k,c,a,m,L,u,gloss):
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
 load=gloss*k
 fall=.32+.61*sat(.93-facing)
 with v.at():
  v.c.concat(ink.matrix(a,c))
  v.disc(0.,0.,1.)
  v.c.rotate(beta)
  # a single terminator arc, with the inside edge only
  t=max(-1.,min(1.,facing))
  r=1.331*t
  v.curve([(0.,-1.),(-r,-1.,-r,1.,0.,1.),(-1.2,1.1),(-1.2,-1.1),()],0xffc92823,a=fall*load)
  # Faint reflection on the rim closest to the moon.
  l=.104+.122*sat(.631+.63*facing)
  v.curve([(.474,-.889),(.474+.48,-.615,1.28,-.04,.833,.578),
    (1.08-l,.015,1.08-l,-.406,.474,-.889),()],0xffffa74d,a=load*(.23+.43*sat(facing)))
  occ=sat(2.8*(facing-.15))
  v.curve([(.864,-.405),(.951,-.309,.972,-.094,.924,-.021),
      (.922,-.182,.902,-.302,.864,-.405),()],C,a=load*occ*.785)

def brush(v,t,q,provider=model):
 u=t-hair.zero
 bed(v)
 m,l,sh=provider(u,q)
 c,a,g=hair.lenses(m)
 # Separate the shadow of the cup from the small specular patch.
 with v.at(676.382,162.9,q.size):
  shadow=sk.Path()
  for arr in sh:shadow.addPath(pathxy(arr,True))
  v.path(shadow,0xff081735,a=.497*q.ink)
  for i in np.argsort(m[:5,2,3]):
   v.path(ink.covpath(c[i],a[i]),R)
   enamel(v,1.,c[i],a[i],m[i],l,u,q.light)
  # An ivory eyelet sits on the common pin; it is partly occluded by
  # a very short red collar opposite the key.
  shadow=c[5]+np.array((.026,.047))
  v.path(ink.covpath(shadow,a[5]*1.092),0xffb22420,a=.55*q.ink)
  v.path(ink.covpath(c[5],a[5]),C)
  v.dot(*(c[5]+np.asarray([-.05,-.073])),.074,WH,.957)
def apply(q,provider=model):
 prior=motion.animate_face
 def comb(name,t,out,outside,mirrored=False):
  prior(name,t,out,outside,mirrored)
  if name=='aeronaut' and 173.388<t<176.408 and not outside(609.,89.,747.,225.):
   surface=motion_eyes._surface(out)
   brush(Paper(surface.getCanvas(),t),t,q,provider)
   surface.flushAndSubmit()
 motion.animate_face=comb
def install():apply(hair.forms[5])
