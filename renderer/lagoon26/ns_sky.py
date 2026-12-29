"""Watch a handful of stars until they look like a little dog.

All dog-space geometry is shared with the approved plate. Hold the constellation
as a readable pose before the lights inside the coat turn on. The dog never moves.
The passing meteor catches its raised paw, then lands on the first leaf.
"""
from paper import *
from indicate import xy,turn,keys
from breezy import breath
import prismdog as dog
import forthestar as stream
from functools import cached_property
from dataclasses import dataclass,replace
from relay import pool,ray,tint

FIRING=143.663
GOLD=0xffffd977
MILK=0xffe0ecff
NEAR=139.94
FAR=144.705
@dataclass(frozen=True)
class Watch(dog.Performance):
 early:float=140.796
 shape:float=141.831
 colour:float=142.124
 settle:float=142.804
 fade:float=143.378
 gone:float=144.034
 @cached_property
 def glow(self):
  # Each of the longer chords gets a faint amber point before it is drawn.
  a=self.sky.bear
  return tuple((z,start,accent)for z,(start,_,accent)in zip(a.pts,a.levels)if accent>.426)
 @cached_property
 def shapeclock(self):
  # Preserve an interval of roughly .4 s to read the complete constellation.
  return ((self.early-.521,-.316,.866),(self.early,.11,.796),
      (self.early+.354,.409,.854),(self.shape-.328,.681,.861),
      (self.shape,.946,.412),(self.colour,1.034,.37),
      (self.colour+.409,1.292,.832),(self.colour+.674,1.513,.817),
      (144.4,3.171,1.))
 def chart(self,t):return keys(t,self.shapeclock)
 def ignitions(self,v,t,u):
  if u>1.022:return
  for j,(z,start,g)in enumerate(self.glow):
   k=S(u,start-.649,start-.312)*(1.-S(u,start-.296,start-.024))
   v0=S(t,140.49,140.858)
   e=(.82+.176*cos(.7*u+27.9*j))*(.49+.51*g)*k*v0
   if e<.004:continue
   pool(v,*xy(z),28.,33.,GOLD,.147*e)
   v.star(*xy(z),9.77+7.36*g,GOLD if j%3!=1 else MILK,.82*e,-7.,1.126)
   v.dot(*xy(z),2.73+g,C,e)
 @cached_property
 def inlays(self):
  # A few long chords are left on the spine, legs and muzzle. A smaller
  # daylight point lies precisely on each one and never jumps as it brightens.
  a=self.sky.bear
  pairs=zip(a.pts[:-1],a.pts[1:],a.levels[:-1],a.levels[1:])
  return tuple(((x+y)*.5,(s[0]+e[0])*.5)for x,y,s,e in pairs if abs(x-y)>54.)
 def embroidery(self,v,t,u):
  if u>1.451:return
  for j,(z,k) in enumerate(self.inlays):
   a=S(u,k-.09,k+.069)*(1.-S(u,1.098,1.39))
   if a<.004:continue
   v.dot(*xy(z),3.43+.89*cos(5.79*u+j),C,.918*a)
 def ink(self,v,h):
  """Follow the original shapes of the face, bib, curl and toes.

  The ink reaches the eye first. Each patch dries from blue to moonlight;
  the dry vector picture is identical to the approved one. Keep the paper,
  camera and star points fixed, and never reshape or move the dog.
  """
  from copy import copy
  from littlewish import ORIGIN,SCALE
  m=self.sky.base
  s=copy(m.dog);head=copy(s.face);front=copy(m.foot)
  color=s.c
  def coat(x,span):
   b=S(h,x,span)
   return replace(color,face=mix(0xff3c5a8e,color.face,b),
     inner=mix(0xff5981c6,color.inner,b),
     back=mix(0xff2d4984,color.back,.31+.69*b),
     tongue=mix(0xff9f6fa8,color.tongue,b),
     collar=mix(0xff994e76,color.collar,b),
     blush=mix(0xff896399,color.blush,b),
     gleam=mix(0xff829fdf,color.gleam,b))
  with v.at(*xy(m.origin),m.size):
   with v.at(*xy(ORIGIN),SCALE):
    s.c=coat(.206,.983);s.rear(v)
    front.c=coat(.131,.876);front.paint(v)
    s.c=coat(.096,.964);s.weight(v);s.medal(v)
    head.c=coat(-.01,.817);head.paint(v)
  m.silhouette(v,0xffd9ebff,5.7*m.pen,.91)
 @cached_property
 def layers(self):
  # Classify the stars of the original sky once, by their true projected
  # position on the vector coat. Area covered by face paint stays clear.
  from littlewish import ORIGIN,SCALE
  from pupseat import FLAG,BIB,HEEL,CUFF,ANKLE
  from nightcoat import PATCH
  m=self.sky.base
  s=m.dog;f=s.face
  head=f.outline()
  patch=list(PATCH)
  q=1.-f.g.lid
  patch[2]=(1161.,265.+26.*q,1191.,246.+28.*q,1221.,265.+4.*q)
  cheek=f.colour.path(patch)
  tail=s.flag.path(FLAG)
  bib=s.body.path(BIB)
  heel=s.hip.path(HEEL);toes=s.leg.path(CUFF);ankle=s.heel.path(ANKLE)
  def mark(z):
   if not (192.<z.real<786. and 66.<z.imag<751.):return .0
   p=xy(((z-m.origin)/m.size-ORIGIN)/SCALE)
   if not m.edge.contains(*p):return .0
   if head.contains(*p):
    if abs(z-m.guide['eye'])<63. or abs(z-m.guide['mouth'])<107.:return .0
    return .47 if cheek.contains(*p)else .621
   a,b,c,d,e,_=s.outline
   if b.contains(*p):return .819 if toes.contains(*p) else .988
   if c.contains(*p):return .827 if heel.contains(*p) else 1.
   if a.contains(*p):return .733 if bib.contains(*p)else .926
   if m.foot.outline.contains(*p):return .646 if z.imag<388. else .864
   if e.contains(*p):return .792 if tail.contains(*p)else .969
   if d.contains(*p):return .817 if ankle.contains(*p)else .921
   return .0
  dots=[]
  for z,r,col,a in self.sky.mist.specks:
   end=mark(z)
   if end>.0:dots.append((z,r*1.11,col,a,end))
  for z,r,k,f,phase,col,big in self.sky.field:
   end=mark(z)
   if end>.0:dots.append((z,r*.923,col,k*.81,end))
  return tuple(dots)
 def scatter(self,v,t):
  if not self.colour<t<self.settle+.139:return
  h=(t-self.colour)/(self.settle+.139-self.colour)
  for z,r,ink,a,end in self.layers:
   if h>=end:continue
   life=S(h,.089,end*.402)*(1.-S(h,end*.395,end))
   if life>.021:v.dot(*xy(z),r,ink,a*life*.957)
 def develop(self,v,t):
  a=self.sky
  if t<=self.colour:return
  if t>=self.settle:
   v.c.drawPicture(a.rendering)
   return
  h=res(t,self.colour,self.settle)
  # A single moving exposure. Its origin is the near eye, exactly where the
  # original star is. All foreground pixels are on the approved vector plate.
  origin=a.bear.pattern.curves[1]
  bounds=sk.Rect.MakeLTRB(140.,14.,852.,821.)
  v.c.saveLayer(bounds,None)
  self.ink(v,h)
  pen=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
  w=150.+1116.*h
  fall=min(.988,max(.013,1.-347./w))
  ink=tint(C,S(h,.0,.406))
  pen.setShader(sk.GradientShader.MakeRadial(xy(origin),w,
    [ink,ink,tint(C,.554*S(h,.0,.43)),0x00ffffff],[.0,fall,.48+.52*fall,1.]))
  v.c.drawRect(bounds,pen)
  v.end()
 def body(self,v,t):
  a=self.sky
  u=self.chart(t)
  self.ignitions(v,t,u)
  # Stars and short chords precede the first tint.
  if .692<u<1.51:
   wash=S(u,.703,.981)*(1.-S(u,1.277,1.507))
   a.base.silhouette(v,0xff345caa,.0,.451*wash)
  self.develop(v,t)
  self.scatter(v,t)
  a.bear.threads(v,u+.061*S(t,142.111,142.352),.938)
  self.embroidery(v,t,u)
  a.bear.beads(v,u)
  if 143.52<t<143.972:
   # Let the held figure return, very softly, to the lights that made it.
   linger=breath(t,143.52,143.811,143.965)
   for z,(_,k,accent)in zip(a.bear.pts,a.bear.levels):
    if z.imag<542. or z.real<267.:v.dot(*xy(z),.823+3.03*k,MILK,.551*linger)
  if 141.391<t<142.638:
   z=a.bear.pattern.curves[1]
   flare=breath(t,141.452,142.123,142.299)
   if flare>.001:
    pool(v,*xy(z),43.,43.,C,.134*flare)
    v.star(*xy(z),14.*flare,C,.844*flare,5.*sin(4.091*t),1.157)
  if t<142.48 or t>143.907:return
  # A handful of points remain inside the darker blue coat, in the same places.
  light=S(t,142.48,142.928)*(1.-S(t,143.509,143.879))
  for z,r,phase in a.clean:
   if z.imag>619. or z.real<261. or abs(z-(497.+469.j))<44.:continue
   b=.50+.46*cos(4.74*(t-142.)+phase)
   v.dot(*xy(z),r*.83,C,(.17+.43*b)*light)
  z=a.base.guide['badge']
  r=breath(t,142.823,143.327,143.728)
  if r>.01:ray(v,*xy(z),13.*r,r,-10.,1.021)
  k=breath(t,FIRING-.269,FIRING,FIRING+.216)
  if k>.0:
   led=a.base.view(a.base.foot.toe)
   pool(v,*xy(led),81.,74.,0xffffbc64,.38*k)
 def puppy(self,v,t):
  # The horizon falls away first. Hold the bright edge of the paw long
  # enough for the approaching star to touch it before this layer dissolves.
  if t>=self.gone:return
  if t<=self.fade:return self.body(v,t)
  bounds=sk.Rect.MakeLTRB(32.,.0,951.,946.)
  h=res(t,self.fade,self.gone)
  tip=lerp(949.,-726.,h)
  v.c.saveLayer(bounds,None)
  self.body(v,t)
  p=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
  p.setShader(sk.GradientShader.MakeLinear([(.0,tip),(.0,tip+726.)],
      [0xffffffff,0xf6ffffff,0x35ffffff,0x00ffffff],[.0,.261,.756,1.]))
  v.c.drawRect(bounds,p)
  v.end()
CAST=Watch()
@lru_cache(1)
def passby():
 p,m=stream.root()
 return ((stream.WAKE,1526.-58.j,-503.+382.j),(142.861,1191.+179.j,-503.+291.j),
    (143.263,970.+247.j,-566.+115.j),(143.519,833.+269.j,-369.+173.j),
    (FIRING,790.+314.j,-86.+323.j),(143.792,787.+367.j,-103.+333.j),
    (144.128,682.+450.j,-367.+216.j),(stream.IMPACT,p,m))
def place(t):
 if not stream.WAKE<t<=stream.IMPACT:return old_place(t)
 def read(axis):return keys(t,[(a,axis(b),axis(c))for a,b,c in passby()])
 return complex(read(lambda z:z.real),read(lambda z:z.imag))

def catch(v,t):
 if not FIRING-.318<t<FIRING+.485:return
 g=breath(t,FIRING-.234,FIRING+.011,FIRING+.218)
 z=place(t)
 if g>.001:
  pool(v,*xy(z),91.,96.,GOLD,.34*g)
  ray(v,*xy(z),24.6*g,g,19.,1.133)
 for j,corner in enumerate((21.,110.,278.)):
  h=res(t,FIRING-.032+.016*j,FIRING+.413+.027*j)
  if .0<h<1.:
   p=place(FIRING)+(37.+57.*h)*turn(corner-16.*h)+9.6j*h*h
   v.star(*xy(p),(5.18+2.16*j)*sin(pi*h),GOLD if j!=1 else C,sin(pi*h),14.*h,1.271)


def shower(v,t):
 if t<=142.034 or t>144.625:return
 for j,(when,z,d,r,life,col) in enumerate((
    (142.074,1747.-32.j,-334.+160.j,6.69,1.387,0xffacc7ff),
    (142.497,1984.+646.j,-367.+203.j,8.82,1.349,0xffacc7ff),
    (142.827,1241.-64.j,-387.+213.j,8.93,1.326,C),
    (142.889,1917.+37.j,-431.+190.j,7.72,1.417,MILK),
    (143.099,227.-21.j,-428.+205.j,9.52,1.117,C),
    (143.262,1298.+889.j,-418.+201.j,7.85,1.355,0xff88aeff))):
  k=t-when
  if not .0<k<life:continue
  q=z+d*k
  alpha=.624*S(k,.0,.298)*(1.-S(k,.59*life,life))
  if q.real>989.:alpha*=S(abs(q.imag-498.),324.,361.)
  if q.imag<251.:
   alpha*=S(abs(q-(1060.+125.j)),111.,181.)
   alpha*=S(abs(q-(536.+234.j)),243.,304.)
  if alpha<.005:continue
  h=q-min(k*.89,.417)*d
  stream.line(v,q,h,r,col,alpha,.83)
  stream.point(v,q,r,col,alpha)
def pulse(v,t):
 if not 144.087<t<144.697:return
 z=stream.place(t)
 g=breath(t,144.148,144.387,144.651)
 pool(v,*xy(z),87.,95.,GOLD,.193*g)
 if t<144.248:return
 sprig=dog.tree.sprig(t,0)
 wa=breath(t,144.269,144.442,144.668)
 lamp=S(t,144.338,144.651)
 with v.at(*xy(sprig.p),sprig.sz,sprig.th,sprig.yaw*sprig.sz):
  with v.at():
   v.clipshape(dog.broad(sprig.arc,sprig.flex))
   pool(v,451.-119.*lamp,-17.,85.,104.,C,.493*wa)
  for k in range(2):
   heat=wa*breath(t,144.291+.017*k,144.434+.037*k,144.629+.034*k)
   v.star(442.-63.*lamp-49.*k,-4.-17.*lamp-3.*k,15.*heat,C,.949*heat,11.,1.103)

def stage(v,m=dog.FINAL,meteors=True,subtitles=True,moon=True):
 t=v.t
 if not NEAR<t<FAR or m is not dog.FINAL:
  return old_stage(v,m,meteors,subtitles,moon)
 c=CAST
 c.sky.draw_sky(v,t-141.266,moon)
 if meteors:
  stream.rain(v,t)
  shower(v,t)
 c.puppy(v,t)
 dog.canopy(v,t,c)
 if t>143.1:stream.air(v,t)
 if meteors:
  pulse(v,t)
  stream.wish(v,t)
  catch(v,t)
 if t>=stream.IMPACT:
  import stardrift
  stardrift.gold(v)
 if not subtitles:return
 if t<144.033:dog.words(v,t-141.266)
 if t>143.588:dog.tree.lyrics(v,t)
def install():
 global old_stage,old_place
 if getattr(dog,'_ns_sky',False):return
 old_stage=dog.stage;old_place=stream.place
 dog.stage=stage;stream.place=place
 dog._ns_sky=True
