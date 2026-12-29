"""Original clock turns once, the cat notices the flower, the camera
moves from the waiting caption to the new print after the ear turns."""
from pupil32 import *
import pupil32 as eyes
from dataclasses import dataclass
from indicate import keys
from math import pi,cos
@dataclass(frozen=True)
class Take(Intent):
 track:int=0
 rows:tuple=()
saved=dawn.position
line=Take(**vars(eyes.tests[6]))
def ramp(f,a,b,c,d):
 if f<a:return 0.
 if f>d:return 1.
 v=2./(c+d-a-b)
 if f<b:
  u=(f-a)/(b-a)
  return v*((f-a)*.5-(b-a)*sin(pi*u)/2./pi)
 if f<c:return v*(f-(a+b)*.5)
 u=(f-c)/(d-c)
 return 1.-v*((d-f)*.5-(d-c)*sin(pi*u)/2./pi)
def motion(t,P):
 if not isinstance(P,Take)or not P.track:return saved(t)
 if P.track==1:a=S(t,84.504,85.617)
 elif P.track==2:a=ramp(t*60.,5070.3,5089.,5126.,5138.83)
 elif P.track==3:a=ramp(t*60.,5076.8,5099.17,5121.22,5139.1)
 else:a=keys(t*60.,P.rows)/460.
 return lerp(1420.+526j,960.+540j,a)
# All phase derivatives are in the units of the planar negative per second.
m.timing+=[
 ((83.825,702.,0.),(84.14,621.,-579.),(84.412,406.,-851.),(84.627,258.,-438.),(84.764,229.,-83.),(84.905,199.,-371.),(85.113,84.,-610.),(85.27,13.,-184.),(85.414,.0,.0)),
 ((83.806,697.,0.),(84.103,626.,-516.),(84.402,406.,-866.),(84.637,244.,-393.),(84.776,221.,-58.),(84.907,195.,-342.),(85.120,84.,-568.),(85.278,13.,-188.),(85.414,.0,.0)),
 ((83.781,710.,0.),(84.093,612.,-610.),(84.368,398.,-838.),(84.61,249.,-307.),(84.741,231.,-46.),(84.896,210.,-293.),(85.093,113.,-619.),(85.252,26.,-325.),(85.421,.0,.0)),
 ((83.802,703.,0.),(84.053,636.,-542.),(84.327,416.,-935.),(84.563,246.,-373.),(84.691,221.,-64.),(84.857,198.,-263.),(85.086,92.,-548.),(85.281,13.,-190.),(85.401,.0,.0))]
tests=[None,line,line.mod(track=1),line.mod(track=2),line.mod(track=3),
  line.mod(track=3,curve=6,ahead=.0,notice=84.696,follow=.057),
  line.mod(track=3,curve=7,ahead=.0,notice=84.677,follow=.069),
  line.mod(track=3,curve=8,ahead=.0,notice=84.654,follow=.075),
  line.mod(track=3,curve=9,ahead=.0,notice=84.62,follow=.072)]
def begin(preset):
 eyes.begin(preset)
 dawn.position=lambda t:motion(t,selected[0])
def install():begin(tests[6])
