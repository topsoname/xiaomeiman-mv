"""One soft squeeze from the storm cloud to the tuft, in the original shot.

Install after wx_scene (and after noon8_scene where present). Each native
exposure and recollection is solved independently. The hand and its subject
share one contour, including the path used by the gold thread.
"""
from contextvars import ContextVar
from math import atan2,degrees
import numpy as np
import cottoncloud as sugar
import sugargrip as hand
import gesture
from paper import S,event,polygon,shape,pm,sk,mix

FIRST,LAST=2175.65,2246.4
phase=ContextVar('noon26_shadow',default=None)

def _area2(p):
 x,y=p.T
 return (np.sum(x[:-1]*y[1:]-y[:-1]*x[1:])+x[-1]*y[0]-y[-1]*x[0])

# Around the saddle between the first two lobes of cottoncloud.outline.
# Leave some of that little arc in view at maximum compression.
_fleece=np.maximum(.0,1.-((np.arange(760)-76.)/75.)**2)**3

class Load:
 def __init__(self,n):
  self.n=n
  self.p=None
  self.actor=None
  # The index lands first. A small turn of the thumb finishes the hold
  # before the existing wave traverses the cloud.
  self.left=S(n,FIRST,2186.2)
  self.right=S(n,2178.15,2189.9)
  self.push=S(n,2191.5,2215.65)
  self.thumb=S(n,2194.8,2216.8)
  self.settle=1.-S(n,2211.7,2227.8)
  self.unroll=1.-S(n,2229.4,2238.98)
  self.letgo=.564*event(n,2237.5,8.9)
  self.felt=S(n,2212.6,2225.8)*(1.-S(n,2227.,2237.7))

 def outline(self,source,t):
  if self.p is not None:return self.p
  old=source(t)
  p=old.copy()
  X,Y=old.T;x,y=p.T
  # Foreshorten along the squeeze, then carry the pressure around each
  # lobe. Cotton wells up either side of the two pads at different rates.
  x*=1.-1.2402*(.006*(self.left+self.right)+.041*self.push)*self.settle+.011*self.letgo
  for s,land,work,r,d in ((-1,self.left,self.push,58.,1.),(1,self.right,self.thumb,68.,.76)):
   lead=(4.8+6.7*self.settle)*land+(2.4+3.6*self.settle)*work
   load=1.17*d*(lead*self.unroll-4.8*self.letgo)
   center=sugar.padheight(t,s)+(6.5 if s<0 else 9.)*self.settle
   z=(Y-center)/r
   v=np.clip((s*X-49.)/104.,.0,1.)
   h=load*v*v*(3.-2.*v)*np.exp(-.5*z*z)
   x-=s*h*(1.-.85*z*z)
   y+=.216*h*z
  x+=7.6*self.felt*_fleece
  y-=4.18*self.felt*_fleece
  # Keep the area of this particular inbetween, including the progress
  # of the original cloud-to-candy morph.
  y+=(y+26.)*(_area2(old)/_area2(p)-1.)
  self.p=p
  return p

 def pose(self,source,t):
  actor=source(t)
  self.actor=actor
  for s,c,work,land,l1,l2,l3 in ((-1,actor.i,self.push,self.left,197.,120.,79.),
                                 (1,actor.j,self.thumb,self.right,186.,118.,96.)):
   q=(land*.52+work*.48)*self.settle*.95
   pivot=2.6*self.felt if s<0 else 0.
   if q<1.e-6 and not pivot:continue
   a,_,joint,d=c
   u=d-joint
   tip=degrees(atan2(u[1],u[0]))+s*(10.95 if s<0 else 7.7)*q-pivot
   target=d+np.array((-s*q*(6.1 if s<0 else 4.3),(4.9 if s<0 else 7.)*q))
   c[:]=hand.bend(a,target,l1,l2,l3,tip,s)
  return actor

 def underside(self,v):
  # Contact on the far side. Confine it to the thumb, inside its ink.
  w=S(self.n,2179.6,2185.5)*(1.-S(self.n,2234.,2238.12))
  if w<=.0001:return
  f=self.actor
  with v.at(*f.origin):
   cover=shape(*(hand.pad(f.j,1)+[()]))
   v.clipshape(cover)
   line=sk.Path()
   pm(0xff142545,1.,7.2).getFillPath(cover,line)
   v.clipshape(line,True)
   edge=polygon(self.p-f.origin+(11.4,10.2));edge.close()
   tone=mix(0xffdee0e4,0xfff4d8b8,S(self.n,2213.75,2220.6))
   v.path(edge,tone,0.,.7416*w)

 def shade(self,v):
  # On the near side the leading finger casts a narrow warm crescent.
  w=S(self.n,2213.75,2219.5)*(1.-S(self.n,2234.6,2239.3))
  if w<=.0001:return
  f=self.actor
  # Clip to the inside of the actual ink stroke, including the trough
  # where the tip rolls off. A radial inset lost the final couple of pixels.
  edge=polygon(self.p);edge.close()
  with v.at():
   v.clipshape(edge)
   line=sk.Path()
   pm(0xff142545,1.,5.5).getFillPath(edge,line)
   v.clipshape(line,True)
   v.c.translate(*f.origin)
   with v.at(6.31,8.79):
    v.curve(hand.pad(f.i,-1)+[()],0xfff2ad73,0,.46041*w)

def install():
 if getattr(gesture.cotton,'_noon26_taffy',False):return
 pinch=gesture.cotton
 outline=sugar.outline
 pads=hand.outline
 pose=hand.pose
 body=sugar.body
 radial=gesture.pt
 def clear(x,y,r,a):
  ctx=phase.get()
  # Carry the existing three marks just clear of the closing thumb.
  if ctx is not None and ctx.actor is not None and 2213.<ctx.n<2234. and a in (-16,8,32):
   tip=ctx.actor.j[-1]+ctx.actor.origin
   if x==tip[0] and y==tip[1]:
    x+=14.;y+=6.6
  return radial(x,y,r,a)
 def seam(t):
  ctx=phase.get()
  return outline(t) if ctx is None else ctx.outline(outline,t)
 def touch(t):
  ctx=phase.get()
  return pads(t) if ctx is None else ctx.outline(pads,t)
 def curl(t):
  ctx=phase.get()
  return pose(t) if ctx is None else ctx.pose(pose,t)
 def tuft(v,t,m=.0):
  ctx=phase.get()
  if ctx is not None:ctx.underside(v)
  result=body(v,t,m)
  if ctx is not None:ctx.shade(v)
  return result
 def take(v,u,pin=True):
  n=v.t*60.
  if not FIRST<n<LAST:return pinch(v,u,pin)
  token=phase.set(Load(n))
  try:return pinch(v,u,pin)
  finally:phase.reset(token)
 take._noon26_taffy=True
 gesture.pt=clear
 gesture.cotton=take
 sugar.outline=seam
 hand.outline=touch
 hand.pose=curl
 sugar.body=tuft
