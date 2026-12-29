"""Counterlight in the second leaf, like a little contagion of laughter.

After the shooting star has lit the first leaf, it becomes the warm source.
The blue face stays cool on the far side. The ornament, iris and capillaries
are painted before the mouth, eyes and blush, in the moving leaf's basis.
"""
import laurel,moonbranch as tree
import shore56_scene as scene
from relay import pool
from paper import S,C,N,shape,mix,lerp
from indicate import turn,xy
from functools import wraps
from contextvars import ContextVar
from math import exp,sqrt
from dataclasses import replace
seen=ContextVar('counter248',default=None)
# Timing is local to the 3/4 view across two angles.
def phase(f):
 return S(f,8670.14,8683.4)*(1.-S(f,8690.3,8706.24))
def ember(t):
 first=tree.sprig(t,0)
 q=S(t*60.,8662.77,8676.4)
 local=complex(434.-123.*q,11.+49.*q)
 return first.p+first.sz*turn(first.th)*local
def facets(v,q,a,b,k):
 f=v.t*60.
 r=(ember(v.t)-q.p)*turn(-q.th)/q.sz
 with v.at():
  v.clipshape(laurel.broad(a,b))
  bounce=S(f,8670.,8690.4)
  x=r.real*.421+68.+59.*bounce
  y=r.imag*.498/q.yaw-49.+19.*bounce
  pool(v,x,y,298.,318.,0xffffdb89,k*.615)
  pool(v,x-16.,y+20.,273.,256.,0xffffedc4,k*.531)
def glance(old):
 @wraps(old)
 def change(v,g,n,blue,side,start,lookto,k,ray):
  if not 8670.14<n<8689.2 or k<=.122 or k>=.898:
   return old(v,g,n,blue,side,start,lookto,k,ray)
  active=scene._hold(n,start,start+9.5,8688.,8697.)
  u=lerp(k,S(k,.065,.857),active)
  h=22.-16.*u+1.18*scene._hold(n,8665.,8679.,8686.,8697.)*u
  a=scene._hold(n,8670.14,8674.3,8687.,8689.2)
  e=S(k,.122,.383)*(1.-S(k,.651,.898))*a
  # Delay the outer corner until the lower eyelid has risen.
  # Follow both lids through their midpoint, then solve their handles.
  q=k+a*(.016 if not blue else .026)*side*S(k,.217,.436)*(1.-S(k,.67,.811))
  width=S(q,.344,.841)
  last=S(q,.285,.634)
  r=S(q,.334,.781)
  w=13.+13.*lerp(lerp(k,S(k,.226,.915),active),width,e)
  y1=lerp(7.-1.06725*h-12.*u,-15.71+1.77*r+3.45*last,e)
  y2=lerp(7.+.94875*h-18.75*u,26.-31.26*last,e)
  r0=S(q,.389,.748)
  join=lerp(7.,(y1+y2)*.5+14.4*r0,e)
  top=(4.*y1-join)/3.;low=(4.*y2-join)/3.
  dt=.012*h*(1.-e);db=.035*h*(1.-e)
  inset=lerp(u,r,e)
  lid=shape((-w,join),(-w+.9*u,top+dt,w-1.4*u,top-dt,w,join),
                  (w-14.*inset,low-db,-w+12.*inset,low+db,-w,join),())
  v.path(lid,g.eye)
  lit=lerp(1.-S(k,.121,.71),1.-S(q,.389,.662),e)
  if lit<=.001:return
  d=sqrt(abs(ray)**2+97.**2);half=ray/sqrt(2.*d*(d+97.))
  x=min(4.451,max(-4.51,8.378*half.real))*(1.-u*u)
  y=5.72-14.41*u+(-4.41+17.31*half.imag+(1.19 if blue else -.551))*(1.-u)**1.84
  warmth=scene._hold(n,8656.+blue*3.,8663.+blue*3.,8665.+blue*2.,8675.)
  radius=5.49+.522*warmth
  size=(1.-S(u,.585,.876))*(1.-e*S(k,.44,.636)*.715)*(1.-.664*e*S(q,.348,.688))
  yy=lerp(y-1.891*e*S(k,.29,.69),y1+.432*(y2-y1),e*S(q,.27,.58))
  tint=mix(C,0xffffe4a7,.625*warmth)
  with v.at():
   v.clipshape(lid)
   if size>.0:v.oval(x,yy,2.*radius,2.*radius*size,tint,lit)
   v.dot(max(-6.02,x-7.89),13.1-10.1*u,2.66,C,1.-S(k,.077,.412))
 return change
def install():
 if getattr(tree.paint,'_honey248',False):return
 scene._eye=glance(scene._eye)
 old=tree.paint;orn=laurel.ornament
 @wraps(old)
 def watch(v,q):
  if q.mood is None or q.sz>=.95 or not phase(v.t*60.):return old(v,q)
  token=seen.set(q)
  try:return old(v,q)
  finally:seen.reset(token)
 @wraps(orn)
 def lift(v,g,a=.0,b=.0,*p,**kw):
  q=seen.get()
  if q is not None:
   k=phase(v.t*60.)
   g=replace(g,light=mix(g.light,0xffffe1a4,k))
  orn(v,g,a,b,*p,**kw)
  if q is not None:facets(v,q,a,b,k)
 bit=tree.bud
 @wraps(bit)
 def leaflet(v,orig,position,sz,angle,h,g,*p,**kw):
  end=bit(v,orig,position,sz,angle,h,g,*p,**kw)
  f=v.t*60.;k=phase(f)
  if k and len(p)>=3 and not p[0]:
   x=ember(v.t)
   tx=(x-position)*turn(-angle)/sz
   r=complex(tx.real,tx.imag/h)
   k*=S(f,8666.,8679.)*exp(-(abs((r-226.-7j)*sz)/377.)**2)
   if k>1.e-4:
    with v.at(*xy(position),sz,angle,h*sz):
     arc,flex=p[1:3]
     with v.at():
      v.clipshape(laurel.broad(arc,flex))
      pool(v,222.+.16*(r.real-222.),r.imag*.054,455.,426.,0xffffcd7f,.279*k)
  return end
 bunch=tree.cluster
 @wraps(bunch)
 def spill(v,t,*p,**kw):
  k=phase(v.t*60.)
  if k:
   x=ember(t)
   pool(v,x.real,x.imag,309.,242.,0xffffb95c,.146*k)
  return bunch(v,t,*p,**kw)
 watch._honey248=True;tree.paint=watch;laurel.ornament=lift
 tree.bud=leaflet;tree.cluster=spill
