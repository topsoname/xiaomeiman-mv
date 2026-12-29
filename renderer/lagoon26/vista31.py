"""Saltwater in the existing dawn eye. An exposure is attached before the blink and projection."""
from paper import *
from contextvars import ContextVar
from softstop26 import e
import dayeyes as face,saltprint
local_eye=ContextVar('littoral',default=None)
# Values from nine full-colour lens tests. Original three highlight shapes remain.
TONES=(.63,.57,.74,.58,.8,.76,.618,.038,.18)
def glyph(v,x,y,rx,ry,ang,t,up,caustic,horizon,w,top):
 # Plane of reflection travels from left into the lens. Hold as she looks away.
 roll=S(t,9.94,11.395)
 hover=.62*e(t,9.21,9.63,10.23)+e(t,10.04,10.712,11.595)
 h=.61+.29*hover
 with v.at(x,y,rx/30.,ang,ry/33.):
  v.clipshape(sk.Path().addOval(xywh(.0,0.,54.4,59.8)))
  ceil=0xff192d55
  p=sk.Paint(pm(WH))
  p.setShader(sk.GradientShader.MakeLinear([(0.,-9.),(-1.,32.)],[ceil,0xff2f5899,0xff5999df,0xff88c0eb],[.0,.378,.736,1.]))
  p.setAlphaf(w*up*(.77+.23*h))
  v.c.drawOval(xywh(.0,0.,56.,61.),p)
  v.oval(.0,-5.,28.,41.,0xff10203e,w*up*.72)
  # No moving dots. The mostly obscured limb and single line skim the water.
  with v.at(-3.+roll*4.,18.6+.72*roll,1.,-ang*.55):
   xc=-8.+17.8*roll
   v.curve([(-24.,-8.),(-20.,-.5,-5.4,2.2,.0,1.),
            (14.,-.1,18.,-4.,23.,-9.5),(18.,.0,13.,7.,.0,8.8),
            (-11.,8.81,-21.,4.,-24.,-8.),()],0xff86d2ff,0.,caustic*w*(.48+.39*h))
   u=xc*1.38
   v.curve([(u-16.,1.6),(u-6.,2.6,u+8.,2.,u+17.,-.44),
            (u+11.,2.28,u-9.,4.84,u-16.,1.6),()],0xffffd077,0.,horizon*w*h)
   v.curve([(u-11.,5.94),(u-1.,6.6,u+9.,5.,u+12.,4.),
            (u+8.,6.,u-2.,7.64,u-11.,5.94),()],0xfffffcdf,0.,horizon*w*hover)
  if top:
   v.curve([(-31.,-15.),(-18.,-17.,-3.,-15.2,12.,-18.5),
            (5.3,-15.5,-17.,-11.,-29.,-10.45),()],0xff82b5e4,0.,top*w*.42)
def install():
 if getattr(face,'_vista31',False):return
 face._vista31=True
 prior=face.eye; old=face.oval
 def portrait(v,t,j,settling=False):
  if t<=7.455 or t>=13.549:return prior(v,t,j,settling)
  state=[v,t,j,-1,S(t,7.455,8.02)*(1.-S(t,12.704,13.549))]
  token=local_eye.set(state)
  try:return prior(v,t,j,settling)
  finally:local_eye.reset(token)
 def echo(c,x,y,rx,ry,ang,col):
  st=local_eye.get()
  if st is None:return old(c,x,y,rx,ry,ang,col)
  v,t,j,i,w=st;st[3]+=1
  up,cs,hl,lo,ht,s,temp,sky,top=TONES
  if i<0:
   old(c,x,y,rx,ry,ang,col)
   glyph(v,x,y,rx,ry,ang,t,up,cs,hl,w,top)
   return
  glisten=e(t,10.037,10.676,11.556)
  slip=S(t,9.8,11.647)-.36
  if i==2:
   # A small pearl remains legible at phone width. Her original 3-spot pattern stays intact.
   x+=s*3.26*slip*w
   y-=w*(.51*glisten+.19)
   ry*=lerp(1.,ht,w)
   rx*=1.+.029*w*glisten
   col=mix(col,mix(0xffa2deff,0xffffc251,temp*glisten),w*lo)
  elif i==1:
   col=mix(col,0xffffdfaa,sky*glisten)
   x+=s*slip*w
  return old(c,x,y,rx,ry,ang,col)
 face.eye=portrait
 face.oval=echo
 saltprint.flowers.cache_clear()
 saltprint.texture.cache_clear()
