"""Quiet water at the end of the held gesture.
Use after relay and clasp6_cut. The headland, disc, birds, pose,
lettering, lens and score keep the original marks.
"""
from copy import copy
from math import sqrt,sin,cos
from paper import S,mix,op,sk,C,P,WH,sat
import relay
START,END=205.6,214.2
GRADE=1
LIGHT=1
EASE=1
MIST=.957
DRIFT=0
AIR=1

def gradient(v,x0,x1,y0,y1,inks,stops):
 p=sk.Paint(AntiAlias=True)
 p.setShader(sk.GradientShader.MakeLinear([(0.,y0),(0.,y1)],inks,stops))
 v.c.drawRect(sk.Rect.MakeLTRB(x0,y0,x1,y1),p)

def surface(v,q,k):
 h=q.h
 span=sqrt(max(0.,q.r*q.r-(q.h-q.sy)**2))
 with v.at():
  v.c.clipRect(sk.Rect.MakeLTRB(-5.,h,1925.,1090.),True)
  # The visible expanse is only the upper two fifths of the old colour ramp.
  # A pale edge gives way to cleaner ultramarine toward the bottom.
  if GRADE:
   gradient(v,-8.,1930.,h,h+238.,
      [op(c,a*k*GRADE)for c,a in ((0xffd1e8fd,.31),(0xffbcdcff,.12),
        (0xff9ebdea,0.),(0xff2c64c5,.193),(0xff214995,.425))],
      [0.,.112,.298,.628,1.])
  if LIGHT:
   # No additional points of light. Keep the brightest part of the
   # existing solar path just below the projected edge of the disc.
   power=k*LIGHT
   relay.pool(v,q.sx,h+11.,span*1.43,272.,0xffffbd73,.304*power)
   relay.pool(v,q.sx,h+8.,span*1.38,61.,0xfffff0ac,.447*power)

def horizon(v,q,k,a,width):
 h=q.h
 # Fewer hard edges where the promontory, horizon and waist are close.
 left=mix(C,0xffcfe3fb,k*.748)
 middle=mix(C,0xffffebbb,.39*k)
 right=mix(C,0xfff3edce,k*.318)
 # Fill the exact subpixel interval. A stroked horizontal line quantizes
 # to conspicuous jumps as the camera passes through its final 17 pixels.
 p=sk.Paint(AntiAlias=True)
 p.setShader(sk.GradientShader.MakeLinear([(0.,h),(1920.,h)],
  [op(left,a*(1.-.53*k)),op(left,a*(1.-.49*k)),op(middle,a*(1.-.19*k)),
   op(middle,a*(1.-.17*k)),op(right,a*(1.-.32*k)),op(right,a*(1.-.43*k))],
  [.0,.19,.364,.68,.829,1.]))
 v.c.drawRect(sk.Rect.MakeLTRB(-45.,h-.5*width,1961.,h+.5*width),p)

def lip(v,q,path,depth,k):
 if not LIGHT or depth>=248.:return
 k*=1.-S(depth,226.,248.)
 # Reflect off the same projected crests as the dark line beneath each wave.
 # The lips are shallowest toward the horizon and broader in the foreground.
 pul=depth*.073
 t=q.u
 reach=365.-.296*depth
 cold=1.-S(depth,147.,246.)
 ink=mix(0xffffdc83,0xfffff7d1,.3+.38*cold)
 key=[]
 for j in range(65):
  x=30.*j
  d=abs(x-q.sx)
  inside=1.-S(abs(d-reach),.0,286.-.29*depth)
  z=.466+.31*sin(x*.028+pul-.983*t)+.213*cos(x*.052-.49*pul+.658*t)
  key.append(op(ink,(.051+.949*z*z)*inside*(.744+.23*cold)*k*LIGHT))
 p=sk.Paint(AntiAlias=True)
 p.setShader(sk.GradientShader.MakeLinear([(0.,0.),(1920.,0.)],key))
 with v.at(.0,-(1.13+.023*depth)):
  v.c.drawPath(path,p)

def breeze(t):
 from kindwind import WIND
 return 1.-AIR*(.394-.394*WIND(t-.186))*S(t,205.649,207.085)

def phase(t):
 # Integral of the velocity curve. Slowing a phase by multiplying it
 # by an ease-out would drive the waves backwards at the end.
 def coast(a,b):
  u=sat((t-a)/(b-a))
  return (b-a)*u**3*(1.-.5*u)+max(.0,t-b)
 if AIR:
  # Hold a little drive for the last lift of the red cloth, then idle.
  return .711*EASE*(.44*coast(209.49,211.928)+.311*coast(212.642,213.92))
 return .711*.751*EASE*coast(209.472,213.854)

def tide(v,q,base):
 t=q.t
 k=S(t,START,207.36)
 if k<.00005:return base(v,q)
 air=breeze(t)
 sea=copy(q)
 object.__setattr__(sea,'u',q.u-phase(t))
 # Observe the already projected stroke centres relative to the sensor.
 # Neither the puppet nor the compositing camera is touched.
 paper=copy(v)
 xx,_,ox,_,yy,oy,*_=v.c.getTotalMatrix().get9()
 def line(x,y,X,Y,c,w=3.,a=1.):
  if abs(y-q.h)>.001 or abs(y-Y)>.001 or X-x<1800.:
   return v.line(x,y,X,Y,c,w,a)
  surface(v,sea,k)
  horizon(v,sea,k*GRADE,a,w)
 def edgeclip(x,y,w,h,r=0):
  if not r and abs(y-q.h)<.001:
   return v.c.clipRect(sk.Rect.MakeXYWH(x,y,w,h),True)
  return v.clip(x,y,w,h,r)
 def stroke(path,col,sw=.0,a=1.):
  if col==0xff1949ad:
   b=path.getBounds()
   down=(b.top()+b.bottom())*.5-q.h
   far=1.-S(down,36.,166.)
   v.path(path,col,sw,a*(1.-.51*k*GRADE*far))
   lip(v,sea,path,down,k*air)
   return
  if col in (0xff183d95,0xff143796,C,WH,P,0xff98ddff,0xffffd278,0xffffa049):
   sx,_,x,_,sy,y,*_=v.c.getTotalMatrix().get9()
   depth=(y-oy)/yy-q.h
   if -.12<depth<284.:
    xp=(x-ox)/xx
    far=1.-S(depth,13.,137.)
    central=1.-S(abs(xp-q.sx),314.,681.)
    if col in (0xff183d95,0xff143796):
     a*=1.-k*GRADE*(.077+.562*far+.112*central)
     col=mix(col,0xff557dbc,far*.763*k*GRADE)
    else:
     # Soften only horizontal flecks. Four-pointed stars keep their
     # original registration, diameter and exposure during the turn.
     ratio=abs(sy/yy)/max(1.e-6,abs(sx/xx))
     flat=1.-S(ratio,.413,.752)
     shade=(.101+.228*far)*(1.-.493*central)
     a*=1.-flat*(1.-(1.-k*GRADE*shade)*(.591+.409*air))
     if col in (C,P,WH):col=mix(col,0xffffefba,k*LIGHT*central*.192*flat)
  return v.path(path,col,sw,a)
 paper.path=stroke
 paper.line=line
 paper.clip=edgeclip
 return base(paper,sea)

def promontory(v,q,base):
 # The far plane dissolves against the sun before the girl's belt.
 # Keep the outline and the three bands of the existing headland.
 weight=S(q.t,START,207.067)*MIST
 if weight<.001:return base(v,q)
 head=copy(v)
 distant=copy(q)
 if DRIFT:
  object.__setattr__(distant,'u',q.u-DRIFT*phase(q.t))
 levels={0xffafc8dd:(107.,354.,.86,.305),0xff86addb:(93.,293.,.61,.246),0xff638dd5:(37.,179.,.21,.172)}
 def bank(path,c,sw=.0,a=1.):
  if c not in levels:return v.path(path,c,sw,a)
  x,x1,fall,warmth=levels[c]
  cols=[]
  for i in range(13):
   u=S(i/12.)*weight
   cols.append(op(mix(c,0xffffe8b1,warmth*u),a*(1.-u*fall)))
  p=sk.Paint(AntiAlias=True)
  p.setShader(sk.GradientShader.MakeLinear([(x,0.),(x1,0.)],cols))
  v.c.drawPath(path,p)
 head.path=bank
 return base(head,distant)

def install():
 import homebay
 if getattr(homebay,'_lead6_tide',False):return
 homebay._lead6_tide=True
 base=homebay.water
 def water(v,q):
  if START<q.t<END:return tide(v,q,base)
  return base(v,q)
 homebay.water=water
 vapour=homebay.vapour
 def coast(v,q):
  if START<q.t<END:return promontory(v,q,vapour)
  return vapour(v,q)
 homebay.vapour=coast
