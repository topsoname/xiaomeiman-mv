"""One windblown bead. The spray is launched from the spreading liquid,
not the centre of the kitten's head. Distances are on the 1920 plate.
Install after wx_scene.
"""
from math import atan2,degrees
from functools import lru_cache
import numpy as np
from paper import S,sat,lerp,shape
from indicate import turn,xy
import wx_rain as rain
import drizzlemate as cat

# These are the incoming ink curves in wx_rain.bead, in units of radius.
WATER=np.array([-.033-1.56j,-.42-.93j,-.999-.48j,-.999+.246j,
                -.999+1.52j,1.+1.56j,1.+.216j,1.-.5j,.245-1.217j,-.033-1.56j])
SHADE=np.array([-.791+.654j,-.334+1.012j,.369+1.114j,.965+.142j,
                .94+1.24j,-.307+1.59j,-.791+.654j])
FILM=np.array([1.-12.j,-18.-12.j,-27.-12.j,-29.+1.j,
               -33.+13.j,64.+11.j,51.+.4j,46.-11.j,20.-12.j,1.-12.j])
RIM=shape((-90.,-173.),(90.,-173.),(90.,13.2),(.0,-21.15,-90.,13.2),())

@lru_cache(None)
def contact():
 p,a=cat.crown(cat.TOUCH)
 z,r,h,b,_=rain.swell(cat.TOUCH)
 c=(z-p)/turn(a)
 k=r*turn(b-a)
 def stamp(P):return c+k*(P.real+1j*h*P.imag)
 return p,a,stamp(WATER),stamp(SHADE),stamp(-.389+.066j),stamp(-.259+.57j),b-a

def contour(z):
 return shape(xy(z[0]),*[xy(z[i])+xy(z[i+1])+xy(z[i+2]) for i in range(1,len(z),3)],())

def spread(v,t,age):
 # Keep the lower edge on the turning forehead. The upper edge is
 # allowed to slip to the right under the incoming horizontal impulse.
 if age>=.169:return
 _,_,body,rim,spot,dot,a=contact()
 z,theta=cat.crown(t)
 u=sat(age/.094)
 q=u*(2.-u)
 loss=1.-S(age,.067,.169)
 edge=lerp(body,FILM,q)
 edge[1]=lerp(edge[1],2.*edge[0]-edge[8],S(q,.0,.56))
 edge[7]=lerp(edge[7],2.*edge[6]-edge[5],.87*S(q,.0,.58))
 drain=1.-.202*S(age,.032,.057)
 edge=10.-3.9j+((edge.real-10.)+1j*(edge.imag+3.9)*drain)*loss
 with v.at(*xy(z),1.,theta):
  v.clipshape(RIM)
  path=contour(edge)
  v.path(path,rain.DROP,.0,min(1.,1.6*loss))
  with v.at():
   v.clipshape(path)
   if q<1.:
    v.path(contour(rim+q*(12.+6.j)),rain.DROPSHADE,.0,.917*(1.-q))
    v.dot(*xy(dot+q*(19.+5.j)),1.67*(1.-q),rain.FROTH)
   p=lerp(spot,3.-7.8j,q)
   p=p.real+1j*(-3.9+(p.imag+3.9)*drain)
   with v.at(*xy(p),loss,lerp(a,-88.,q)):
    v.oval(.0,.0,lerp(6.1,2.8,q),lerp(12.,13.2,q),rain.FROTH,.98*loss)

# Detach time, launch point on the curved brow, velocity in the sky,
# radius and lifetime. The outer arc clears the rising ear.
SPRAY=((.026,-12.-16.j,-245.-500.j,9.06,.281),
       (.022,23.-17.j,499.-657.j,9.42,.305),
       (.045,-23.-10.j,-385.-346.j,6.26,.211),
       (.052,19.-11.j,184.-464.j,5.82,.214))
def splash(age,row):
 o,a,*_=contact()
 start,root,speed,r,d=row
 h=age-start
 if not .0<h<d:return
 grow=1.-(1.-sat(h/.034))**2
 fade=1.-S(h,.64*d,d)
 vel=speed+2768.j*h
 p=o+turn(a)*root+h*(speed+1384.j*h)
 return p,r*grow*fade,degrees(atan2(-vel.real,vel.imag)),h,d

def glint(v,z,r,a,h):
 # The points left by the break draw in towards a ball while the
 # forward bead is still climbing. The light stays on the sky side.
 if r<.23:return
 f=.345+.655*(1.-S(h,.026,.143))
 P=np.array([-1.j,-.552-1.j,-1.-.552j,-1.+0.j,-1.+1.334j,
             1.+1.334j,1.+0.j,1.-.552j,.552-1.j,-1.j])
 edge=contour(lerp(P,WATER,f))
 alpha=min(1.,.57*r)
 with v.at(*xy(z),r,a):
  v.path(edge,rain.DROP,.0,alpha)
  v.clipshape(edge)
  with v.at(*xy((-.106-.244j)*turn(-a))):
   v.clipshape(edge,True)
   v.all(rain.DROPSHADE,alpha*.93)
  v.c.rotate(-a)
  with v.at(-.318,-.209,1.,31.):
   v.oval(.0,.0,.324,.478,rain.FROTH,.983*alpha)

def neck(v,z,r,row,h,t):
 # Pull a narrowing filament out of the spreading cap before it breaks.
 # Each bead continues its own parabola after this short transfer.
 last=.024 if row[3]>8. else .015
 if h<=.0 or h>=last:return
 pin=S(h,.0,.007)*(1.-S(h,last-.008,last))
 if pin<.01:return
 pos,a=cat.crown(t)
 j=row[1].real
 f=pos+turn(a)*complex(j*.92,-7.5+.0009*j*j)
 d=z-f
 L=abs(d)
 w=(1.12 if row[3]>8. else .66)*pin
 with v.at(*xy(f),1.,degrees(atan2(d.imag,d.real))):
  v.curve([(-1.,-6.6*w),(.23*L,-6.3*w,.49*L,-1.4*w,L,-r*.8*pin),
           (L,r*.8*pin),(.49*L,1.4*w,.23*L,6.3*w,-1.,6.6*w),()],
           rain.DROP,.0,pin**.39)

def impact(v,t):
 age=t-cat.TOUCH
 spread(v,t,age)
 for row in SPRAY:
  f=splash(age,row)
  if f:
   z,r,a,h,d=f
   neck(v,z,r,row,h,t)
   glint(v,z,r,a,h)

def install():
 if getattr(rain,'_noon8',False):return
 rain._noon8=True
 original=rain.impact
 def fall(v,t):
  if not cat.TOUCH<=t<cat.TOUCH+.376:return original(v,t)
  impact(v,t)
 rain.impact=fall
