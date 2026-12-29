"""The very same star that lit the girl's hairpin grazes the cat's ears.
The effect is computed on the moving ear shells, before occlusion and ink.
Light never extends beyond an existing contour."""
from functools import wraps
from copy import copy
import numpy as np
import harbor6_honey as lamp, moonwatch, skycat
from paper import sin,ease,S
from celstage import rgb

def ramp(a,b,x):
 u=np.clip((x-a)/(b-a),0,1)
 return u*u*(3.-2.*u)
def unit(v):
 return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1.e-9)
def visitor(t,center):
 u=t-moonwatch.ZERO;pan=ease(u/3.213)
 scale=.718+.045*pan
 pos=complex(941.-64.*pan,1096.-scale*1153.-5.*sin(u*2.61))
 return (lamp.source(t,2.38)-pos)/scale-complex(*center)
def normals(xyz,ear):
 # Different winding for the skull and ears. Close the seam only for
 # meshes that are periodic, never across the edges of the navy patch.
 u=np.gradient(xyz,axis=1);v=np.gradient(xyz,axis=0)
 if np.linalg.norm(xyz[8,0]-xyz[8,-1])<.0001:
  u[:,0]=u[:,-1]=.5*(xyz[:,1]-xyz[:,-2])
 n=unit(np.cross(u,v))
 return -n if ear else n
class Gate:
 def __init__(self,world,source,params,w):
  self.world=world
  self.params=params
  self.src=source
  self.w=w
  self.section=0
 def fabric(self,points,col,*args):
  z,gold,cream,blue,gloss,bounce,skull,pen,reach=self.params
  ear=self.section!=0
  if not ear and not skull:return self.world.fabric(points,col,*args)
  p=points/skycat.PIXEL
  n=normals(p,ear)
  L=np.array([self.src.real,self.src.imag,-z])-p
  r=np.sqrt(L[...,0]**2+L[...,1]**2)
  incidence=(n*unit(L)).sum(axis=-1)
  arc=ramp(.49,.035,n[...,2])
  turn=ramp(.06,.81,incidence)
  rim=ramp(.204,.54,incidence)*(.35+.65*arc)
  back=ramp(.67,-.06,n[...,2])*ramp(-.44,.4,incidence)
  power=self.w*ramp(reach+162.,reach-73.,r)
  if ear:
   edge=ramp(-35.,-87.,p[...,1])
   power=power*(.25+.75*edge)
  else:
   power*=skull*ramp(-9.,-54.,p[...,1])
  color=rgb(col)
  def mix(a,b,v):
   return a+(b-a)*np.clip(v,0.,1.)[...,None]
  # A moving half-vector catches the ink on the reverse of her ear.
  half=unit(unit(L)+np.array([0.,0.,1.]))
  glint=ramp(.812,.992,(n*half).sum(axis=-1))
  honey=power*ramp(-.37,.386,incidence)
  if col==skycat.INK:
   color=mix(color,rgb(0xff974858),power*(.13+.51*back)*gold)
   color=mix(color,rgb(0xfff7934e),gold*honey*(.155+.28*rim+.26*turn))
   color=mix(color,rgb(0xffffda8b),power*gloss*glint**pen)
   color=mix(color,rgb(0xfffff9c9),power*gloss*ramp(.785,1.,glint)**1.79*.31)
  else:
   # A warm core showing through pale fur. Nothing is drawn on top of
   # the cel: hidden surfaces and the lower root stay hidden.
   glow=ramp(-47.,-85.,p[...,1]) if ear else .0
   shade=self.w*skull*ramp(-18.,-56.,p[...,1])*ramp(376.,191.,abs(self.src))
   wash=shade*blue*(1.-.7*honey)*ramp(-.13,.86,n[...,2])
   color=mix(color,rgb(0xff778cd3),wash)
   color=mix(color,rgb(0xffff8940),power*gold*bounce*(.09+.91*glow))
   color=mix(color,rgb(0xfffffee9),cream*honey*(.20+.66*glint+.31*turn))
  return self.world.fabric(points,color,*args)
def print_cel(view,center,t,params,w):
 world=skycat.World(None)
 gate=Gate(world,visitor(t,center),params,w)
 view.cheek(gate)
 view.neck(world,center)
 for s in (-1,1):
  gate.section=s
  view.ear(gate,s)
 view.face(world)
 return skycat.studio().image(world,0.,skycat.STAGE,skycat.CAM)
def body(setting):
 old=getattr(skycat.View.draw,'_gold395',skycat.View.draw)
 if setting is None:skycat.View.draw=old;return
 @wraps(old)
 def draw(self,v,x=335,y=429,seated=False):
  f=v.t*60.
  if not seated or f<=7742. or f>=7846.:return old(self,v,x,y,seated)
  w=S(f,7742.,7764.)*(1.-S(f,7824.,7846.))
  cam=copy(self)
  cam.studio=lambda center:print_cel(self,center,v.t,setting,w)
  return old(cam,v,x,y,seated)
 draw._gold395=old
 skycat.View.draw=draw

import harbor,skia as sk
def ink(base,light,amount):
 return 0xff000000+sum(round(a+(b-a)*min(1.,amount))<<j for j in (16,8,0)
       for a,b in [((base>>j)&255,(light>>j)&255)])
class Edge:
 def __init__(self,c,point,a,radius,hot):
  self.c=c;self.point=point
  self.a=a;self.radius=radius;self.hot=hot
 def __getattr__(self,k):return getattr(self.c,k)
 def drawImage(self,im,x,y,sm,*args):
  if args and im.colorType()==sk.ColorType.kAlpha_8_ColorType:
   pen=args[0];base=pen.getColor()
   if base in (harbor.L,harbor.SB):
    top=base==harbor.L
    k=self.a if top else self.a*.68
    cold=ink(base,0xffe5d1c0,k*.43)
    warm=ink(base,0xffffcf77 if top else 0xffff8f44,k)
    hot=ink(base,self.hot if top else 0xffffac62,k)
    halo=sk.GradientShader.MakeRadial(self.point,self.radius,
                       [hot,hot,warm,cold,base],[.0,.406,.601,.861,1.])
    paint=sk.Paint(pen)
    paint.setShader(halo)
    return self.c.drawImage(im,x,y,sm,paint)
  return self.c.drawImage(im,x,y,sm,*args)
class Key:
 def __init__(self,v,p,a,r,h):
  self.v=v;self.c=Edge(v.c,(p.real,p.imag),a,r,h)
 def __getattr__(self,k):return getattr(self.v,k)
def change(setting):
 old=getattr(harbor.actor,'_key395',harbor.actor)
 if setting is None:
  body(None);harbor.actor=old;return
 r,k,hot,coating=setting[:4]
 duck=setting[4] if len(setting)>4 else 1.
 body(coating)
 @wraps(old)
 def actor(v,x,y,z):
  f=v.t*60.
  if 7742.<f<7846.:
   q=(lamp.source(v.t,2.38)-complex(x,y))/z
   a=k*(duck+(1.-duck)*S(f,7777.,7799.))*S(f,7742.,7764.)*(1.-S(f,7824.,7846.))
   v=Key(v,q,a,r,hot)
  return old(v,x,y,z)
 actor._key395=old;harbor.actor=actor
warm=(82.,.8,1.14,.22,.756,.63,.30,2.14,233.)
def install():
 # Under the brightest petal, keep the crown a third fainter than the
 # edge returning to the cream ear. Let it become gold on the tail.
 change((296.,.946,0xfffff1ba,warm,.688))
