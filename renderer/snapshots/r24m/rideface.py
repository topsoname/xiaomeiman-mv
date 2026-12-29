"""Eyes on the flower. All cues local to the cut over the moon."""
from paper import *
from acting_curves import Curve as K
from acting_body import ramp,hinge,bell

ZERO=173.39
BLUE=0xff142542
SKIN=0xfffdedda
INK=0xff152646
FUR=0xfffef0df
chin=K(-.39,-3.6,.13,-2.7,.48,.66,.87,.89,1.12,-.12,1.53,2.,1.93,4.35,
       2.21,4.8,2.88,-2.32,3.22,-2.12)
focus=K(-.41,-.56,.01,-.38,.21,.13,.76,.02,1.14,.12,1.51,.25,1.758,.84,1.96,1.,2.47,.97,2.883,.03,3.33,-.29)
blink=K(-.11,1.,.758,1.,.859,.0,.906,.0,1.05,1.,2.33,1.,2.425,0.,2.473,0.,2.61,1.)
jaw=K(-.18,.73,.21,.1,.35,.22,.55,.77,.62,.67,.76,.2,.871,.48,1.084,.66,1.155,.19,1.31,.12,
    1.426,.77,1.546,.9,1.827,.71,2.183,.82,2.56,.28,2.95,.5,3.3,.71)
kit=K(-.12,.0,.24,.0,.385,.93,.644,1.,1.71,1.,1.816,.95,1.947,0.,2.39,0.,2.52,.87,2.643,.92,3.28,.98)
ears=K(-.4,.01,.12,.12,.29,.86,.36,.14,.61,.08,.95,-.2,1.36,.0,1.46,.61,1.64,-.21,2.117,.12,2.32,.0,2.49,1.,2.69,-.2,2.99,.01,3.3,.11)
def delay(k,lag=0.,offset=0.):
 return lambda t:k(t-ZERO-lag)+offset

def wind(r):
 r.hair((628,0,1128,444),670,1034,31.,.18,lambda x,y:ramp(420,349,y))
 from stormcollar import wind as cloth
 cloth(r)
 f=r.patch((404,0,1024,471),7)
 # Pivot behind the jaw. The curl on the far right belongs to the wind
 # layer and inherits gradually less of the nod.
 x,y=f.x,f.y
 w=ramp(392,313,y)*ramp(1007,720,x)
 hinge(f,592.,349.,w,1.,delay(chin))
 from hushsong import hinge as jawline
 jawline(r,True)
 # Two layers of motion in the kitten's ears and tail.
 f=r.patch((237,539,378,755),4)
 w=ramp(356,322,f.x)*ramp(726,617,f.y)
 f.wave(.61,1.03-.028*(f.y-566),10*w,3*w)
 f.wave(.88,.723-.016*(f.y-600),3*w,2*w)
 hinge(f,333,698,w,5.6,delay(ears,.17))
 f=r.patch((313,429,543,680),4)
 x,y=f.x,f.y
 weight=ramp(643,595,y)*ramp(447,501,y)*ramp(514,485,x)
 hinge(f,411.,626.,weight,3.4,delay(kit,.047,-.19))
 f.pose(delay(kit,.07),-.4*weight,-3.*weight)
 left=ramp(543,493,y)*ramp(434,377,x)*ramp(447,479,y)
 right=ramp(567,519,y)*ramp(433,488,x)*ramp(461,509,y)
 hinge(f,387,531,left,-11.,delay(ears))
 hinge(f,461,559,right,8.,delay(ears,.048))
 f=r.patch((323,533,481,641),5)
 x,y=f.x,f.y
 m=bell(x,y,396.,573.,31.,29.)*ramp(602.,587.,y)
 f.pose(delay(kit,.073),.31*m,-(y-567.)*.286*m)

def fill(v,pts,c=INK):v.curve(pts+[()],c)
def lashes(v,u):
 a=blink(u)
 b=focus(u)
 # Keep the brow, the bang behind the eyebrow and the cheek hatching.
 fill(v,[(533.,216.),(538,190,549,178,553.,165.),(568.,157.),(576.6,165.),(588,166),(596,182),
         (599.4,189),(610,211.),(602,216.),(588,222),(557.,222),(538.,220)],SKIN)
 fill(v,[(543.,173.),(544.,167.),(554.,163.),(568.,162.),(577.,179.),(601.,194.),
         (592.,211.),(539.,210.)],SKIN)
 v.oval(589.,178.,13.,15.,SKIN)
 # A profile, with the iris hidden by the upper lid. Both lash lines
 # converge on a common arc when the cheek lifts.
 q=np.array
 interp=lambda opened,closed:q(closed)+a*(q(opened)-q(closed))
 bot=interp([[561.5,180.],[573.4,183.],[594.6,213.],[574.4,212.4]],
          [[542.4,213.],[553.,218.],[569.,220.],[584.,209.]])
 top=interp([[558.,173.],[578.,171.],[600.,214.],[585.6,209.]],
          [[542.4,209.4],[552.,212.],[568.,215.],[584.7,205.]])
 p,d,e,r=bot
 h,i,j,k=top
 close=interp([544.2,213.4],[542.4,213.])
 lid=[tuple(p),tuple(np.r_[d,e,r])]
 if a>.01:
  eye=shape(*lid,(565.,216.,*close),(550.-5*(1.-a),201.,*p),())
  v.path(eye,0xfffff9ec)
  with v.at():
   v.clipshape(eye)
   with v.at(557.2+b*4.1,195.6-b*6.8,1,31.5):
    v.oval(0,0,16.6,48.9,BLUE)
    v.oval(-1.35,-9.3,3.73,7.1,C)
    v.oval(3.76,-3.62,3.24,4.31,C)
    v.oval(-.4,12.,6.13,8.3,0xffffd590)
    v.dot(-1.2,13.,2.41,C)
    v.star(.2,4.6,7.21*event(u,1.295,.424)+.01,C)
  fill(v,[tuple(close+(2,-.2)),(549.,211.,554.,213.,555.,216.),
          (548.,215.,543.,216.,540.,213.1)],op(BLUE,S(a,.15,.77)))
 fill(v,lid+[tuple(k),tuple(np.r_[j,i,h])])
 for index,t in enumerate(((-3,-12),(-12,-7),(-14,.8),(-12,5.5))):
  base=(h*.69+p*.31)+(2,-1+index*.88)
  end=base+q(t)*(.68+.32*a)
  mid=base+q(t)*.68+(1.4,-.19)
  fill(v,[tuple(base+(3,2.6)),(*tuple(mid+(0,1.63)),*end),(*tuple(mid+(0,-1.5)),*tuple(base+(2,-1.7)))])
 for index,s in enumerate((.53,.705,.84)):
  c=(1-s)**3*h+3*s*(1-s)**2*i+3*s*s*(1-s)*j+s**3*k
  end=c+(9.1*a+1.4,(index-1)*1.81-1.17)
  fill(v,[tuple(c+(-1.7,-3.9)),(*tuple(c+(2.53,.7)),*end),(*tuple(c+(5.,2.17)),*tuple(c+(-1.94,1.7)))])
 fill(v,[tuple(r+(0,-2)),tuple(k+(-2,-.4)),tuple(k+(3,3)),tuple(r+(0,.7))])
 if a>.04:
  v.curve([(558.-5*(1-a),168.+28*(1-a)),(566.,164.+27*(1-a),576.,171.+17*(1-a),584.,180.+12*(1-a))],INK,1.87,S(a,.04,.73))
  v.line(587.,172.+12*(1.-a),592.,180.+12*(1.-a),INK,2.34,S(a,.14,.9))
 v.line(567,214.8,569.7,215.44,BLUE,1.97,S(a,.44,1))

def kitten(v,t):
 k=kit(t)
 v.oval(380.,541.6,28.,18.,FUR)
 v.oval(425.4,545.3,40.,22.4,FUR)
 v.oval(437.,551.,13.8,8.6,FUR)
 # Nose and the characteristic paired dots of light from the jump level.
 fill(v,[(389.2,553.8),(390.,551.5,396.8,551.6,398.,554.),(394.3,557.8),(393.,557.8)])
 g=K(0.,-.65,1.21,-.38,1.72,.26,2.15,.68,2.71,.93,3.12,.51)(t)
 for x,y,s in [(380.73,543.8,-1.),(424.7,546.,1.)]:
  size=1.+.156*s
  with v.at(x,y-1.1*k,size,6.5*s+5.,1.):
   q=lambda op,closed:np.array(op)*k+np.array(closed)*(1-k)
   top=q([(-10.,8.5),(-13.,-10.2),(5.2,-15.6),(9.,-5.3)],
         [(-11.5,3.1),(-5.,-9.4),(5.1,-9.4),(12.,3.18)])
   rim=q([(-10.,8.),(-16.,-10.),(5.3,-20.9),(11.02,-6.3)],
         [(-13.,1.2),(-5.4,-13.),(6.25,-14.),(13.4,3.9)])
   p,d,e,z=top
   h,i,j,l=rim
   if k>.01:
    with v.at():
     eye=shape(tuple(p),tuple(np.r_[d,e,z]),
           tuple(q([12.2,-.9,11.8,4.31,9.,8.8],[11.,4.,10.,3.,11.,3.])),
           tuple(q([3.5,7.2,-5.1,7.38,-10.,8.61],[6.1,-8.8,-5.61,-8.8,-11.5,3.])),())
     v.clipshape(eye)
     v.path(eye,C)
     with v.at(g*2.15-1.21,6.-6.17*k,1.,11.):
      v.oval(.3,-2.1,17.61,26.21,BLUE)
      v.oval(-.48,-5.,5.74,6.81,C)
      v.oval(-4.2,4.71,4.5,5.71,C)
      a=event(t,1.389,.357)
      if a>.001:v.star(-.25,-4.62,7.1*a,C,1,-29+33*a,.79)
   fill(v,[tuple(p),tuple(np.r_[d,e,z]),tuple(q([11.6,.31,11.31,4.81,9.,8.91],[13.3,6.5,12.1,3.,12.,4.])),
        tuple(q([13.,6.,14.,-.31,11.,-6.33],[14.3,7.,14.,5.3,13.4,3.9])),
        tuple(np.r_[j,i,h]),tuple(q([-10.,8.],[-14.,4.6])),tuple(q([-10.,8.],[-11.3,4.6]))])
def original(canvas,t):
 v=Paper(canvas,t)
 u=t-ZERO
 lashes(v,u)
 kitten(v,u)
