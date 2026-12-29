"""A dawn counterpart to the last held view of the bay.
Append after the existing camera. Only the water layer is intercepted.
"""
from copy import copy
from math import sin,cos
import numpy as np
from paper import S,sk,op,R,lerp
from baypose import WIND
from voyage_whale import pathxy
from dawnwater import stations
import sunroad

START,END=15.5,19.947
POINTS=np.linspace(-1.,1.,125)

def smooth(x,a,b):
 p=np.clip((x-a)/(b-a),0.,1.)
 return p*p*(3.-2.*p)

def pool(v,q,strength):
 # Reflect the solar centre about the horizon in the pitched camera.
 # While the disc is only partly visible, favour its upper limb and
 # keep the specular footprint narrow. Cool as the dial starts to form.
 u=(q.sy-540.)/q.f
 z=2.*q.c*q.s*u+q.c*q.c-q.s*q.s
 drop=59.+(q.h-q.sy)*.627/z
 x=q.flare(drop)
 width=.841*q.r/z
 depth=1.37*q.r/z
 stops=[(.0,.341),(.301,.294),(.634,.131),(.81,.043),(1.,.0)]
 with v.at(x,q.h+drop,width,.0,depth):
  glow=sk.Paint(AntiAlias=True)
  colors=[op(0xffffab69,a*strength*.731)for f,a in stops]
  glow.setShader(sk.GradientShader.MakeRadial((.0,.0),1.,colors,[f for f,a in stops]))
  v.c.drawRect(sk.Rect.MakeLTRB(-1.,-drop/depth,1.,1.),glow)

def tracer(v,q,xx,yy,j,strength):
 # Work on the actual crest. The wavelength is tied to its world
 # distance, not its height, so a lifting crest does not pull sideways.
 t=q.t
 u=q.u
 d=np.interp(q.sx,xx,yy)-q.h
 h=(q.h-q.sy)/q.r
 k=strength*.837*S(h,-.862+.785*d/440.,-.274+.712*d/440.)
 if k<=.003:return
 dist=q.f*q.eye/stations()[j][0]
 size=131.+.182*d
 x=q.flare(d)+POINTS*size
 y=np.interp(x,xx,yy)
 axis=x-q.flare(y-q.h)
 # The wind arrives from the right in the opening shot.
 p=axis/(9.87+.113*dist)+1.46*u+1.98*dist*.0383
 field=.544*np.cos(p)+.317*np.cos(1.973*p-.812*u+.037*dist)+.201*np.cos(3.182*p-.596*u+.127*dist)
 face=smooth(field,-.11,.842)
 fall=1.-smooth(np.abs(axis),size*.289,size*.977)
 gust=WIND(t-.21+.00026*d)
 energy=.617+.251*gust+.269*(1.-S(t,16.2,17.67))
 beam=face*fall*energy*lerp(2.6,7.1,S(d,47.,321.))
 for hue,down,up,weight in ((0xffffb86b,.638,1.27,.532),(0xfffff2d2,.056,.819,.711)):
  top=np.stack([x,y-beam*up],1)
  bottom=np.stack([x,y+beam*down],1)
  v.path(pathxy(np.r_[top,bottom[::-1]],True),hue,.0,k*weight)

def edge(v,q,x,y,w,col,h,a,f):
 if w<.07 or a<.001:return
 # A thin, wind-creased taper in the place of each old dash.
 if f<.999:v.bar(x,y,w,.0,col,h,a*(1.-f))
 tau=(x-q.sx)*.037+q.u*2.831+y*.057
 a0=sin(tau);b=cos(1.473*tau-.931*q.u)
 turn=S(y,.0,39.)
 lift=.241+.671*turn
 h*=.947+.159*b
 w=.514*(w+h)*(1.+.109*a0)
 y=max(1.14+.481*h,y+lift*(1.091*a0+.879*b))
 first=-.342*h*a0;last=.341*h*b
 f1=-.573*h
 f2=.486*h
 x+=lift*(2.14*a0-1.71*b)
 pts=[(x-w,y+first),
  (x-.73*w,y+first-.182*h,x-.34*w,y+f1,x+.044*w,y+f1+.1*h*a0),
  (x+.42*w,y+f1+.19*h*b,x+.51*w,y+last-.02*h,x+w,y+last),
  (x+.649*w,y+last+.234*h,x+.35*w,y+f2,x-.159*w,y+f2+.113*h*b),
  (x-.574*w,y+f2-.138*h*a0,x-.79*w,y+first+.138*h,x-w,y+first),()]
 v.curve(pts,col,a=a*f)

def picture(v,q,e,prior):
 t=q.t
 if not START<t<END:return prior(v,q,e)
 layer=copy(v)
 strength=S(t,START,16.197)*(1.-.206*S(t,17.179,17.947))*(1.-S(t,18.39,END))
 seq=0
 edge4=None
 spot=None
 def mark(path,col,sw=.0,a=1.):
  nonlocal seq,edge4
  if col!=0xff1949ad:
   return v.path(path,col,sw,a)
  j=seq
  seq+=1
  if j==0:pool(v,q,strength)
  v.path(path,col,sw,a)
  if j>10:return
  pts=path.getPoints()
  xx,yy=np.array([(p.x(),p.y())for p in pts[:len(pts)//2]]).T
  if j==3:edge4=(xx,yy)
  tracer(v,q,xx,yy,j,strength)
 def flare(x,y,rad,c=R,a=1.,r=.0,thin=.95):
  nonlocal spot
  # Only the fifth star met the balcony edge. Carry both the flare and
  # its tiny companion on the next crest back. Retain the original cue.
  if y==189. and edge4 is not None:
   xx,yy=edge4
   X=x-17.+q.flare(150.)-q.flare(189.)
   Y=np.interp(X,xx,yy)-q.h+7.88
   spot=(x+24.*.81,y-24.*.61,X+19.3,Y-18.69)
   return v.star(X,Y,rad*.868,c,a,r,thin)
  return v.star(x,y,rad,c,a,r,thin)
 def grain(x,y,r,c,a=1.,sw=.0):
  if spot is not None and abs(x-spot[0])<.007 and abs(y-spot[1])<.007:
   return v.dot(spot[2],spot[3],r*.849,c,a,sw)
  return v.dot(x,y,r,c,a,sw)
 def shine(x,y,n,theta,c,w,a=1.):
  if theta==.0 and .0<y<50. and 2.5<=w<=6.1:
   return edge(v,q,x,y,n,c,w,a,S(t,START,16.071))
  return v.bar(x,y,n,theta,c,w,a)
 layer.path=mark
 layer.star=flare
 layer.dot=grain
 layer.bar=shine
 return prior(layer,q,e)

def install():
 if getattr(sunroad,'_shore23',False):return
 prior=sunroad.sea
 sunroad.sea=lambda v,q,e:picture(v,q,e,prior)
 sunroad._shore23=True
