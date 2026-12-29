"""Push underneath the lights as the paper boat returns to the harbor."""
from night import *
from moonwake import blend
from harbor import focus
import foreshore as sh
import wharf as quay
import voyage
from voyage import night as atlas
import lamplit
BEGIN=162.789
ENDMOVE=163.343
class Passage:
 def __init__(self,t):
  self.t=t
  self.enter=u=t-163.01
  self.st=sh.Strand(t)
  self.f=f=.57*sat(u/3.13)+.43*sc(u/3.13)
  self.old=y=660.-45.*f
  self.target=1056.-24.*f
  self.ym=315.-32.*f
  self.r=166.+3.*f
  self.step=p=res(t,BEGIN,ENDMOVE)
  self.travel=g=sc(p)
  self.far=298.*(1.-g)
  self.horizon=Y=lerp(826.,y,g)
  self.night=S(p,.034,.876)
  # Keep the moon at optical infinity and translate the tabletop
  # past the two suspended foreground planes. Focus stays on the pier.
  self.layer=1./(1.-.78*S(p,.049,.958))
  self.shift=-298.*g
  self.drop=Y-453.*g
  self.town=1.-.104*(1.-g)
  self.land=-654.*(1.-g)
  self.bench=1.-.261*(1.-g)
  self.slide=1160.*(1.-g)
 def pre(self,v):
  t,p=self.t,self.step
  u=self.enter
  f=self.f
  y=self.horizon
  x=self.far+self.target
  v.all(D)
  def old(v):
   stars(v,self.st.u,81,178,C,21,1.,((104,178,1376,687),))
  def sky(v):
   with v.at(self.far,y-self.old):
    atlas(v,u,59*f,-57*f,avoid=((93,71,795,622),(818,50,1210,553),(1178,512,1381,661)))
  blend(v,1.-self.night,old)
  blend(v,self.night,sky)
  voyage.moon(v,x,y+self.ym-self.old,self.r,u)
  def town(v):
   with v.at(self.land,y,self.town):
    voyage.headland(v,u,f,0.)
  blend(v,S(p,.078,.614),town)
 def sea(self,v):
  t=self.t
  p=self.step
  u=self.enter
  f=self.f
  y=self.horizon
  sx=self.far+self.target
  def shelter(x,y,w):
   x1=1.-.97*S(x+.34*w-self.slide,1070.-61*f,1290.-56*f)
   x2=1.-.95*event(u,1.659,1.92)*(1.-S(abs(x-824.)-.3*w,51.,157.))
   return x1*x2
  if self.night<.999:
   sh.sea_line(v,self.st.u,y,shine=0.)
   lamplit.reflection(v,t-160.25,y,self.st.left,0,1.-self.night)
   lamplit.reflection(v,t-160.25,y,self.st.right,1,1.-self.night)
  def reflections(v):
   voyage.pool(v,u,y,sx,drift=f*266,shelter=shelter)
   with v.at(self.land,y,self.town):
    voyage.mirror_lights(v,u,f,0.)
  blend(v,self.night,reflections)
  self.crest(v)
 def crest(self,v):
  # The same cut of paper crosses her eye, the flag and the ferry.
  t=self.t
  y=self.horizon
  u=self.enter
  c=res(t,162.967,163.161)
  f=785.-50.*u
  if c>=1.:
   voyage.ferry_moon(v,u,y);return
  k=S(t,BEGIN,163.022)
  a=lerp(self.st.px,f+1.,k)
  h=lerp(y,y-2.81-3.*sin(2.95*u),k)
  x=f+86.-177.*c
  sway=sin(c*pi)
  edge=polygon([(x-3.,-105.),(x-3.,y-27.),(x-10.,y),(x-19.,y+13.),(x-19.,1300.),(-400.,1300.),(-400.,-105.)])
  edge.close()
  with v.at():
   if c>0.:v.clipshape(edge)
   with v.at(a,h,lerp(self.st.scale,.062,k)):
    o=self.st.h
    v.c.translate(-o.x,-o.horizon)
    sh.brine.vessel(v,o)
    sh.canvasail.paint(v,sh.canvasail.Sheet(o.u,o.boat))
  if c<=0.:return
  with v.at():
   v.clipshape(edge,True)
   blend(v,S(c,.002,.211),voyage.ferry_moon,u,y)
  k=S(sway,.0,.827)
  v.bar(x+6.,y+8.,113.*k,0.,C,4.4*k,k)
  with v.at(x,y+7.,k):
   v.curve([(-37.,1.),(-17.,-3.,-31.,-28.,6.,-36.),
      (-5.,-29.,4.,-19.,18.,-13.),(24.,-10.,44.,-5.,49.,1.),()],C)
   v.curve([(-24.,3.),(-12.,-9.,-14.,-17.,-8.,-23.),(-10.,-4.,17.,-2.,25.,3.),()],L)
   v.dot(32.,-19.,3.9,C)
   v.dot(-22.,-30.,2.65,C)
   v.star(6.,-39.,14.7,P,1.,34.-39.*c)
 def pair(self,v):
  u=self.enter
  f=self.f
  k=1570./(1660.-259.*f)
  y=self.horizon
  f0=k*self.bench
  x=960.+(619.-156.*f)*f0+self.slide
  if x-508*f0<1950:quay.sit(v,x,y+94.*f0,825.*f0,u,'dusk',y,1570,(-226,1760),covered=True)
 def blur(self):
  # 42mm lens, 36mm gate. Match the second moment of the projected
  # blur circle; only the foreground lanterns leave the focal plane.
  h=1020./self.layer
  focus_at=lerp(h,3430.-780.*self.travel,S(self.step,.216,.651))
  return .25*(1920./36.)*(42.**2/6.3)*abs(focus_at-h)/((focus_at-42.)*h)
 def lamps(self,v):
  k=self.layer
  if self.step>.859:return
  with focus(v,self.blur()),v.at(960.+self.shift,self.drop,k):
   v.c.translate(-960.,-826.)
   self.st.left.draw(v,1.-S(self.step,.096,.299))
   sh.pull(v,self.st.left)
   self.st.right.draw(v,1.-S(self.step,.198,.394))
 def render(self,v):
  self.pre(v)
  self.sea(v)
  self.pair(v)
  self.lamps(v)
  voyage.answer(v)
def arrive(v):Passage(v.t).render(v)
