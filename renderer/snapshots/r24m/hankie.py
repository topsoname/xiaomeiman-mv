"""Head and kerchief have different pivots. The two scarf ends
leave one side knot and react to the breeze at different times."""
from harbour import *
from dataclasses import dataclass
@dataclass(frozen=True)
class Cloth:
 root:complex
 angle:float=.0
 wind:float=.0
 rise:float=.0
 tip:float=.0
 lag:float=.0
 width:float=1.
 length:float=1.
 hue:int=R
 band:float=1.

def edge(v,p,c,w=7.61):
 ink(v,p,c,w)
def tails(v,c):
 # The knot overlaps the base of both streams. Height and gesture
 # change across a seam, never by moving one detached tip.
 a=c.wind
 r=c.rise
 b=c.lag
 g=c.tip
 z=c.root
 with v.at(*xy(z),c.length,c.angle,c.width):
  lower=shape((7.,4.),(49.,51.+6.*b,69.,58.+21.*b,113.,59.+26.*b),
     (178.,64.+34.*b,207.,29.+23.*g,256.,69.+41.*g),
     (211.,57.+41.*g,191.,95.+41.*g,140.,104.+35.*g),
     (74.,115.+38.*b,40.,68.+6.*b,7.,15.),())
  upper=shape((13.,-12.),(56.,-9.+4.*r,72.,-22.+11.*r,121.,-42.+24.*r),
     (172.,-62.+25.*r,215.,-62.+34.*a,247.,-22.+51.*a),
     (197.,-37.+43.*a,171.,-6.+39.*a,121.,6.+29.*a),
     (76.,19.+21.*r,57.,14.+14.*r,15.,14.),())
  edge(v,lower,c.hue,7.38)
  edge(v,upper,c.hue,7.53)
  with v.at():
   v.clipshape(lower)
   v.curve([(17.,22.),(54.,57.,64.,65.+18.*b,106.,74.+25.*b),
     (65.,59.+17.*b,50.,44.,34.,23.)],INK)
def knot(v,c):
 with v.at(*xy(c.root),1.,.583*c.angle+c.wind*.97,c.band):
  p=shape((-42.,-11.),(-31.,-33.,-5.,-48.,20.,-36.),
    (50.,-23.,48.,26.,24.,36.),(1.,47.,-23.,34.,-37.,14.),())
  edge(v,p,c.hue,7.63)
  v.curve([(-40.,2.),(-24.,.0,-11.,1.,4.,-4.),
    (-9.,-4.,-26.,-10.,-39.,-6.)],INK)
  v.curve([(38.,19.),(34.,27.,29.,32.,21.,39.),(34.,33.,43.,28.,43.,14.)],INK)
def collar(v,c,pos,stretch=1.):
 # pos denotes the middle of the skull in the 432-unit camera.
 m=(c.root-pos)*turn(-c.angle)
 x=m.real;y=m.imag
 with v.at(*xy(pos),1.,c.angle):
  p=shape((-144.,86.),(-93.,136.,44.,124.,x+9.,y-54.),
    (x+14.,y+10.),(x-33.,y+45.,-8.,220.*stretch,-92.,156.*stretch),
    (-119.,136.,-141.,116.,-144.,86.),())
  edge(v,p,c.hue,7.9)
  v.curve([(x-83.,y+21.),(x-54.,y+12.,x-39.,y-4.,x-20.,y-18.),
          (x-25.,y+2.,x-62.,y+16.,x-83.,y+21.)],INK)

# Ordinary four-point splines, then constant-distance samples on the
# unbent centre line. Follow the tangent in projected camera space.
def cubic(q,n=29):
 a,b,c,d=q
 t=np.linspace(.0,1.,n)
 h=1.-t
 return a*h**3+3.*b*t*h*h+3.*c*t*t*h+d*t**3
def tube(trace,r,s0=.0):
 n=len(trace)
 v=np.gradient(trace)
 d=v/np.maximum(np.abs(v),.01)
 q=np.asarray(r)*1j*d
 ang=np.linspace(.0,-pi,39)
 cap=trace[-1]+q[-1]*np.exp(1j*ang)
 return shape(*[xy(z)for z in np.r_[trace+q,cap[1:-1],(trace-q)[::-1]]],())
def brush(v,trace,radius,split=.699,edge=8.5):
 shaft=tube(trace,radius)
 ink(v,shaft,FUR,.0)
 i=max(1,min(len(trace)-3,int(len(trace)*split)))
 z=trace[i]
 a=unit(trace[i+1]-trace[i-1])
 r=radius[i]+5.
 with v.at():
  v.clipshape(shaft)
  # Feather the indigo tip around the cylinder.
  with v.at(*xy(z),1.,degrees(phase(a))):
   v.curve([(.0,-r-11.),(25.,-r,19.,r,.0,r+11.),
            (343.,309.),(343.,-328.),()],INK)
 v.dot(*xy(trace[-1]),float(radius[-1])-.25,INK)
 v.path(shaft,INK,edge)
def flag(v,origin,motion=.0,curl=.0,spread=.0,scale=1.):
 # A thick plume curves away from the whiskers. The base is below
 # the rail and has stopped while the dark tip is still travelling.
 with v.at(*xy(origin),scale):
  t=motion
  a=complex(4.,10.)
  d=complex(-113.-9.*spread-13.*t,-221.+4.*t)
  e=complex(-59.+38.*curl-16.*spread,-383.+20.*curl-4.*t)
  b=complex(.0,-116.)
  c=d+complex(18.,68.)
  f=d-(c-d)
  g=e+complex(-77.+28.*t,27.+9.*t)
  trace=np.r_[cubic((a,b,c,d),36),cubic((d,f,g,e),36)[1:]]
  radius=31.+11.*smooth(np.linspace(0.,1.,len(trace)),.1,.928)
  brush(v,trace,radius,.771)
