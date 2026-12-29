"""Gulls, just above the mooring posts.
Forward, down, towards the spectator. Shoulder, elbow, wrist, primaries.
The wingtips travel a different path on recovery.
"""
from paper import *
from cmath import phase
from indicate import turn,xy,keys
from acting_curves import Curve as K
from curiosity import close
from dataclasses import dataclass
import numpy as np

# Flight fraction zero is the upper limit of the elbow. The primaries
# are still coming up when the humerus has already turned over.
UPPER=K(0.,57.,.081,48.,.22,18.,.374,-25.,.441,-33.,
        .519,-27.,.708,12.,.873,51.,1.,57.)
RADIUS=K(0.,66.,.074,68.,.23,20.,.405,-34.,.483,-39.,
         .59,-23.,.72,21.,.875,59.,1.,66.)
TIP=K(0.,39.,.103,57.,.207,36.,.329,-13.,.492,-54.,
      .584,-61.,.746,-39.,.887,6.,1.,39.)
FOLD=K(0.,.241,.109,.013,.191,.0,.419,.0,.542,.167,
       .694,.934,.78,1.,.907,.668,1.,.241)
BOB=K(0.,.744,.12,1.,.29,.094,.476,-.83,.594,-1.,.756,-.351,1.,.744)
FAN=K(0.,.31,.21,.74,.337,.95,.56,.56,.786,.182,1.,.31)

@dataclass(frozen=True)
class Pose:
 cycle:float=0.
 power:float=1.
 yaw:float=26.
 bank:float=6.
 tilt:float=0.
 spread:float=1.
 pitch:float=0.
 look:float=0.
 length:float=1.
 blink:float=0.
 feet:float=1.
 height:float=0.
 advance:float=0.
 lift:float=0.
 air:float=0.
 free:float=0.
 @property
 def f(self):return self.cycle%1.
 def view(self,p):
  x,y,z=p
  yaw=radians(self.yaw);a=radians(self.bank)
  return complex(cos(yaw)*x-sin(yaw)*z,
                y*cos(a)+(sin(yaw)*x+cos(yaw)*z)*sin(a))
 def wing(self,j):
  f=self.f
  q=self.power
  a=self.spread
  b=S(a,.0,.823);c=S(a,.08,.92);d=S(a,.245,1.)
  fold=q*FOLD(f)
  def reach(l,s,o):
   m=radians(s);n=radians(o)
   return l*np.array((sin(m),-cos(m)*sin(n),j*cos(m)*cos(n)))
  A=np.array((12.,-8.,j*10.5))
  e=lerp(16.,UPPER(f),q)+6.*j*self.air
  w=lerp(21.,RADIUS(f),q)+8.*j*self.air
  t=lerp(-9.,TIP(f),q)+10.*j*self.air
  E=A+reach(30.,lerp(-83.,-30.-31.*fold,b),lerp(1.,e,b))
  W=E+reach(37.,lerp(81.,22.+31.*fold,c),lerp(53.,w,c))
  T=W+reach(88.,lerp(-83.,-20.-24.*fold,d),lerp(-15.,t,d))
  return A,E,W,T

def curve(v,c,a,*pts,sw=0):
 cmd=[]
 for p in pts:
  if isinstance(p,(list,tuple)):
   cmd.append(tuple(b for q in p for b in xy(q)))
  else:cmd.append(xy(p))
 v.curve(cmd,c,sw,a)
def positions(q,j):
 return tuple(q.view(p) for p in q.wing(j))
def perimeter(zs):
 return shape(*[tuple(dd for z in row for dd in xy(z)) if isinstance(row,tuple) else xy(row) for row in zs])
def viewscale(q):
 return 1.-S(q.spread,.1,.9)*.274*S(q.yaw,18.,62.)
def pen(v,q,j,outline=False,bones=False):
 a,e,b,t=positions(q,j)
 p=S(q.spread,.0,.95)
 f=q.power*FOLD(q.f)
 active=1.-.28*f
 scale=viewscale(q)
 c=L if j>0 else J
 # The base is covered by the mantle. The elbow bends earliest and
 # lifts the leading edge. The wrist carries the long pointed hand.
 shoulder=lerp(15.-11.j,a+6.+0.j,p)
 wrist=lerp(7.-18.j,b+8.-1.j,p)
 tip=lerp(-77.-7.j,t,p)
 shaft=tip-wrist
 norm=abs(shaft)
 u=shaft/(norm+.001)
 lead=wrist-shoulder
 arch=q.view((8.,-2.,0.))
 tuck=lerp(0.,1.,S(p,.26,.92))
 depth=lerp(24.,48.*active,tuck)
 chord=complex(-depth*(.6+.4*scale),.21*depth+(.66+.35*f)*q.bank*p)
 wristback=lerp(-28.+6.j,wrist+chord,p)
 root=lerp(-43.-1.j,complex(-34*scale,4.5)+.08*lead,p)
 crest=lerp(-13.-25.j,shoulder+.37*lead+(.03+.28*tuck)*(e-shoulder)+arch,p)
 # Sweep the round forewing into the leading edge, with a slight wrist break.
 top0=(lerp(3.-25.j,crest,p),lerp(9.-23.j,wrist-.31*lead+arch*.49,p),wrist)
 top1=(lerp(-28.-30.j,wrist+.23*shaft+arch*.49,p),lerp(-32.+1.j,tip-.21*shaft+arch*.69,p),tip)
 inner=lerp(-40.+8.j,wrist+.46*shaft+.59*chord,p)
 end=lerp(-56.+2.j,wrist+.72*shaft+.34*chord,p)
 knife=lerp(-52.-4.j,tip-.184*shaft+.123*chord,p)
 notch1=lerp(-60.+1.j,tip-.176*shaft+.156*chord,p)
 notch2=lerp(-52.+2.j,tip-.214*shaft+.213*chord,p)
 edge=[shoulder,top0,top1,
       (tip-.071*shaft+.135*chord,knife),notch1,
       (notch1-.043*shaft+.096*chord,end),notch2,
       (end+.152*chord,inner-.11*chord,inner),
       (wristback+.24*shaft,wristback+.15*lead,wristback),
       (wristback-.25*lead-.083*chord,
        lerp(-42.+4.j,root+.31*lead-.03*chord,p),root),
       (-14.+11.j,15.+6.j,shoulder),()]
 path=perimeter(edge)
 v.path(path,c)
 v.path(path,c,2.9)
 with v.at():
  v.clipshape(path)
  if j>0:
   knee=lerp(-18.-13.j,wrist+.27*chord,p)
   v.path(perimeter([shoulder,top0,top1,(tip-.14*shaft+.22*chord,knee+.33*shaft,knee),
     (knee-.33*lead,shoulder-.21*lead+16.j,shoulder),()]),C,0,.88*p)
  # Sea blue tips, cut at a bias across the primaries.
  m=wrist+shaft*.675
  cross=1j*u
  pt1=m+cross*87.+16.*u
  pt2=m-cross*87.-16.*u
  v.path(perimeter([pt1,pt2,tip+u*32.-87.*cross,tip+u*32.+87.*cross,()]),N)
 if outline:v.path(path,N,2.5)
 if bones:
  v.poly([xy(x) for x in (a,e,b,t)],R,2)
  for x in (a,e,b,t):v.dot(*xy(x),3.4,P)
def head(q):
 r=turn(-180.*q.look-(q.yaw-6.)*.64*S(q.spread,.14,.94))
 x=(34.+14.*q.length)*viewscale(q)+6.5*(r.real-1.)
 y=-32.+19.*q.length+3.6*sin(q.look*pi)+q.pitch
 rad=18.9-1.3*q.length
 return r,complex(x,y),rad
def hull(v,q,outline=False):
 r,m,rad=head(q)
 h=24.-6.*q.length
 k=viewscale(q)
 u=turn(9.+50.*q.length+6.*q.look)
 b=turn(156.+21.*q.length)
 z=m+u*rad;w=m+b*rad
 p=perimeter([z,(z+15j*u,complex(25*k,h),1j*h),
              (complex(-19*k,h),complex(-35*k,9),complex(-51*k,-2)),
              (complex(-39*k,-8),complex(-31*k,-19),complex(-13*k,-19)),
              (complex(4*k,-19),w-7j*b,w),m,z,()])
 v.path(p,C)
 if outline:v.path(p,N,2.4)
def tail(v,q):
 progress=q.spread
 spread=(q.power*FAN(q.f)*.7+.3)*progress
 with v.at(-22.*viewscale(q),.1,viewscale(q),-1.+5.*sin(tau*q.f)*q.power*progress):
  v.curve([(1,-6.),(-24,-7.,-42.,-9.,-59.,-16.-3.*spread),
     (-58.,-10.-5.*spread),(-56.,-8.-3.*spread),(-60.,-8.-3.*spread),
     (-58.,-3.-2.*spread),(-54.,-1.),(-56.,0.),
     (-37.,3.+11.*spread,-18.,4.,-1.,10.),()],C)
def face(v,q):
 r,m,rad=head(q)
 with v.at(*xy(m),rad/19.,-q.tilt*.717+8.*q.look):
  v.dot(0.,0.,19.,C)
  see=1.-q.blink
  for j in (1.,-1.):
   eye=r*turn(-j*70.)
   vis=1.-S(eye.imag,-.496,.0)
   if vis>.01:
    xx=13.7*eye.real
    if see>.04:v.oval(xx,-2.7,7.8-1.85*abs(eye.real),8.1*see,N,vis)
    if see<.6:v.bar(xx,-2.7,7.,0.,N,2.6,(1.-S(see,.03,.6))*vis)
  bx=15.*r.real
  side=abs(r.real)
  with v.at(bx,2.8,1. if r.real>=0 else -1.,0.,1.):
   # The frontal bill is symmetric. The lower and upper edges retain
   # winding as the bird looks across the lens to the departing train.
   w=S(side,.0,.92)
   v.curve([(-6.+2.*w,0.),
     (-5.+2.*w,-4.,-3.+7.*w,-4.,7.*w,-4.),
     (3.+11.*w,-4.,5.+15.*w,-4.+3.*w,6.+17.*w,0.+2.*w),
     (6.+19.*w,2.+1.5*w,3.+20.*w,5.-1.*w,21.*w,8.-2.26*w),
     (-3.,5.,-6.+2.*w,2.+1.5*w,-6.+2.*w,0.),()],P)
@dataclass(frozen=True)
class Toes:
 hip:complex
 hock:complex
 pad:complex
 tip:complex
 bearing:float
def leg(q,j):
 # Inverse kinematics in the bird's own plane. The sole keeps a fixed
 # contact point on the post through the whole crouch and final push.
 side=-j*9.2
 deep=min(1.,q.feet)
 d=turn(-q.tilt)
 hip=complex(-1.6+side,5.9+5.8*q.lift)
 home=complex(side-2.,42.)
 angle=q.lift*18.
 toe=14.*turn(lerp(angle-q.tilt,159.+side*.971,deep))
 tipfixed=(home+14.-complex(q.advance,q.height+q.free))*d
 padfixed=tipfixed-toe
 pad=lerp(padfixed,hip+complex(-33.+.16*side,6.-.25*side),deep)
 line=pad-hip
 L=abs(line)
 h=sqrt(max(0.,21.38**2-(.5*L)**2))
 hock=(hip+pad)*.5+1.j*line/L*h*(.61+.25*deep)
 return Toes(hip,hock,pad,pad+toe,L)
def walk(v,q):
 for j in (-1.,1.):
  foot=leg(q,j)
  c=mix(P,R,.45 if j<0 else .13)
  v.poly([xy(p) for p in (foot.hip,foot.hock,foot.pad)],c,4.6)
  v.line(*xy(foot.pad),*xy(foot.tip),c,4.25)
  with v.at(*xy(foot.pad),1.,degrees(phase(foot.tip-foot.pad))):
   v.curve([(-3.,2.),(-2.,-4.,4.,-5.,9.,-2.),(15.,2.),()],c)
def bird(v,q,outline=False,bones=False):
 with v.at(0.,0.,1.,q.tilt):
  pen(v,q,-1,outline,bones)
  walk(v,q)
  tail(v,q);hull(v,q,outline)
  pen(v,q,1,outline,bones);face(v,q)

# Time zero is release of the last toe. Fore and hind joints fold in
# different orders. Carried by a short push first, the wing catches up.
CROUCH=K(-.536,0.,-.343,-3.,-.231,-2.,-.127,8.5,-.087,9.1,-.039,2.4,
         .0,-5.,.061,-15.6,.144,-17.,.241,-28.)
STEP=K(-.37,0.,-.22,-2.,-.137,-4.,-.068,1.,0.,9.,.08,19.,.216,45.)
OPEN=K(-.184,0.,-.133,.112,-.085,.367,-.028,.845,.032,1.)
PITCH=K(-.479,0.,-.312,-5.,-.155,12.,-.102,10.,.011,-13.,.125,-8.,.285,3.,.36,0.)
def drawing(t,j=0):
 length=S(t,-.111,.21)
 stand=1.-S(t,-.23,-.135)
 watch=(1.-S(t,-.584+j*.036,-.295+j*.022))
 f=max(.0,t-.017)*2.65
 return Pose(f,1.,lerp(14.,49.,S(t,-.127,.151)),lerp(10.,-11.,S(t,-.103,.188)),
    PITCH(t),OPEN(t),3.5*event(t,-.159,.151),watch,length,
    close(t,-.476,.047,.057,.084),S(t,0.,.186),
    CROUCH(t)+1.47*sin(6.1*t+.4*j)*stand,STEP(t),S(t,-.056,.056),.05,9.5*S(t,.0,.075))
