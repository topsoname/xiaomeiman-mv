"""Ink kitten inside the photograph. Local times run from 176.42 s.
Units are those of the 480 by 540 print, with the sea just below centre.
The chest, hips and head share one mass path, free from release to touch.
"""
from paper import *
from indicate import keys,xy,turn
from acting_curves import Curve as K
from dataclasses import dataclass

GAZE=.1975
LOAD=.56
OFF=.771
TAP=1.3375
PIN=1.7275
SOFT=2.1375
LAND=2.5075
SETTLE=2.9375
ENDTIME=3.10

def unit(z):
 return z/(abs(z) or 1.)
def phase(z):
 return degrees(atan2(z.imag,z.real))
def ij(z):
 return float(z.real),float(z.imag)
def linecurve(*vals):
 assert len(vals)%3==0
 x=K(*[a for t,s in zip(vals[::3],vals[1::3]) for a in (t,s)])
 y=K(*[a for t,s in zip(vals[::3],vals[2::3]) for a in (t,s)])
 return lambda t:complex(x(t),y(t))

@dataclass(frozen=True)
class Ferry:
 p:complex
 angle:float
 def deck(self,x,y=0.):
  return self.p+complex(x,y)*turn(self.angle)
 def local(self,z):
  return (z-self.p)*turn(-self.angle)
def ferry(t):
 # Canopy rocks a little in the swell before the leap.
 x=42.+3.*sin(2.6*t+.4)-21.*S(t,.68,2.67)
 y=97.+2.9*cos(4.1*t)
 a=1.43*sin(2.7*t+.34)
 press=event(t,.317,.416)
 down=event(t,.596,.318)
 y+=2.*press+3.5*down-7.8*S(t,OFF,1.065)
 a+=1.82*down
 if t>OFF:
  z=t-OFF
  y+=1.6*exp(-1.85*z)*sin(13.*z)
  a+=4.4*exp(-3.25*z)*sin(14.4*z)
 if t>LAND:
  u=t-LAND
  y+=7.8*(1.-exp(-4.8*u)*cos(17.*u))+5.6*exp(-5.9*u)*sin(17.*u)
  a-=10.4*exp(-5.41*u)*sin(18.*u)
 return Ferry(complex(x,y),a)

# Chest to pelvis. Foreshortening the folded spine keeps the hips above
# the loaded paw until take-off. The spine extends before the feet clear.
BACK=K(-.30,85.,.207,87.,.353,81.,LOAD,68.,.631,76.,OFF,107.,
       1.096,113.,1.354,114.,1.626,101.,1.94,93.,2.218,101.,2.389,110.,
       LAND,105.,2.62,82.,2.778,78.,2.911,76.,3.12,77.)
ROLL=K(-.29,4.6,.168,5.5,.359,-11.,.528,-6.,.618,6.,
       OFF,49.,1.059,45.,1.34,38.,1.661,42.,1.98,38.,2.24,11.,
       2.456,-15.,LAND,-17.,2.615,-9.,2.738,4.,2.921,16.,3.122,10.)
NUZZLE=linecurve(-.337,-33.,-38.,.208,-33.,-43.,.463,-49.,-27.,.554,-48.,-21.,
        .697,-31.,-41.,OFF,-19.,-49.,1.127,-25.,-49.,TAP,-23.,-51.,
        1.62,-21.,-48.,1.867,-17.,-51.,2.199,-43.,-33.,2.46,-45.,-19.,
        LAND,-44.,-20.,2.606,-47.,-18.,2.755,-28.,-43.,2.927,-14.,-51.,3.14,-16.,-48.)
# Two contact heights above the deck yield different speeds at launch and
# return even though the acceleration is constant in the picture's world.
DEPART=complex(27.,ferry(OFF).deck(48.).imag-141.)
ARRIVE=complex(-15.,ferry(LAND).deck(-70.).imag-122.)
APEX=-133.
def flight_constants():
 a,b=(sqrt(q.imag-APEX) for q in (DEPART,ARRIVE))
 return OFF+(LAND-OFF)*a/(a+b),2.*((a+b)/(LAND-OFF))**2
TOP,G=flight_constants()
# Keep the ballistics in shot time and turn the camera faster over the
# high point. The entry frame rate is recovered as the weight returns.
SPEED=.55
NOUT=6.58
NIN=8.14
def clock(t):
 if t<TOP:
  a=(TOP-t)/(TOP-OFF)
  return TOP-(TOP-OFF)*(SPEED*a+(1-SPEED)*a**NOUT)
 a=(t-TOP)/(LAND-TOP)
 return TOP+(LAND-TOP)*(SPEED*a+(1-SPEED)*a**NIN)
def free(t):
 t=clock(t)
 return complex(lerp(DEPART.real,ARRIVE.real,(t-OFF)/(LAND-OFF)),APEX+.5*G*(t-TOP)**2)
def balance(t):
 if OFF<=t<=LAND:return free(t)
 k=SPEED+(1-SPEED)*(NOUT if t<OFF else NIN)
 vx=(ARRIVE.real-DEPART.real)/(LAND-OFF)*k
 if t<OFF:
  x=keys(t,((-1.1,20.,0.),(-.09,18.,0.),(GAZE,20.,13.),(.364,28.,34.),(.55,35.,0.),
             (.667,32.1,-31.),(OFF,DEPART.real,vx)))
  y=keys(t,((-1.1,25.,0.),(-.16,29.,0.),(GAZE,22.,0.),(.372,24.,27.),(.559,44.,0.),
             (.648,30.,-319.),(OFF,DEPART.imag,k*G*(OFF-TOP))))
 else:
  x=keys(t,((LAND,ARRIVE.real,vx),(2.641,-21.,0.),(2.837,-8.,76.),(3.014,-3.,0.),(3.132,-3.6,0.)))
  y=keys(t,((LAND,ARRIVE.imag,k*G*(LAND-TOP)),(2.563,6.1,657.),(2.664,48.,0.),
            (2.895,11.,0.),(3.022,18.,0.),(3.153,15.,0.)))
 return complex(x,y)
@dataclass(frozen=True)
class Core:
 t:float
 boat:Ferry
 mass:complex
 s:float
 head:complex
 shoulder:complex
 hip:complex
 roll:float
 def base(self,a):
  return self.shoulder+turn(self.roll)*self.s*a
def action(t):
 # The character leaves the image plane in a shallow parabola. Project
 # all three masses together so they describe one arc at the lens.
 q=res(clock(max(OFF,min(LAND,t))),OFF,LAND)
 z=131.*16*q*q*(1.-q)*(1.-q)
 s=1088./(1088.-z)
 P=balance(t)*s
 a=ROLL(t)
 D=BACK(t)*turn(a)*s
 face=NUZZLE(t)*s
 S=P-.38*D-.26*face
 return Core(t,ferry(t),P,s,S+face,S,S+D,a)

# Paw centres until the pad opens. The grounded intervals are in deck
# coordinates. The airborne intervals are relative to the animal.
STRETCH=linecurve(.548,-48.,33.,.653,-68.,12.,.806,-91.,-7.,1.007,-111.,-10.,
    1.205,-119.,-24.,1.345,-125.,-34.,1.431,-122.,-37.,1.511,-107.,-29.,
    1.628,-90.,-11.,1.838,-77.,15.,1.99,-64.,43.,2.178,-58.,69.,
    2.35,-44.,87.,LAND,-23.,96.)
CURL=linecurve(.574,-22.,34.,.702,-22.,14.,.888,-12.,4.,1.073,-14.,-.16,
    1.268,-14.,-3.,1.416,-9.,-.6,1.667,-11.,.35,1.935,-18.,4.,
    2.084,-9.,17.,2.266,-1.,43.,2.409,7.,78.,2.53,8.,97.)
KICK=(
 linecurve(.73,4.,66.,.831,19.,84.,1.041,34.,78.,1.238,43.,71.,1.418,45.,61.,
   1.679,34.,53.,1.862,32.,62.,2.104,19.,69.,2.406,23.,71.,2.575,21.,70.),
 linecurve(.716,25.,65.,.882,48.,69.,1.096,72.,54.,1.339,80.,43.,1.573,69.,47.,
   1.796,62.,49.,2.146,58.,44.,2.453,45.,57.,2.598,33.,63.))
def fore(q,i):
 t=q.t
 far=i==0
 lift=.543 if far else .593
 touch=LAND if far else LAND+.026
 x0=-76. if far else -41.
 x1=-84. if far else -46.
 rest=q.boat.deck(x0 if t<1.198 else x1,-9.)
 if t<=lift or t>=touch:return rest
 p=q.shoulder+(STRETCH if far else CURL)(t)*q.s
 if t<1.198:
  # The toes unfold after the forefoot leaves the deck.
  rest=q.boat.deck(x0,-9.-174.*(t-lift))
  return lerp(rest,p,S(t,lift,lift+.092))
 # The paw continues down through the contact point. Once the pad
 # touches, the elbow takes up the remaining motion.
 rest=q.boat.deck(x1,-9.+670.*(t-touch))
 return lerp(p,rest,S(t,touch-.083,touch))
def hind(q,i):
 t=q.t
 far=i==0
 lift=OFF-.024 if far else OFF
 touch=LAND+.087 if far else LAND+.126
 x0=17. if far else 58.
 x1=4. if far else 45.
 rest=q.boat.deck(x0 if t<1.3 else x1,-9.)
 if t<=lift or t>=touch:return rest
 p=q.hip+KICK[i](t)*q.s
 if t<1.3:
  rest=q.boat.deck(x0,-9.-113.*(t-lift))
  return lerp(rest,p,S(t,lift,lift+.086))
 rest=q.boat.deck(x1,-9.+532.*(t-touch))
 return lerp(p,rest,S(t,touch-.088,touch))

@dataclass(frozen=True)
class Leg:
 root:complex
 elbow:complex
 hock:complex
 pad:complex
 dist:float
 side:int
def ik(a,b,L,R,k):
 # Two fixed links on a circle around the root-to-tip axis. The pole
 # turns in depth to change the amount of elbow visible in profile.
 d=max(.1,abs(b-a))
 u=unit(b-a)
 h=(L*L-R*R+d*d)/(2*d)
 r=sqrt(max(0.,L*L-h*h))
 return a+u*complex(h,r*k)
def arm(q,i):
 t=q.t
 a=q.shoulder+[-18.+2.j,13.+1.j][i]*q.s
 b=fore(q,i)
 u=unit(b-a)
 angular=S(t,.579,.894)*(1.-S(t,1.935,2.303))
 dist=abs(a-b)/q.s
 if i==0:
  e=ik(a,b,57*q.s,57*q.s,-(.534-.223*angular))
 else:
  e=ik(a,b,55*q.s,55*q.s,-.556)
  e=lerp(e,a+(5.+29.j)*q.s,angular)
 # The pad is the only part that may settle on the deck.
 r=q.boat.local(e)
 height=r.imag+18.64*q.s
 e-=.5j*turn(q.boat.angle)*(height+sqrt(height*height+2.25))
 h=lerp(e,b,.78)
 return Leg(a,e,h,b,dist,i)
def thigh(q,i):
 t=q.t
 a=q.hip+[-10.-5.j,10.-6.j][i]*q.s
 b=hind(q,i)
 f=S(t,.532,.823)*(1-S(t,2.329,2.603))
 # The knee folds towards the chest. The long metatarsal reaches
 # back from the toes to the raised heel.
 d=b-a
 s=q.s
 k=unit(d)
 h=b+lerp(17.-21.j,(-.934*k-.35j*k)*29,f)*s
 e=ik(a,h,41*s,43*s,.836-.548*f)
 return Leg(a,e,h,b,abs(a-b)/s,i)
def legs(q):return tuple(f(q,i)for f in(arm,thigh)for i in range(2))
def opening(t):return S(t,.707,1.089)*(1-S(t,1.713,2.214))
