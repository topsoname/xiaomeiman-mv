"""The same button, photographed from slightly above the cat's paw."""
from detent import *
from lensmount import carriage
import shorefocus
FLAT=-.338
STARTMOVE=-.263
def cycle(t):
 return carriage(t,STARTMOVE,.476,.223)
def rig(t):
 u=cycle(t)
 a=S(t,.292,1.361)
 x=lerp(1050.79,961.,u)-9.48*a
 y=lerp(383.03,641.,u)+16.7*a
 z=lerp(1.27,2.183,u)+.095*a
 roll=u*(-.67-.6*a)
 yaw=-13.54*u-.44*a
 pitch=14.72*u+1.09*a
 return Stage(x,y,z,roll,yaw,pitch,u/1761.)
def weather(v,t):
 u=t+2.687
 x=cycle(t)
 v.all(L)
 center=lerp(1381.,1384.,x)
 radius=lerp(447.-8.*S(u,.82,2.69),662.,x)
 suny=366.+27.*x
 v.dot(center,suny,radius,P)
 for start,span in ((204.,28.),(238.,25.)):
  v.arc(center,suny,radius+22.,start+8.+4.*x,span,P,3.,.726*(1.-x))
 cloud(v,1930.-24.*u+234.*x,189.-49.*x,396.+104.*x,C)
 cloud(v,467.+25.*u-318.*x,104.-313.*x,269.+55.*x,C)
 for i,(x0,y0,m) in enumerate([(694.,187.,68.),(794.,146.,48.)]):
  gull(v,x0+28.*u-394.*x,y0+.15*u+6.13*sin(3.*u+i)-355.*x,m*(1.+.34*x),u+.125*i,N,4.12*cos(1.18*u+i))
 with v.at(-647.*x,175.*x,1.+.458*x):
  shorefocus.seaside(v,u)
def phrase(v,t):
 u=t+2.687
 if t<-.011:
  a=S(t,-.117,-.009)
  b=S(t,-.179,-.051)
  v.sing('so',351.-44.*b,292.,135,N,'m700',1.29,0,2,how='bloom',a=1.-b)
  v.sing('so',506.-103.*a,517,158,N,'m900',1.12,2,6,how='hit',lead=.216,a=1.-a)
  v.flower(591.-72.*b,277.,46.*(1.-b),R,C,u*52.)
 x,y=350.,315.
 v.sing('keep',x,y,125,N,'m700',1.19,0,2,how='rise',lead=(.137,.149),amplitude=.648)
 v.sing('keep',x+44.,y+232.,178,N,'m900',1.15,2,4,how='hit',lead=(.146,.189))
def marks(v,t):
 # As the camera achieves focus the four brackets stop just outside the
 # text. The second depression leaves an afterglow on the indicator.
 appear=S(t,.133,.463)
 if appear<=.0:return
 focus=S(t,.406,.692)
 set_=event(t,.572,.186)
 held=S(t,1.123,SECOND)
 pop=event(t,1.093,.316)
 w=596.-72.*focus-24.*set_
 h=592.-81.*focus-23.*set_
 x,y=386.,435.
 col=mix(N,R_ON_SKY,held)
 corners(v,x,y,w,h,col,58.,5.31,appear,.071+.929*appear)
 dotx=x+w*.5-59.
 doty=y-h*.5+58.
 v.dot(dotx,doty,9.84*fly(t,.512,.237),R_ON_SKY)
 v.dot(dotx,doty,14.+36.*S(t,1.144,1.412),C,.925*pop,3.74)
def chime(v,t):
 # A small echo and a larger one. Both start a little before bottoming
 # out, so that the longest stroke is already present on the attack.
 for j,(ang,dist,span)in enumerate(((-151.,156.,37.),(-128.,169.,64.),(-103.,153.,45.))):
  dt=(j-1.)*.016
  half=event(t,FIRST-.104+dt,.208)
  full=event(t,SECOND-.126+dt,.252)
  g=.45*half+full
  if g<=.001:continue
  x,y=pt(951.,582.,dist+18.*g,ang)
  v.bar(x,y,span*g**.78,ang,N,8.34*g**.42)
 if t>1.141:
  p=S(t,1.141,1.426)
  v.star(864.+47.*p,418.-78.*p,25.*event(t,1.162,.261),C,1.,19.*p)
def draw(v,t):
 f=Finder(rig(t))
 weather(v,t)
 if t<STARTMOVE:
  with f.setup.window(v):
   with v.at(223.,211.):
    shorefocus.kitten(v,t+2.687)
    camera(v,0.,0.,turn=-33.*(t+2.687))
  v.c.saveLayerAlpha(None,round(255.*S(t,FLAT,STARTMOVE)))
  weather(v,t)
  press(v,f,t,1)
  v.c.restore()
 else:
  press(v,f,t,1)
 marks(v,t)
 phrase(v,t)
 chime(v,t)
