"""A second view of the same sea. Keep an unbroken band of sky behind
the outstretched hands. Only the last note lets the gulls back in."""
from paper import *
from dataclasses import dataclass
import dawnwater as dw
import morningbay
import sunroad as sr
import wings
from brises import wash
@dataclass(frozen=True)
class Light:
 y:float=623.
 r:float=578.
 upper:int=0xffffdc82
 lower:int=0xffffb456
 ocean:float=878.
 cloud:float=59.
 wing:float=1.
 weight:float=218.
 baseline:float=325.
class Shore(sr.Bay):
 def __init__(self,t,p):
  super().__init__(t)
  # The camera widens from one bright circle in a pool to the bay.
  seen=S(t,204.946,207.332)
  tail=S(t,207.42,213.67)
  h=p.ocean+151.*(1.-seen)-17.*tail
  pitch=atan((h-540.)/self.f)
  sun=S(t,204.655,207.609)
  rise=lerp(554.,p.y,sun)-7.*tail
  r=lerp(467.,p.r,sun)+3.*tail
  for k,v in (('h',h),('sx',960.),('sy',rise),('r',r),('q',seen),('tail',tail),
    ('s',sin(pitch)),('c',cos(pitch)),('d',.0),('hor',h),('a',.0),
    ('u',(t-206.)*.711),('pitch',pitch),('p',p)):
   object.__setattr__(self,k,v)
 def shore(self,x,k=1.):
  return 960.+(x-960.)*1.514+9.*self.u-42.
def sky(v,q):
 p=q.p
 k=S(q.t,204.669,207.392)
 # Painted blue stays between the edges of the hair and the raised hands.
 dw.linear(v,-23.,-7.,1971.,q.h+8.,[mix(C,c,k)for c in
   (0xff82b4ed,0xffb3d5f5,0xffd6e7f4,0xffffefce,0xffffd496)],[0.,.407,.645,.878,1.])
 if k:
  paint=sk.Paint(pm(WH,k))
  paint.setShader(sk.GradientShader.MakeRadial((q.sx,q.sy),q.r*1.972,
    [0xddffdb80,0x99ffde94,0x48fff0cf,0x00ffe5c7],[0.,.406,.668,1.]))
  paint.setAlphaf(k)
  v.c.drawRect(sk.Rect.MakeXYWH(-30.,-30.,1980.,q.h+60.),paint)
def sunshine(v,q):
 p=q.p
 # The ripple in the pool is the only sun. No new icon appears.
 k=S(q.t,204.646,207.452)
 y,r=q.sy,q.r
 if k:
  for z,a in ((1.067,.11),(1.022,.191)):
   v.dot(960.,y,r*z,C,a*k)
 a,b=mix(X,p.upper,k),mix(X,p.lower,k)
 paint=sk.Paint(pm(WH))
 paint.setShader(sk.GradientShader.MakeLinear([(960.,y-.841*r),(960.,q.h)],
    [a,mix(a,b,.291),b],[.0,.436,1.]))
 v.c.drawCircle(960.,y,r,paint)
def vapour(v,q):
 y=q.h
 u=q.u
 if not q.q:return
 with wash(v,q.q):
  sr.lift(v,1943.+21.*u,y-212.+q.p.cloud+5.*cos(u*1.19),.731,.974)
  sr.lift(v,-223.+14.*u,y-149.+q.p.cloud+3.*sin(u*1.51),.661,.713)
  sr.shoals(v,q)
def water(v,q):
 x=S(q.t,204.945,207.107)
 if x<=.0:return
 e=dw.Water(.947,1.083,.922,1.104,1.1,1.,1.32,1.,.891)
 # There is no grey intermediate sea. The luminous string is established
 # first and the deep blues are reached later, on the last syllable.
 ch=mix(X,0xffa6ceec,x)
 dw.linear(v,-25.,q.h,1980.,540.,[mix(C,c,x) for c in
    (ch,0xff75a8ea,0xff4d80df,0xff3c66d0,0xff204895)],[.0,.117,.357,.53,1.])
 with wash(v,x):
  paint=sk.Paint(pm(WH))
  paint.setShader(sk.GradientShader.MakeRadial((q.sx,q.h),q.r*1.281,
   [0xeaffcd5f,0x8dffdf87,0x24fff5d1,0x00fff4da],[0.,.369,.713,1.]))
  v.c.drawRect(sk.Rect.MakeXYWH(-24.,q.h,1980.,477.),paint)
  dw.bands(v,q,e)
  dw.streaks(v,q,e)
  v.line(-40.,q.h,1956.,q.h,C,3.06,.884)
  spark(v,q)
def spark(v,q):
 h=q.h
 top=(h-q.sy)/q.r
 span=q.r*sqrt(max(.0,1.-sat(abs(top))**2))
 u=q.u
 for f,a,r,xi,m,cc,i in dw.column():
  r*=1.19
  z=f**1.692
  y=z*282.+4.+(1.06+z*4.)*cos(r*u+a)
  if y+h>=1100.:continue
  x=q.sx+xi*(1.139*span+114.*f)+(.853+f)*12.3*sin(a+r*u*.751)
  if abs(x-960.)<119.:continue
  phase=.5+.499*sin(a+r*u)
  w=(35.+78.*f)*m*(.493+.651*phase)
  h0=(4.07+6.11*z)*(.814+.232*cos((a+r*u)*.76))
  col=C if cc<.531 else P if cc<.854 else 0xffffa049
  alpha=(.361+.631*phase)*(1.-.461*z)
  mode=(5,2,0,1,0)[i%5]
  if i%3==1:
   morningbay.crest(v,x+.481*w,h+y-1.11*h0,.317*w,.672*h0,C,.904*alpha,0,phase)
   morningbay.crest(v,x,h+y+.81*h0,w*.816,h0*.621,0xff143796,.44*alpha,5,phase)
  morningbay.crest(v,x,h+y,w,h0,col,alpha,mode,phase)
def passby(v,q):
 # They clear the '陪' before returning to the sky on the same heading.
 t=q.t-209.336
 if t<-.613 or not q.p.wing:return
 wings.passage(v,t,-47.,221.,.587*q.p.wing,0xff273f68,102.)
def paint(v,t,p=Light()):
 q=Shore(t,p)
 sky(v,q)
 sunshine(v,q)
 vapour(v,q)
 water(v,q)
 passby(v,q)
def word(v,t,p=Light()):
 a=1.-S(t,208.793,210.31)
 if not a or t<205.588:return
 for j,x in enumerate((248.,1672.)):
  when=Q['self'][1][9+j]
  f=S(t,when-.176,when+.307)
  y=p.baseline+27.*(1.-f)**2-17.*(1.-a)-8.*S(t,205.819,207.756)
  v.char(Q['self'][0][9+j],x,y,p.weight,N,'m900',a*S(t,when-.17,when+.067))
