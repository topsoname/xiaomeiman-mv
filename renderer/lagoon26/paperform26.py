"""Registration hooks for separately animated ink and cloth contours.
The two hand-drawn keys define an orthographic model of the face. Offsets,
when present, belong to its BEZIER CONTROL POINTS in each pose, not to pixels.
No source cel is resampled through a fitted map.
"""
from paper import *
import arcface
import zlib
@lru_cache(None)
def label(a,b):
 n='%08x'%(zlib.crc32((a+'|'+b).encode('ascii'))&0xffffffff)
 return n
CACHE={}
PENCIL=None
def setdrawing(values):
 global CACHE
 CACHE=values;registered.cache_clear()
@lru_cache(None)
def registered(a,b):
 tag=label(a,b)
 m,x,y,z=arcface.turn(a,b)
 if tag in CACHE:
  dx,dy=CACHE[tag]
  x=x+dx;y=y+dy
  angle=radians(38.)
  z=((y[:,0]-1434.)-cos(angle)*(x[:,0]-1434.))/sin(angle)
 return tag,m,x,y,z
def geometry(self,a,b,f=None,roundness=.0,lift=.0,sway=.0):
 tag,m,x,y,z=registered(a,b)
 u=self.w if f is None else f
 pts=x+(y-x)*u
 if roundness:
  angle=radians(38.)*u
  direct=(x[:,0]-self.pin)*cos(angle)+z*sin(angle)
  pts[:,0]+=roundness*(direct+self.pin-pts[:,0])
 if lift:pts[:,1]+=lift*sin(pi*u)
 if sway:pts[:,0]+=sway*sin(pi*u)
 if PENCIL is not None:return PENCIL.trace(a,b,tag,m,pts,self)
 nums=pts.ravel().tolist()
 return shape(*[nums[j:j+n]for j,n in m])
def install():
 arcface.Face.path=geometry
