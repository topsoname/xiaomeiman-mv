"""Into and out of the six numbered prints. Time from the first exposure.
A single red flower keeps the same velocity across both edits."""
from paper import *
import album
import windflower

def trail(v,u,front):
 # The front half passes between the letters and the edge of the moon.
 tilt=radians(53.+1.6*sin(u*4.))
 r=481.+12.*S(u,.031,1.121)
 span=r*cos(tilt)
 with v.at(0,0,1.,3.-u*13.2):
  pen=pm(C,.95,2.8)
  v.c.drawArc(xywh(0.,0.,r*2,span*2),0. if front else 180.,180.,False,pen)
  for j,theta in enumerate((19.,107.,193.,247.,299.)):
   a=radians(theta-42.*u)
   if bool(sin(a)>0.)!=front:continue
   x=r*cos(a);y=span*sin(a)
   if j==1 or j==2:v.star(x,y,22.+4.*cos(a),P if j==2 else C,1.,4.,1.23)
   else:v.dot(x,y,5.3,C)
def before(v,u):
 # One limb for both moons; the star ring waits for her hair to clear.
 import voyage,pollen,offering
 from dawnring import disk
 t=u+2.4
 p=sat(t/2.4)
 v.all(mix(voyage.DEEP,U,.52+sc(p)*.48))
 f=S(u,-.254,.147)
 if f<1.:
  if f>0:v.c.saveLayerAlpha(None,round(255.*(1.-f)))
  pollen.constellation(v,t,p,((151,231,808,839),))
  if f>0:v.end()
 if f>0.:
  voyage.night(v,u,-104*u,87*u,amount=.79*f,avoid=((477,75,1459,937),))
 x=lerp(1412.-54*p,960.,S(u,-.263,.179))
 y=lerp(588.-177*p,529.,S(u,-.32,.198))
 r=lerp(401.+86*p,370.+10.*sin(2.317*u),S(u,-.303,.131))
 g=1.-S(u,-.253,-.046)
 if g>0.:
  if g<1.:v.c.saveLayerAlpha(None,round(255.*g))
  voyage.moon(v,x,y,r,t,.72*(1.-S(u,-.235,-.087)),26.)
  tr,tip,fl,arm=offering.reach(t)
  offering.cel(v,arm,tr)
  if g<1.:v.end()
 b=S(u,-.154,.033)
 if b>0.:
  if b<1.:v.c.saveLayerAlpha(None,round(255.*b))
  a=S(u,-.008,.244)
  disk(v,u,x,y,r,a,a,S(u,-.053,.046),1.)
  if b<1.:v.end()
 if u<.041:voyage.affirm(v,t,1.-S(u,-.095,.041))
def letters(v,u):
 a=1.-S(u,1.398,1.553)
 v.sing('world',960.,382.,114.,C,'m650',1.236,stop=2,how='rise',a=a,amplitude=.633)
 v.sing('world',960.,591.,243.,C,'m900',1.056,start=2,stop=4,how='bloom',pace=.931,lead=(.172,.171),accent=P,a=1.-S(u,1.599,1.739))
def passage(v,u):
 from voyage import blossom,airborne
 if u<1.382:before(v,u)
 else:
  from dawnring import unroll
  unroll(v,u-1.6)
 if u<1.709:letters(v,u)
 if u>.064:album.draw(v,u)
 if u<0.:
  from offering import petal,reach
  tr,tip,p,arm=reach(2.4+u)
  petal(v,2.4+u,tip,p)
 else:
  blossom(v,*windflower.tether(u-1.6))
 if u>=1.562:airborne(v,u-1.6)
