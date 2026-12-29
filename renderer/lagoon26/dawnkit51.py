"""Kitten on the arm. An ear hears something before the lids part.
Iris size stays fixed. The moving upper lids uncover only a slice of sky."""
from paper import shape,sk,S
from dataclasses import dataclass
import daydoze as D

@dataclass(frozen=True)
class Study:
 left:float
 right:float
 start:float=4448.6
 delay:float=3.
 peak:float=4466.3
 end:float=4495.
 fade:float=4513.
 look:float=1.0
 style:int=0
WAKE=Study(.796,.763,4444.15,1.16,4463.,4515.,4527.,1.45,1)
def glance(n):
 return .93*S(n,4461.7,4467.45)+.07*S(n,4467.45,4475.5)
def amplitude(p,n,i):
 if not (p.left,p.right)[i]:return 0.
 n-=p.delay*i
 x=S(n,p.start,p.peak)
 lift=.14*S(n,p.start-4.3,p.start+4.)+.86*x
 return (p.left,p.right)[i]*lift*(1.-.07*S(n,p.peak,p.peak+12.))*(1.-S(n,p.end,p.fade))

def draw(v,far,t,gaze,style):
 # On the original face the two closed arcs have different foreshortening.
 if t<=0.:return
 N=0xff17294a;milk=0xfffdf2e2;shine=0xfffff8e9
 t=min(t,1.)
 def a(m,n):return m+(n-m)*t
 alpha=S(t,.0,.076)
 v.c.saveLayerAlpha(sk.Rect.MakeLTRB(-44.,-55.,46.,17.),round(alpha*255.))
 # Stop short of both the blush hatching and the hair in the far corner.
 v.curve([(-36.6,.2),(-37.,-8.,34.,-8.,36.4,-2.3),(39.,3.,21.,13.8,3.,13.8),
  (-16.,14.,-33.,9.,-36.6,3.),()],milk)
 y0=(1.74 if far else .92)+3.39*t
 y1=(1.1 if far else -.56)+3.1*t
 rise=(47.5 if not style else 57.1)
 # A moving contour forms both the matte and the base of the upper lid.
 x0=-33.+1.0*far; x1=34.3
 l=(x0,y0)
 A=(a(-15.,-29.5),14.6+far*.7-rise*t,a(14.,29.6),14.75+far*.7-rise*t,x1,y1)
 base=((x1,y1),(a(14.,26.),14.75-1.9*t+far*.7,a(-15.,-26.),14.6-2.1*t+far*.7,x0,y0))
 if t>.006:
  with v.at():
   v.clipshape(shape((x0,y0), (A[0],A[1]-1.97,A[2],A[3]-1.97,A[4],A[5]),*base,()))
   v.all(shine)
   ix=(-1.3 if far else 1.63)+gaze*(8.33 if far else 9.54)
   iy=-5.3+gaze*(3.7 if far else -2.13)
   v.oval(ix,iy,49.2,58.1,N)
   with v.at(ix-.83*gaze,1.11*gaze if far else -.37*gaze,1.,34. if far else -4.):
    v.oval(6.08,-6.48,11.6,13.64,shine)
    v.dot(-13.8,1.31,3.69,shine)
 # Both boundaries share the corners. A slight lateral offset in the
 # controls leaves a taper rather than cutting into the corner tangent.
 sx=S(t,0.,.68)
 k=12.1-3.57*t
 L=(x0-1.6*(1.-sx),y0-1.44*(1.-sx))
 R=(x1+1.24*(1.-sx),y1-1.75*(1.-sx))
 outer=(A[2]+a(7.8,5.5),A[3]-k-1.,A[0]-a(7.2,5.8),A[1]-k+.26,x0,y0)
 curve=[l,(A[0],A[1]+.46,A[2],A[3]+.46,A[4],A[5]),
        (R[0],R[1],x1-.53*(1.-sx),y1-2.9*(1.-sx)),
        (outer[0],outer[1],outer[2],outer[3],x0+.72*(1.-sx),y0-2.44*(1.-sx)),
        (L[0],L[1],x0,y0),()]
 v.curve(curve,N)
 v.c.restore()
def wake(v,t,p):
 n=t*60.
 for i,pose in enumerate([(405.17,699.14,1.,-9.3,1.),(508.48,647.7,.785,-47.9,.934)]):
  z=amplitude(p,n,i)
  if z<=.0001:continue
  g=.28+(p.look-.28)*glance(n)
  with v.at(*pose):draw(v,i,z,g,p.style)
import noon52_still as nap
from motion import _ease as E
# Balance about the two planted front paws. The pupils move before
# the nose, and the fur along the girl's forelock cannot pull her lashes.
def carry(before,r):
 before(r)
 f=r.patch((163,391,614,805),5)
 x,y=f.x,f.y
 temple=E(183.,318.,x)*E(399.,517.,y)
 face=temple*E(758.-.36*(x-374.),689.-.34*(x-374.),y)
 # The girl's fringe, her lashes and the foreground foot are held.
 edge=E(575.+.61*(y-644.),538.+.61*(y-644.),x)*E(565.,515.,x)
 near=face*edge
 def load(t):
  n=t*60.
  return .77*S(n,4461.9,4475.4)*(1.-S(n,4480.2,4496.5))
 f.pose(load,near*(3.83+.036*(y-667.)),near*(-3.16-.027*(x-399.)))
def install():
 old=D.sleeping_face
 if getattr(old,'_cat51',False):return
 def paint(v,t):
  old(v,t)
  n=t*60.
  if 4439.8<n<4503.2:
   wake(v,t,WAKE)
 paint._cat51=True
 D.sleeping_face=paint
 orig=nap.articulate
 nap.articulate=lambda r:carry(orig,r)
 nap.player.cache_clear()
