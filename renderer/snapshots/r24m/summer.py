"""After the shutter. An evening in a small oval of sea."""
from graphics import *
from wharf import sit
import morningbay as bay

def vista(v,u,p,cx,cy,r,rim,pan):
 t=v.t
 horizon=lerp(496.,409.,pan)
 sx=lerp(945.,918.,pan)
 sy=horizon-lerp(34.,25.,pan)-82.*bay.rising(u)
 with v.at():
  if t>=55.527:v.clip(0,0,1920,829+7*p)
  with v.at():
   v.disc(cx,cy,r)
   v.all(L)
   v.dot(sx,sy,lerp(103.,158.,pan),R,S(t,54.771,54.977))
   bay.sky(v,u,pan)
   if cy+r>horizon+509.:v.box(335.,horizon+453.,1225.,302.,U)
   with v.at(0.,horizon-409.):bay.water(v,u,pan)
   bay.air(v,u)
  v.dot(cx,cy,r+12,N,rim,3.36)

def words(v,left=1.,right=1.):
 for x,a,i in ((312.,left,0),(1594.,right,2)):
  if a>.0:
   v.sing('simple',x,504.,178.,N,'m900',1.29,i,i+2,True,
          how='rise',a=a,amplitude=.457,lead=.171)

def pair(v,u,p):
 sit(v,1002,819+7*p,619+27*p,u,horizon=409.)
def at_the_pier(v,u,p):
 v.all(C)
 vista(v,u,p,959,461,375+42*p,1.,1.)
 words(v)
 pair(v,u,p)
