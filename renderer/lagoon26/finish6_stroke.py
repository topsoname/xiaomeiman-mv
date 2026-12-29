"""Use the existing forearm ink as a pressure-tapered interior line.

Place last in relay+clasp6_cut+lead6_tide. The two strokes are the
foreground and rear passes of one projected contour. As the elbow
unfolds, the receding inner crease hands off to the uncut silhouette.
"""
import nautical as dress
from paper import sk,S,shape
from handlight import direction,camera,xy,pairwise,dot
import numpy as np
import cv2

def overlap(arm):
 # Only the *upper* arm measures the interpenetration. Its original
 # projected contour has no finger webs or fingertip cusps.
 mesh=sk.PathMeasure(arm,True,2.)
 step=mesh.getLength()/157.
 points=np.asarray([tuple(mesh.getPosTan(j*step)[0]) for j in range(157)],dtype='float32')
 return lambda q:cv2.pointPolygonTest(points,xy(q),True)

def nib(q,d,pressure,lift):
 # Make one small, smooth wedge in the interior part of the ink.
 if pressure<.004:return None
 h=1j*d
 tip=q+(.18+lift)*d
 base=q-1.1*d
 far=tip+12.68*pressure*d
 return shape(xy(base+3.25*h),xy(far+3.25*h),xy(far+1.89*h),
      pairwise(far-4.29*pressure*d+1.41*h,tip+3.75*pressure*d+.69*h,tip),
      pairwise(tip+4.1*pressure*d-.72*h,far-4.37*pressure*d-1.46*h,far-1.89*h),
      xy(far-3.25*h),xy(base-3.25*h),())

def release(s):
 frame=s.a.g.t*60.
 if not 12329.65<frame<12379.1:return None
 weight=S(frame,12329.65,12334.5)*S(frame,12379.1,12372.7)
 e=s.end
 w=camera(s.a.wrist)
 ax=direction(w-e)
 h=1j*ax
 # The overlap changes sides as the forearm points through the lens.
 if dot(h,s.root-e)<.0:h=-h
 x=e+ax*max(25.,min(41.,.31*abs(w-e)))
 def trace(offset):
  p=x+offset*ax
  lo,hi=24.,61.
  for _ in range(12):
   y=(lo+hi)*.5
   if s.limb.front.contains(*xy(p+y*h)):lo=y
   else:hi=y
  return p+h*((lo+hi)*.5)
 q=trace(0.)
 d=direction(trace(10.6)-q)
 margin=overlap(s.limb.upper)
 depth=margin(q)
 gradient=(depth-margin(q+d*11.))/11.
 if gradient>.0:
  # The point recedes a few units ahead of the elbow unbending.
  settle=S(depth,12.3,-1.8)
  fade=S(depth,-9.25,-4.53)
  return nib(q,d,weight*(1.-.39*settle)*fade,4.72*settle*fade)
 return nib(q,d,weight*S(depth,.94,5.8),0.)

class Ink:
 """A local drawing adapter. No change to any shared brush."""
 def __init__(self,s,v):self.s=s;self.v=v
 def __getattr__(self,key):return getattr(self.v,key)
 def path(self,path,color,*args,**kwargs):
  if path is self.s.limb.front:
   with self.v.at():
    # Allow the existing lower coat of skin and the uninterrupted
    # outside line to show through where both projections coincide.
    self.v.clipshape(self.s.nib if color==dress.INK else self.s.window,True)
    return self.v.path(path,color,*args,**kwargs)
  return self.v.path(path,color,*args,**kwargs)
def install():
 if getattr(dress.Sleeve,'_finish6_stroke',False):return
 class Grace(dress.Sleeve):
  _finish6_stroke=True
  def __init__(self,*args,**kwargs):
   super().__init__(*args,**kwargs)
   self.nib=release(self)
   if self.nib is not None:
    self.window=sk.Path().addOval(self.nib.getBounds().makeOutset(1.46,1.46))
  def under(self,v):return super().under(v if self.nib is None else Ink(self,v))
  def front(self,v):return super().front(v if self.nib is None else Ink(self,v))
 dress.Sleeve=Grace
