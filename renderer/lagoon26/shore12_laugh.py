"""Sunlight laugh. All poses share the same corners and the same lower arc.
The short gesture on the original timing track drives both cheek pads and
the hinge under the chin. End-of-story portraits never use this channel."""
import acting_ink as ink
from acting_curves import MOUTH
from acting_body import ramp
import motion
import numpy as np
SAY=MOUTH['crown']
IN,OUT=98.205,101.225
def mix(a,b,k):
 return a+(b-a)*k
def part(p,q,k):
 return (mix(p[0],q[0],k),mix(p[1],q[1],k))
def cut(curve,k):
 # Subdivide each lip from its corner inward.
 a,b,c,d=curve
 ab=part(a,b,k)
 bc=part(b,c,k)
 cd=part(c,d,k)
 abc=part(ab,bc,k)
 bcd=part(bc,cd,k)
 return part(abc,bcd,k),bcd,cd,d
def run(q):return q[1]+q[2]+q[3]
def back(q):return q[2]+q[1]+q[0]
def folded(c,x,y,tall,topL,topR,u):
 # Same curve as the upper arc, offset by the ink thickness. The two
 # rounded ends of the teeth turn inward before the little dark corners.
 w=.644-.19*u
 def rim(curve):
  return tuple((xx,yy+2.86)for xx,yy in cut(curve,w))
 left=rim(topL)
 right=rim(topR)
 z=y+2.86+tall
 def cap(q,d):
  a,b=q[0]
  m=z+u*(4.4+1.69*d)-3.93*(1.-u)
  r=12.47-.27*u
  slope=(b-q[1][1])/(a-q[1][0])
  # Roll inward from each tangent rather than dropping an oval into the gap.
  j=(z-m)*.403*(1.-u)-1.1*u
  return (a+d*1.24*r,b+1.24*r*d*slope,
          a+d*1.45*r,m-j*1.25,a-1.8*d,m),m,m+j
 rc,_,g0=cap(right,1.)
 lc,y1,g1=cap(left,-1.)
 a=rc[4]
 b=lc[4]
 ink.fill(c,ink.TOOTH,left[0],run(left),back(right),rc,
          (a-15.,g0,x+20.,z,x-2.,z),(x-23.,z,b+15.,g1,b,y1),
          lc[2:4]+lc[0:2]+left[0])
def tongue(c,lo,ro,x,y,h,u):
 # The inside edge follows de Casteljau slices of the lower contour.
 # On the smallest laugh this keeps the narrow band of dark ink intact.
 def pad(q):
  q=cut(q,.452-.116*u)
  return tuple((.966*p[0],p[1]*(1.-(1.69-.21*u)/h))for p in q)
 l=pad(lo)
 r=pad(ro)
 def bridge(q):
  a,b=q[0]
  t=(.47+.216*(1.-u))*(b-y)/(q[1][1]-b)
  return mix(a,q[1][0],-t),mix(b,q[1][1],-t)
 ink.fill(c,ink.MELON,l[0],run(l),back(r),
    bridge(r)+(x+40.-.8*u,y,x,y),
    (x-39.+3.*u,y)+bridge(l)+l[0])
def laugh(c,t,weight=1.):
 a=SAY(t)
 u=max(0.,min(1.,(a-.34)/.74))
 # A little more span at the turn, keeping the chin soft on the release.
 # The jaw adds the rest of the vertical opening a fraction of a beat later.
 width=68.3+5.77*u+weight*(2.7-1.9*u)
 depth=121.*a-2.9*u-(a-.73)*weight*6.8
 x=-4.2-3.2*u
 y=-2.7-21.4*u
 h=depth+y
 c.save()
 c.translate(656.+1.4*(1.-u),635.+5.9*(1.-u))
 c.rotate(-10.5+1.08*(1.-u))
 c.scale(width/74.,1.)
 # The left corner of the pencil drawing is just higher than the right.
 left=(-74.,-3.63+2.41*u)
 right=(74.,-2.12+2.18*u)
 tl=(left,(-74.,-5.86-9.5*u),(-42.,y), (x,y))
 tr=(right,(74.,-4.14-5.46*u),(17.,y), (x,y))
 b=(-.66+.72*u,h)
 lo=(left,(-74.,.405*h),(-38.-1.72*u,h),b)
 ro=(right,(74.,.411*h),(35.+.51*u,h),b)
 ink.fill(c,ink.INK,left,run(tl),back(tr),run(ro),back(lo))
 tall=10.91+5.49*u
 folded(c,x,y,tall,tl,tr,u)
 tongue(c,lo,ro,-3.37+.9*u,y+2.86+tall+2.56,h,u)
 c.restore()

def jaw(t):
 if not IN<t<OUT:return 0.
 return .61*SAY(t-.032)+.39*SAY(t-.013)-.723
def cheeks(t):
 if not IN<t<OUT:return 0.
 return .571*SAY(t+.023)+.429*SAY(t-.034)-.679
def bind(r,w=1.):
 if w<=0.:return
 f=r.patch((432,563,913,841),5)
 a=f.x-670.-.158*(f.y-791.)
 b=f.y-785.+.163*a
 # The chin's thin ink and neck shadow travel as one; the outer cheek
 # broadens into the hinge in front of the ear.
 side=ramp(202.,31.,np.abs(a))
 score=ramp(-171.,-43.,b)*ramp(59.,34.,b+.434*np.abs(a))*side
 # Fade along the two jaw tangents to keep the back curls and collar still.
 score*=ramp(35.,9.,f.y-749.-.44*(f.x-566.))
 score*=ramp(38.,12.,f.y-751.+.61*(f.x-739.))
 f.pose(jaw,w*(2.61-a*.029)*score,19.6*w*score)
 for d,x,y in ((-1,522.,549.),(1,760.,515.)):
  # Keep the kitten's lower paw and the entire spring clip on the old rig.
  box=(433,469,646,683) if d<0 else(650,423,861,650)
  f=r.patch(box,5)
  u=(f.x-x)/104.
  v=(f.y-y+.124*(f.x-x))/101.
  m=ramp(1.21,.062,u*u+v*v)
  m*=ramp(448.,492.,f.x)*ramp(840.,798.,f.x)
  if d<0:m*=ramp(474.,502.,f.y-.139*(500.-f.x))
  else:m*=ramp(435.,473.,f.y)
  f.pose(cheeks,w*(.95+3.3*d)*m,-5.97*w*m)

def wire():
 old=ink.laugh
 perform=motion.perform
 def new(c,n,t):
  if n=='crown' and IN<t<OUT:return laugh(c,t)
  return old(c,n,t)
 def rig(r,n):
  perform(r,n)
  if n=='crown':bind(r)
 ink.laugh=new
 motion.perform=rig
