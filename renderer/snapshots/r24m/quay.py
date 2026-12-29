"""The gulls on the three piles watch the train come in, then lift together.
Positions in the unscaled seafront drawing, where the track's tangent is at 797.
"""
from paper import *
from indicate import xy,keys,turn
from dataclasses import dataclass,replace
import harbourgull as gull
from acting_curves import Curve as K
@dataclass(frozen=True)
class Moor:
 x:float
 y:float
 scale:float
 fly:float
 freq:float
 routeX:tuple
 routeY:tuple
POLES=(
 Moor(882.,1045.,.868,1.442,2.694,
      ((0.,0.,0.),(.165,11.,112.),(.464,67.,282.),(.979,209.,311.),
       (1.513,378.,353.),(1.971,542.,396.),(2.5,796.,468.)),
      ((0.,0.,0.),(.31,-13.,-51.),(.514,-19.,0.),(.932,-5.,28.),
       (1.211,2.,0.),(1.614,-20.,-101.),(2.053,-99.,-212.),(2.45,-232.,-350.))),
 Moor(1193.,1084.,.748,1.801,2.973,
      ((0.,0.,0.),(.19,20.,191.),(.5,119.,386.),(.945,302.,421.),
       (1.345,483.,436.),(1.824,681.,437.),(2.3,901.,411.)),
      ((0.,0.,0.),(.27,-41.,-133.),(.50,-71.,-94.),(.81,-99.,-78.),
       (1.274,-147.,-267.),(1.549,-258.,-511.),(2.03,-571.,-513.))),
 Moor(1525.,1005.,1.041,2.143,2.432,
      ((0.,0.,0.),(.161,10.,145.),(.531,179.,531.),(.824,297.,303.),
       (1.103,347.,90.),(1.403,367.,66.),(2.,464.,154.)),
      ((0.,0.,0.),(.196,-19.,-162.),(.501,-55.,-214.),(.827,-190.,-558.),
       (1.163,-387.,-662.),(1.45,-634.,-740.),(1.91,-952.,-603.))))
def stage(u,j):
 m=POLES[j]
 t=u-m.fly
 q=gull.drawing(t,j)
 phase=max(t-.012,0.)*m.freq
 stretch=S(t,.093,.326)
 eye=S(t,(-1.24,-1.19,-1.36)[j],(-.966,-.934,-1.04)[j])
 blink=gull.close(t,-1.103+.074*j,.062,.011,.117)
 look=q.look*eye
 # The leader holds a glide. The two younger birds are still climbing.
 rise=S(t,.87,1.56-.26*(j==2))
 glide=S(t,.606-j*.106,.924-j*.091)*(1.-S(t,1.07,1.415))
 power=1.-.887*glide
 if not j:power*=1.-.92*S(t,1.583,1.943)
 roll=S(t,(1.27,.81,.406)[j],(2.28,1.627,1.245)[j])
 pitch=-(24.+j*9.)*roll
 tilt=q.tilt+stretch*(4.1*glide+pitch-4.2*gull.BOB(phase%1.)*power)
 scale=m.scale*(1.+.19*S(t,.21,.801)-(.092+j*.051)*rise)
 top=m.x+1j*m.y
 lever=m.scale*(complex(q.advance,q.height-42.))
 slide=complex(keys(t,m.routeX),keys(t,m.routeY))
 fly=stretch*(9.*power*gull.BOB(phase%1.)+2.5*sin(t*11.68-j))
 # Unweight before the first power stroke. The tip sweeps low as the
 # wrist opens. Let the leg impulse bring it clear of its own support.
 hop=(24.,14.,14.)[j]*S(t,.0,.154)*(1.-S(t,.215,.389))
 pos=top+lever+slide+1j*(fly-hop)
 return pos,scale,replace(q,cycle=phase,yaw=q.yaw+stretch*(6.*glide+4.6*sin(5.49*t+j)+3.*roll),
         bank=q.bank-stretch*(12.7*sin(3.85*t-j*.3)+11.*roll),
         tilt=tilt,look=look,air=.4*roll,power=power,blink=blink+q.blink,
         pitch=q.pitch-4.*event(t,-1.34+.094*j,.493))
def timber(v,u):
 for i in (2,0,1):
  m=POLES[i]
  with v.at(m.x,m.y,m.scale):
   v.box(-31.,0.,62.,424.,N)
   v.oval(0.,0.,62.,14.,N)
   for j in range(2):
    v.bar(0.,14.+8.*j,60.,-4.,F if j else C,6.6)
   v.line(-21.,35.,-21.,216.,L,2.1,.34)
   v.line(12.,63.,12.,216.,L,2.1,.34)
def birds(v,u,omit=(),bones=False):
 for j in (1,0,2):
  if j in omit:continue
  p,k,q=stage(u,j)
  with v.at(*xy(p),k):
   gull.bird(v,q,bones=bones)
