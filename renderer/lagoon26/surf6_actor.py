"""The eyes find an object before the head. In the close angle the near
whiskers rise with the release, leaving a clear line above the shoulder."""
from paper import *
from indicate import xy,turn,keys
from surf6_glass import START,MARK,END
import notice,kitlook as kit,detent,cabinet
from relay import pool,ray
class Take(notice.Take):
 def __init__(self,u,style=2):
  super().__init__(u,style)
  t=u+START
  if not START<t<END:return
  # The chest lifts to carry the raised arm. Preserve the downward
  # glance without cutting the cheek through the rewind knob.
  brace=S(t,183.062,183.483)*(1.-S(t,185.102,185.403))
  hold=S(t,184.79,185.022)*(1.-S(t,185.097,185.289))
  center=S(t,184.327,184.732)*(1.-S(t,184.785,185.027))
  wake=event(t,185.661,.543)
  delta=complex(1.97*brace+1.01*hold,-8.38*brace-2.18*hold+3.4*center-3.6*wake)
  # Give the emerging wrist air between the two dials and the lower
  # cheek. A quick glance follows it just above the button, then settles.
  check=event(t,183.605,.658)
  look=S(t,183.791,183.89)*(1.-S(t,184.059,184.237))
  delta+=complex(18.1*check,-1.6*check)
  self.head+=delta
  self.tie+=delta
  self.body+=delta
  self.pitch+=1.33*brace+.71*hold-2.09*check
  self.eye+=complex(-.147*look,-.298*look)
  self.eye+=complex(-.062*brace,.111*brace)
_fan=notice.fan
def fan(q):
 t=START+q.t
 if not START<=t<END:yield from _fan(q);return
 for i,(a,b,d,w) in enumerate(_fan(q)):
  if i<3:
   dt=t-.009*i
   lead=event(dt,185.087,.179)
   shake=S(dt,185.606,185.824)*(1.-S(dt,186.067,186.324))
   up=(12.41+1.12*i)*lead+(10.86+1.51*i)*shake
   d+=complex(1.27*shake+.73*lead,-up)
   b+=complex(.327*shake,-(.64-.228*lead)*up)
  yield a,b,d,w
_gesture=detent.gesture
def gesture(f,r,style=0):
 q=_gesture(f,r,style)
 t=MARK+r.t
 if not 184.88<t<185.903:return q
 # The lid softens for the first click. A short look towards the viewer
 # anticipates the lift of the muzzle and a much longer held wink.
 q.lids=tuple(p-(.132 if i==0 else .106)*event(t-i*.007,184.941,.198)
    for i,p in enumerate(q.lids))
 lead=event(t,185.014,.129)
 q.eye+=complex(.128*lead,-.113*lead)
 # A small transfer of weight to the shoulder. Keep this after the first
 # response rather than having the head and paw move in lockstep.
 force=event(t,185.459,.302)
 spring=event(t,185.684,.207)
 q.head+=complex(-1.38*force+.72*spring,3.06*force-1.48*spring)
 q.pitch+=.733*force-.489*spring
 q.tie=q.head+complex(44.,37.5)*q.s*turn(q.neck)
 return q
_head=notice.head
def pupil(v,s,slit,look,bliss):
 kit.iris(v,s,slit,look,bliss)
 a=sat(slit)
 t=v.t
 if a<.567:return
 glint=S(t,184.12,184.739)*(1.-S(t,185.723,186.184))*S(a,.568,.914)
 focus=event(t,184.869,.332)
 fire=event(t,185.503,.191)
 if glint<.001:return
 # The warm lower catchlight follows the near side of the lens. A
 # brief star appears inside the existing open eye, never on the lid.
 x=look.real*3.95
 y=look.imag*1.6-2.84
 with v.at(x+3.42,max(y-2.44,-7.28*a)):
  pool(v,.0,.0,4.76,4.39,0xffffdf9b,min(.82,.107*glint+.61*fire))
  v.oval(.31,-.46,4.11*a**.52,4.62*a**.59,WH,.873*glint)
  if fire>.0 and s>0:
   v.star(.0,.0,4.68*fire,WH,.941*glint,7.1)
 with v.at(x-5.1,y+2.88):
  v.oval(.0,.0,2.89*a**.65,3.1*a**.65,0xffffd58d,
   (.34+.44*focus+.19*fire)*glint)
def head(v,q):
 if not 184.12<v.t<186.184:return _head(v,q)
 with v.at(*xy(q.head),q.s,q.tilt):
  kit.face(v,q.age,q.yaw,q.pitch,q.jaw,q.lids,q.eye,q.blush,fan(q),soft=True,liner=pupil)
  notice.clip(v,q)
def install():
 if getattr(notice,'_surf6_act',False):return
 notice._surf6_act=True
 notice.Take=Take
 notice.fan=fan
 detent.gesture=cabinet.gesture=gesture
 notice.head=head
