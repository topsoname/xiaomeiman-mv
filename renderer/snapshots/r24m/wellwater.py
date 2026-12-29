"""A drop, five secondary beads and the moving horizon.
The third ripple is the circle framing the next portrait. The changes of
angle apply to the crest, the wet crown, the reflected light and the
incoming flower together.
"""
from paper import *
from indicate import xy,turn
from cmath import phase
from dataclasses import dataclass
from acting_curves import Curve as K
import tearglass as tg
from tearglass import LAND,G,WATER

@dataclass(frozen=True)
class Basin:
 pitch:float=11.4
 focal:float=2120.
 def point(self,x,z,h=0.):
  a=radians(self.pitch)
  s,c=sin(a),cos(a)
  q=self.focal/(self.focal-z*c-h*s)
  return q*(x+(s*z-c*h)*1j)
 def jet(self,x,z,r,h=0.,angle=0.,end=tau,n=151):
  u=np.linspace(angle,end,n)
  return self.point(x+r*np.cos(u),z+r*np.sin(u),h)

def expand(t):
 if t<=0:return 0.
 return 865.*(1.-exp(-1.56*t))+128.*sqrt(t)

UP=K(0.,0.,.023,19.,.057,35.,.074,37.9,.113,22.,.171,6.8,.234,0.)
CORE=K(0.,0.,.05,-48.,.089,-57.,.117,-41.,.149,-7.,.176,25.,
 .199,61.,.233,85.,.246,87.,.293,58.,.342,7.,.376,-7.8,.444,4.1,.525,0.)
RAIL=K(0.,0.,.009,22.,.028,45.,.056,73.,.102,92.,.16,103.,.24,126.)

@dataclass(frozen=True)
class Ball:
 issue:float
 base:float
 direction:float
 radius:float
 speed:float
 upward:float
 altitude:float
 def at(self,t):
  u=t-self.issue
  h=self.altitude+self.upward*u-.5*G*u*u
  planar=(self.base+self.speed*u)*turn(self.direction)
  return planar.real,planar.imag,h
 @property
 def back(self):
  return self.issue+(self.upward+sqrt(self.upward**2+2.*G*self.altitude))/G

# Release angle is on the water plane. Secondary drops begin at
# different times, attached to the crown until then.
BUDS=((.061,9.,8.,393.,157.,.96),(.079,68.,5.78,318.,107.,.74),
      (.067,120.,9.27,367.,126.,1.06),(.073,194.,6.17,441.,167.,.63),
      (.075,304.,7.4,272.,196.,.93))
def crown(t,theta):
 q=UP(t)
 lift=0.
 spread=0.
 for j,(when,azimuth,radius,speed,upward,amp)in enumerate(BUDS):
  delta=np.abs(np.mod(theta-radians(azimuth)+pi,tau)-pi)
  sigma=.149+.19*(1.-event(t,.0,.152))+.091*abs(sin(j))
  tip=np.exp(-(delta/sigma)**2)*(1.-S(t,when,when+.077))
  spread+=tip
  lift+=amp*tip
 k=S(t,.008,.051)
 h=q*(.459+.084*np.cos(3.*theta+.491)+lift*k)
 r=RAIL(t)+6.37*spread*k
 return r,h
@lru_cache(None)
def spray():
 out=[]
 for t,angle,r,speed,upward,amp in BUDS:
  base,h=crown(t,radians(angle))
  out.append(Ball(t,base,angle,r,speed,upward,h))
 return tuple(out)
def ink(v,pts,c,width=0.,a=1.,close=False):
 if a<=0:return
 v.poly([xy(z)for z in pts],c,width,a,close)
def paintband(v,pts,w,color,alpha=1.):
 tangent=np.gradient(pts)
 offset=.5j*w*tangent/np.maximum(1.e-5,np.abs(tangent))
 ink(v,np.r_[pts-offset,(pts+offset)[::-1]],color,0.,alpha,True)

MX=960.+554.j
F=2220.
def sky(t):
 a=lerp(10.8,90.,S(t,202.123,202.638))
 c=lerp(960.+1.j*WATER,MX,S(t,202.136,202.713))
 return Basin(a,F),c
def halo(t):
 u=t-LAND-.224
 a=S(t,LAND+.226,202.382)
 z=expand(u)*.732
 r=lerp(z,458.,S(t,202.584,202.757))
 r+=9.*S(t,202.5,202.9)
 return r,mix(L,X,S(t,202.346,202.651)),a

def ring(v,lens,t,i):
 dt=t-(0.,.085,.224)[i]
 if dt<=0.:return
 decay=((.242,.594),(.21,.533),(.102,.493))[i]
 a=S(dt,0.,.024)*(1.-S(dt,*decay))
 r=expand(dt)*(1.-.134*i)
 if a<=.002 or r<1.:return
 thick=(5.25,4.47,4.03)[i]*(1.-S(dt,.131,.55)*.77)
 base=(U,J,J)[i]
 hold=1.-S(dt,.093,.262)
 if hold:
  ink(v,lens.jet(0.,0.,r),base,thick*.692,a*hold,True)
 u=S(dt,.086,.397)
 pieces=((-1.013,.789,.0),(1.25,2.411,.14),(2.592,3.96,.34),
         (4.162,5.067,.15))
 for j,(b,e,slip)in enumerate(pieces):
  move=slip*.477*u+i*.632
  b+=move+.243*u
  e+=move-.101*u
  taper=np.sin(np.linspace(0.,pi,88))**.58
  p=lens.jet(0.,0.,r,0.,b,e,88)
  paintband(v,p,taper*thick*(1.109+.46*hold),base,a)
  if i==0:
   paintband(v,lens.jet(0.,0.,r-1.,5.,b,e,88),taper*thick*1.21,L,a)
   paintband(v,p-1.82j,taper*thick*.485,WH,a)
def layer(v,lens,t,back):
 if t<=.0001 or t>=.187:return
 a=S(t,0.,.012)*(1.-S(t,.088,.187))
 if a<.001:return
 theta=np.linspace(pi,tau,173)if back else np.linspace(0.,pi,173)
 r,h=crown(t,theta)
 cs=np.cos(theta)
 sn=np.sin(theta)
 root=RAIL(t)*.825
 top=lens.point(cs*r,sn*r,h)
 mid=lens.point(cs*root,sn*root,h*.21)
 base=lens.point(cs*root,sn*root)
 ink(v,np.r_[top,base[::-1]],J if back else U,0.,a,True)
 ink(v,np.r_[mid,base[::-1]],L if back else J,0.,a,True)
 ink(v,top,U if back else J,2.52,a)
 for start in (16,71,126):
  p=top[start:start+27]
  paintband(v,p+1.11j,np.sin(np.linspace(0.,pi,len(p)))*3.12,WH,a)

def ripple(v,lens,t,front):
 for i,b in enumerate(spray()):
  if (b.direction<=180.)!=front:continue
  if t<b.issue-.021 or t>b.back+.17:continue
  x,z,h=b.at(t)
  if t<b.issue:
   r,h=crown(t,radians(b.direction))
   x,z=xy(turn(b.direction)*r)
  j,s,_=b.at(b.back)
  age=t-b.back
  p=lens.point(x,z,h)
  q=lens.point(j,s)
  if age>-.012:
   a=S(age,-.012,.013)*(1.-S(age,.045,.154))
   if a>0:
    radius=expand(age+.012)*.337
    ink(v,lens.jet(j,s,radius),J,3.17,a,True)
  if age>.022:continue
  u=t-b.issue
  r=b.radius*S(u,-.021,.005)
  d=1.+.146*event(t,b.issue-.013,.117)
  # Rotation of the bead depends on motion projected onto the
  # water camera. As it returns, the surface occludes its lower rim.
  speed=b.speed*turn(b.direction)
  q1=lens.point(x+speed.real*.003,z+speed.imag*.003,h+(b.upward-G*u)*.003)
  yaw=degrees(phase((q1-p)/1j))
  s0=S(lens.pitch,14.,73.)
  with v.at():
   v.clip(q.real-230.,q.imag-313.,460.,314.+s0*16.)
   tg.bead(v,p,r*(1.-s0*S(age,-.014,.022)),
           d,yaw,.122*(1.-S(u,.0,.127)),.409,.29)

def crater(v,lens,t):
 r=RAIL(t)*.859
 a=S(t,0.,.039)*(1.-S(t,.127,.23))
 if a:
  ink(v,lens.jet(0.,0.,r,0.),L,0.,a,True)
  ink(v,lens.jet(0.,0.,r*.96,1.),U,0.,a,True)
  ink(v,lens.jet(0.,0.,r*.841,-4.),J,0.,a,True)
 if t<.12:
  with v.at():
   v.clip(-83.,-135.,166.,135.+RAIL(t)*.124)
   u=S(t,0.,.073)
   ratio=(1.-u*.179)*tg.ringing(t+LAND)
   tg.bead(v,1j*(tg.flight(LAND+t).imag-WATER),tg.radius(LAND),ratio,
      0.,0.,1.,sin((t+LAND)*16.),1.)
def jet(v,lens,t):
 if t<.154 or t>.445:return
 h=CORE(t)
 a=S(h,0.,27.)*(1.-S(t,.262,.362))
 if a<.001:return
 y=lens.point(0.,0.,h).imag
 p=shape((-69.*a,1.),(-3.*a,-1.,-27.*a,y*.98,0.,y),
   (26.*a,y*.98,1.*a,-2.,69.*a,1.),(48.*a,8.,-44.*a,9.,-69.*a,1.))
 v.path(p,U)
 v.curve([(-11.*a,y*.55),(-6.*a,y*.83,2.*a,y*.925,3.*a,y),
   (4.*a,y*.84,-4.*a,y*.41,23.*a,-4.),(-8.*a,5.,-29.*a,1.,-32.*a,-2.)],J)
 v.dot(0.,y,11.*a,U)
 v.oval(-3.,y-2.,5.*a,9.*a,WH)
def draw(v,t):
 u=t-LAND
 lens,c=sky(t)
 if u<0:return tg.free(v,t)
 with v.at(*xy(c)):
  r,col,w=halo(t)
  if w:v.dot(0.,0.,r,col,w) if lens.pitch>89.995 else ink(v,lens.jet(0.,0.,r),col,0.,w,True)
  if u<.721:
   for i in range(3):ring(v,lens,u,i)
   ripple(v,lens,u,False)
   layer(v,lens,u,True)
   crater(v,lens,u)
   jet(v,lens,u)
   layer(v,lens,u,False)
   ripple(v,lens,u,True)
