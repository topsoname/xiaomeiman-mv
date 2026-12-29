"""Follow the brooch through the embroidery hoop into the next drawing.
Both exposures are cut with a single travelling front. Avoid seeing an
empty striped glass in between the two poses, or a stripe across the eyes."""
from paper import *
from dataclasses import dataclass,replace
from contextlib import contextmanager
import stitch_warmth as w
from stitch_warmth import p,h,xy,spool,fade
from indicate import turn
import bodkin36 as light
from steadicam29 import glide
@dataclass(frozen=True)
class Wipe:
 start:float=7411.3
 end:float=7441.8
 first:float=5.7
 last:float=7.88
 before:float=-188.
 after:float=1586.
 offset:float=43.
 soft:float=249.
 hang:float=.73
 old:float=16.6
 new:float=9.
 distance:float=.0
 feather:float=.84
 warp:float=.0
 strength:float=.0
 card:float=.0
 track:float=1.
 plane:float=1.
 rim:float=.0
 def tweak(self,**kw):return replace(self,**kw)
B=Wipe()
drafts={
 'A':None,'B':B,
 'C':B.tweak(start=7412.,end=7442.,before=-126.,offset=78.,soft=113.,strength=.84),
 'D':B.tweak(start=7411.,end=7441.,before=-149.,after=1533.,soft=382.,offset=86.,hang=1.,feather=1.26),
 'E':B.tweak(start=7410.,end=7443.,before=-211.,after=1475.,soft=188.,offset=49.,distance=.68,hang=.933,warp=.463),
 'F':B.tweak(start=7411.,end=7444.,before=-215.,after=1626.,soft=291.,offset=34.,distance=.59,hang=.95,warp=.666,strength=.53)
}
drafts.update({
 'G':B.tweak(offset=245.,soft=232.,hang=.6,old=8.25,new=12.,feather=.83),
 'H':B.tweak(start=7412.3,end=7442.,offset=285.,soft=314.,hang=.76,old=8.71,new=15.8,feather=1.18),
 'I':B.tweak(start=7412.,end=7440.,before=-231.,after=1633.,offset=320.,soft=218.,hang=.93,old=6.9,new=14.,feather=1.15,card=-2.),
 'J':B.tweak(start=7412.3,end=7443.,before=-197.,after=1651.,offset=347.,soft=386.,hang=.89,old=6.2,new=13.24,feather=1.3,card=-2.8),
 'K':B.tweak(start=7413.,end=7445.,before=-229.,after=1693.,offset=328.,soft=244.,hang=.68,old=6.62,new=9.55,distance=.27,warp=.243,feather=1.08,card=-1.62),
 'L':B.tweak(start=7413.15,end=7442.,before=-215.,after=1536.,offset=283.,soft=316.,hang=.48,old=8.37,new=15.33,feather=1.62,card=-1.25)
})
drafts.update({
 'M':B.tweak(start=7411.92,end=7444.96,before=-151.,after=1780.,offset=221.,soft=246.,hang=.68,old=7.9,new=14.,feather=1.12,card=-1.2),
 'N':B.tweak(start=7412.31,end=7443.5,before=-125.,after=1695.,offset=197.,soft=289.,hang=.866,old=7.08,new=14.53,feather=1.32,card=-2.),
 'O':B.tweak(start=7412.14,end=7443.,before=-147.,after=1773.,offset=217.,soft=305.,hang=.708,old=8.42,new=12.22,feather=.6,card=-.6),
 'P':B.tweak(start=7412.4,end=7442.36,before=-148.,after=1604.,offset=174.,soft=241.,hang=.86,old=6.41,new=14.15,feather=1.28,card=-1.2),
 'Q':B.tweak(start=7411.68,end=7443.5,before=-165.,after=1611.,offset=228.,soft=276.,hang=.827,old=7.53,new=15.07,distance=.4,warp=.24,feather=1.06,card=-2.),
 'R':B.tweak(start=7410.82,end=7445.02,before=-202.,after=1790.,offset=256.,soft=289.,hang=.831,old=7.41,new=15.47,feather=1.32,card=-1.5)
})
drafts.update({
 'S':drafts['Q'].tweak(track=.08,plane=.038,rim=.65),
 'T':drafts['G'].tweak(track=.168,plane=.032,rim=.55),
 'U':drafts['P'].tweak(track=.0,plane=.0,rim=.52),
 'V':drafts['Q'].tweak(track=.186,plane=.15,rim=.82,old=7.63,feather=1.16,offset=248.,soft=324.,new=15.67),
 'W':drafts['G'].tweak(track=.0,plane=.0,rim=.484,old=8.25,soft=312.,feather=1.24,new=16.3),
 'X':drafts['O'].tweak(track=.0,plane=.035,rim=.69,old=7.55,feather=1.18)
})
drafts.update({
 'Y':drafts['S'].tweak(track=.046,plane=.033,rim=.486,soft=343.6,feather=1.275,offset=191.62,old=8.734,new=16.322),
 'Z':drafts['S'].tweak(track=.057,plane=.043,soft=329.1,feather=1.213,offset=183.12,old=8.586,new=15.312,rim=.538,end=7445.23),
 'a':drafts['S'].tweak(track=.034,plane=.037,rim=.415,soft=339.7,feather=1.264,offset=189.7,old=8.11,new=16.744,distance=.57,warp=.293),
 'b':drafts['S'].tweak(track=.069,plane=.017,rim=.602,soft=341.,feather=1.243,offset=216.,old=8.31,new=16.01,distance=.63,warp=.367),
 'c':drafts['T'].tweak(track=.075,plane=.024,rim=.462,soft=336.,feather=1.407,offset=149.22,old=8.21,new=15.321,warp=.174),
 'd':drafts['T'].tweak(track=.052,plane=.024,rim=.529,soft=326.,feather=1.31,offset=161.,old=9.25,new=16.91,warp=.317),
 'e':drafts['S'].tweak(track=.052,plane=.033,rim=.464,soft=372.,feather=1.442,offset=185.,old=8.883,new=16.369,distance=.34,warp=.247,after=1588.,before=-183.)
})
chosen=drafts['e']
def gate(t,d):
 f=t*60.
 z,k,rot=p.rise(t)
 origin=lerp(h.FLOWER,z,d.hang)
 distance=d.distance
 axis=turn(130.+12.*S(f,7412.,7434.))
 raw=glide(f,d.start,d.end,d.first,d.last)
 bulk=lerp(d.before,d.after,raw)+distance*238.
 return origin-distance*238.*axis,bulk,axis
def radial(v,t,d,old):
 if d is None:return
 f=t*60.
 z,reach,axis=gate(t,d)
 center=reach+(d.offset if old else -d.offset)*.5
 width=d.soft*(d.feather if old else 1.)
 radius=center+.5*width
 if radius<=.0:
  if not old:v.c.drawPaint(sk.Paint(BlendMode=sk.BlendMode.kClear))
  return
 # Reflect the matte in the line of approach. Only a softly rounded wave
 # of clear ivory separates foreground and background.
 fractions=[];colors=[]
 for u in np.linspace(.0,1.,17):
  px=center+(u-.5)*width
  if px<0.:continue
  q=round(255.*(1.-u*u*(3.-2.*u)))
  fractions.append(float(px/radius))
  colors.append(int((q<<24)|0xffffff))
 if len(colors)<2:
  if not old:v.c.drawPaint(sk.Paint(BlendMode=sk.BlendMode.kClear))
  return
 if fractions[0]>.0:
  u=sat(.5-center/width)
  q=round(255.*(1.-u*u*(3.-2.*u)))
  fractions.insert(0,.0)
  colors.insert(0,int((q<<24)|0xffffff))
 with v.at(*xy(z),1.,degrees(atan2(axis.imag,axis.real)),1.+d.warp):
  mask=sk.Paint(BlendMode=sk.BlendMode.kDstOut if old else sk.BlendMode.kDstIn)
  mask.setShader(sk.GradientShader.MakeRadial((0.,0.),float(radius),colors,fractions))
  v.c.drawPaint(mask)
def field(v,t):
 d=chosen
 f=t*60.
 if d is None or f<7410.42 or f>7442.8:return original(v,t)
 u=t-h.ZERO
 k=S(t,123.451,124.066)
 c=lerp(h.HOOP,1261.+559.j,k)
 r=lerp(h.RADIUS,479.+65.*res(t,p.ZERO,p.DAWN),k)
 v.all(mix(C,p.sky(t),S(t,123.373,123.995)))
 v.dot(*xy(c),r,C)
 tail=1.-S(f,7412.0,7424.34+d.card)
 age=1.-S(f,7414.72,7414.72+d.old)
 if age>.0001:
  with fade(v,age):
   with v.at(*xy(c),r/h.RADIUS):
    v.c.translate(*xy(-h.HOOP))
    if tail>.0001:
     with fade(v,tail):spool.strand(v,t)
    h.hoop(v,u)
    h.display(v,u)
   radial(v,t,d,True)
   if d.strength>.001:
    origin,radius,_=gate(t,d)
    a=S(f,7414.,7419.)*(1.-S(f,7422.,7431.))
    if radius>35. and a>.001:
     with v.at(*xy(origin)):
      v.arc(.0,.0,radius+11.,89.,81.,0xfffffcdf,3.73,.71*d.strength*a)
 with fade(v,S(t,123.558,123.93)):p.lights(v,t)
 writing=1.-S(t,123.418,123.708)
 if writing>.0:
  with fade(v,writing):h.labels(v,u)
def reveal(v,t):
 d=chosen
 f=t*60.
 if d is None or f<7410.42 or f>7444.:return other(v,t)
 if f<=7410.51:return
 z,k,rot=p.rise(t);_,b,r=p.scene(t)
 # Registration point in the unprojected cel just above the ear.
 k1=S(f,7410.71,7410.71+d.new)
 if k1<.001:return
 with fade(v,k1):
  # The pin approaches a still temple, independent of the posture of
  # the girl. Her original head and hand controls remain in their own time.
  dst=p.target(t)
  point=lerp(dst,z,d.track)
  with v.at(*xy(point),lerp(1.,k/b,d.plane),d.plane*(rot-r)):
   v.c.translate(*xy(-dst))
   p.tenderness(v,t)
   if d.track!=1. and f<7436.8:
    with v.at(*xy(dst),b,r):
     v.c.translate(-745.78,-232.71)
     ink=light.clip.gauge(False)[0]
     # Blue-black ink at her temple is darker than the regular type.
     # Overprint a new lock while the front layer, the clasp, is in flight.
     with fade(v,1.-S(f,7431.77,7436.75)):
      v.path(ink,0xff142341,10.66,.177)
      v.path(ink,0xff142341,7.22,.395)
      v.path(ink,0xff142341,5.574)
      v.path(ink,0xff142341)
  if d.rim>.0 and f<7437.:
   u=S(f,7415.,7428.)*(1.-S(f,7431.72,7437.))
   x=1.-S(f,7415.,7431.63)
   with v.at(*xy(z+complex(4.715+8.32*x,5.9+12.06*x)),k,rot):
    v.c.translate(-745.78,-232.71)
    v.path(p.PETALS,0xff071534,.0,d.rim*u)
  radial(v,t,d,False)
  if f>7434.4:
   k2=S(t,123.683,124.209)
   w.halo(v,z,496.+1516.*k2+1071.*(1.-S(f,7434.4,7443.)),501.)
def select(label):
 global chosen
 chosen=drafts[label]
def install():
 global original,other
 if getattr(w,'_calico36',False):return
 light.install()
 original=w.stage;other=w.moment
 w.stage=field;w.moment=reveal;w._calico36=True
