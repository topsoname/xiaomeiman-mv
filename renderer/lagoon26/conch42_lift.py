"""Two small transitions on the pier.
Apply after ocular+postmarks+surf6_scene+lightback28 in Harborcard11.
Exact intervals at 60 Hz including three temporal samples in each exposure:
[10940,10943) lens plate and [11002,11013) shoulder.
"""
from paper import S,R
from indicate import xy
from kitlook import FUR,ink
import lensmount as front
import shorepaw,notice

class Plate:
 """Only the opaque red backing leaves the lens. The reflected portrait,
 aperture blades, star and all subsequent glass highlights keep their timing.
 """
 def __init__(self,v,a):self.v=v;self.a=a
 def __getattr__(self,k):return getattr(self.v,k)
 def dot(self,x,y,r,c,*args,**kw):
  if c==R:return self.v.dot(x,y,r,c,self.a)
  return self.v.dot(x,y,r,c,*args,**kw)

def shoulder(v,q):
 # Reparameterize the resting left edge using its first de Casteljau half.
 # The join below the dial stays occluded. The same endpoint, tangent and
 # pen width that the raised sleeve will draw are reached before it takes over.
 f=S(q.t,1.699,1.875)
 a,b,c,d=(-36.+20.j,-51.+59.j,-36.+105.j,-13.+128.j)
 rest=a,(a+b)*.5,(a+2*b+c)*.25,(a+3*b+3*c+d)*.125
 edge=shorepaw.enter(q).upstroke
 target=tuple((r-q.head)/q.s for r in reversed(edge[3:]))
 p,j,k,h=(x+f*(y-x) for x,y in zip(rest,target))
 with v.at(*xy(q.head),q.s):
  ink(v,[xy(p),shorepaw.arc(j,k,h),xy(d),(77.,128.),(73.,82.,64.,41.,48.,23.),()],
            FUR,2.26+f*(5.22/q.s-2.26))
 notice.band(v,q)

def install():
 if getattr(front,'_conch42_lift',False):return
 original=front.negative;neck=notice.neck
 def reflect(v,u,k,opacity=1.):
  if .647<u<.711 and abs(v.t-181.666-u)<1.e-7:
   v=Plate(v,1.-S(u,.647,.711))
  return original(v,u,k,opacity)
 def body(v,q):
  if 1.699<q.t<1.875 and abs(v.t-181.666-q.t)<1.e-7:
   return shoulder(v,q)
  return neck(v,q)
 front.negative=reflect
 notice.neck=body
 front._conch42_lift=True
