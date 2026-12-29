"""Keep the smile visible until the paper banks away from the closed eye.
The near blade passes in front of the upper arc of the girl's silhouette."""
from breeze6_stage import *
A=63.662
B=64.981
DX=K(A,.0,63.847,9.,64.105,73.,64.195,173.,64.277,239.,64.394,300.,64.566,382.,64.763,475.,64.917,549.)
DY=K(A,.0,63.799,14.,63.926,-5.,64.039,-26.,64.153,-92.,64.297,-303.,64.45,-412.,64.604,-497.,64.79,-605.,64.959,-679.)
SIZE=K(A,1.,63.757,.97,63.934,1.011,64.063,.946,64.154,.786,64.277,.478,64.421,.28,64.578,.191,64.918,.149)
BANK=K(A,1.,63.783,.976,63.941,1.061,64.069,1.,64.172,.853,64.241,.57,64.313,-.018,64.465,-.873,64.716,-.978,64.922,-.665)
TURN=K(A,.0,63.811,3.,63.943,-1.8,64.102,-4.4,64.184,-1.,64.227,4.7,64.315,29.4,64.384,20.6,64.552,-12.,64.767,-28.,64.939,-34.)
def placement(t):
 u=t-leaf.START
 z=complex(leaf.X(u)+DX(t),leaf.Y(u)+DY(t))
 return z,leaf.W(u)*SIZE(t),leaf.ROLL(u)+TURN(t),leaf.FOLD(u)*BANK(t)
def main(v,t):
 if t>=64.894:return
 u=t-leaf.START
 z,w,theta,h=placement(t)
 k=breath(t,63.667,64.15,64.857)
 with window(v,683.,-81.,1356.,1081.,1.):
  if h<=0.:leaf.close(v,u,complex(DX(t),DY(t)),TURN(t),SIZE(t),BANK(t),stem=1.-.827*breath(t,64.166,64.255,64.355))
  else:pup.leaf(v,*xy(z),w,theta,max(.039,h),mix(0xffffbb54,0xfff37c42,S(t,64.31,64.456)),0xfffff1cb)
  if k>.0:
   vec=turn(theta)*w
   # A controlled glancing light on the upper face. Leave the smile in ink.
   gradient(v,z-.371j*vec,z+.195j*vec,
      [tint(0xff8caee7,.467*k),tint(0xff547ae1,.121*k),tint(0xff5c4881,.023*k)],
      [.0,.353,1.],sk.BlendMode.kSrcATop)
   aura(v,z+vec*.384-vec*.142j,.275*w,0xffffdf8b,.353*k)
  turn_=S(t,64.204,64.32) if h<=.0 else .0
  if turn_>.0:
   gradient(v,z-.467j*w,z+.287j*w,
    [tint(0xff7193d7,turn_*.724),tint(0xff9eb6e0,turn_*.731)],mode=sk.BlendMode.kSrcATop)
  if abs(h)<.376:
   peak=1.-S(abs(h),.077,.376)
   with v.at(*xy(z),w/460.,theta):
    if h>.0:
     v.curve([(-331.,7.),(-303.,3.,-268.,-6.,-212.,-7.),
         (-266.,2.,-294.,7.,-324.,18.),()],0xfff6a445,a=.93*peak)
    v.curve([(-224.,.0),(-76.,-39.,91.,-21.,225.,0.),
      (113.,-3.,-124.,4.,-224.,.0),()],0xffffc65b,a=peak)
def pair(v,t):
 # The two outer leaves clear opposite edges before the upper strand of
 # hair arrives there. The wind shares a direction, not a period.
 if t<63.944:return bay.twoleaves(v,t)
 u=t-leaf.START
 q=S(u,.1,1.72)
 k=S(t,63.978,64.453)
 z=complex(944.+165.*cos(2.08*u+.35)-43.*k,86.+106.*q-330.*k)
 pup.leaf(v,*xy(z),159.-21.*q,-51.+33.*sin(u*2.53)-14.*k,.801-.38*sin(u*3.7),C,R)
 k=S(t,64.044,64.547)
 right=1992.+123.*S(t,63.944,64.397)-341.*S(u,.144,1.471)
 z=complex(right+347.*k,754.+175.*S(u,.037,1.395)+15.24*sin(6.*u)-116.*k)
 pup.leaf(v,*xy(z),171.+32.*q,-52.+37.*sin(2.61*u-.5)+34.*k,.941-.37*cos(5.5*u),R,C)
 if u<1.706:leaf.motes(v,u)
def sky(v,t):
 u=t-leaf.START
 warm=S(t,63.923,64.692)
 v.all(mix(P,C,warm))
 blue=S(t,63.902,64.326)
 if blue>.0:
  x,y,r=bay.sea(t)
  v.dot(x,y,r,mix(C,L,S(t,64.14,64.443)),blue)
  bay.air(v,t,S(t,64.156,64.57))
 gone=S(t,63.978,64.217)
 if gone<1.:
  with bay.wash(v,1.-gone):
   leaf.cloud(v,-73.+u*21.,154.,496.)
   leaf.cloud(v,2008.-45.*u,683.,456.)
   leaf.wake(v,u)
   leaf.corner(v,u)
 clear=S(t,64.173,64.315)
 if clear<1.:
  with bay.wash(v,1.-clear):leaf.lyrics(v,u)
 if t>64.18:bay.letters(v,t)
 pair(v,t)
 if t>=bay.TAKE:
  bay.current(v,t)
  bay.seeds(v,t)
def face(v,t):
 if t<=64.104:return
 if t>=64.611:return bay.act(v,t)
 a=S(t,64.116,64.346)
 center=complex(646.+1842.*S(t,64.074,64.651),418.)
 with window(v,739.,-23.,1342.,1179.,a):
  bay.act(v,t)
  gradient(v,center-549.-131.j,center+341.+84.j,[WH,0x00ffffff],[.06,.991],sk.BlendMode.kDstIn)
def change(v,draw):
 t=v.t
 sky(v,t)
 face(v,t)
 main(v,t)
def install():mount('bank',A,B,change)
