"""Change the focal length and vertical shift
of the registered carriage view together. Keep the lyric on the
original image plane and hold its baseline as the glass contracts."""
from paper import *
from copy import copy
import cut
def smoother(a,b,n):
 x=sat((n-a)/(b-a))
 return x*x*x*(10.+x*(-15.+6.*x))
def camera(n):
 # Project the 3D mounts, distant lens and horizon under one focal law.
 # A second, gentler return counteracts the natural departure of the car.
 a=smoother(2795.1,2819.5,n)*(1.-smoother(2966.5,2999.,n))
 depth=.042*(1.-.83*smoother(2827.,2957.,n))
 return 1.-depth*a,28.*a,32.
def spacing(s):
 # Both neighbours approach together. The inward edge of the mask and
 # its enamel reveal always share the same displacement.
 return 1670.+309.*sat((.998-s)/.336)**2.52

def seals():
 import oceanroom26 as room,conch30_enamel as rim,rollingglass as rr
 opening,finish=room.aperture,room.finish
 def opening3(pl,s):
  if s<=.662 or s>=.998:return opening(pl,s)
  x,y,w,h,r=rim.size(s)
  path=sk.Path()
  path.addRoundRect(xywh(x,y,w,h),r,r)
  for j in (-1.,1.):
   path.addRoundRect(xywh(j*spacing(s),0.,1560.,742.),85.,85.)
  path.transform(rr.transform(pl['glass']))
  return path
 def finish3(v,pl,q,s,d):
  if s<=.706 or s>=.998:return finish(v,pl,q,s,d)
  x,y,w,h,r=rim.size(s)
  mask=S(s,.706,.885)
  roll=1.-S(s,.439,.757)
  gain=mask+.82*(1.-mask)
  with v.at():
   v.c.concat(rr.transform(pl['bead']))
   if roll:v.sq(x,y,w+35.,h+35.,N,r+17.,roll*.216,42.)
   v.sq(x,y,w+35.,h+35.,C,r+17.,gain,3.+roll*7.)
   for j in (-1.,1.):
    v.sq(j*spacing(s),0.,1595.,777.,C,102.,mask,3.)
   v.sq(.0,.0,1582.,767.,0xff6e94c8,97.,.612*d*mask,2.47)
 room.aperture=opening3
 room.finish=finish3
def view(v,old):
 t=v.t
 n=t*60.
 if n<2795.1 or n>=2999.2:return old(v)
 z,d,raise_by=camera(n)
 p=copy(v)
 def words(key,x,y,*a,**kw):
  if key!='view':return v.sing(key,x,y,*a,**kw)
  with v.at(960.,472.,1./z):
   v.c.translate(-960.,-472.+d)
   return v.sing(key,x,y-raise_by,*a,**kw)
 p.sing=words
 with v.at(960.,472.-d,z):
  v.c.translate(-960.,-472.)
  return old(p)
def install():
 import rollingglass as rr
 prior=cut.draw
 if getattr(prior,'_openbay47',False):return
 def compose(v):
  return view(v,prior)
 compose._openbay47=True
 cut.draw=compose
 # Compensate the separate sky field behind the physical opening.
 sky=rr.before
 def curtain(v,s,start,span):
  n=v.t*60.
  if n<=2795.1 or n>=2850.:return sky(v,s,start,span)
  z,d,_=camera(n)
  with v.at(960.,472.,1./z):
   v.c.translate(-960.,-472.+d)
   return sky(v,s,start,span)
 rr.before=curtain
 seals()
