"""A pair of freely hanging legs. Calibrated in the original side-saddle
drawing at unit scale. Positive yaw turns the toes to the image right.
"""
from wharf import World,studio,shin
from footwork import Rxyz,vec
from types import SimpleNamespace
from paper import *
import dangle,indicate

WINDOW=(-311.,733.,888.,800.)
CAM=(600.,655.,4333.)
def leg(s,a=0,b=0,yaw=0):
 # The hip-to-knee line points to screen left. The nearer knee and
 # ankle are also closer to the camera. Keep the two shin lengths equal.
 A=vec(271.+31.25*s,861.8+1.6*s,53.5*s)
 curl=16.77-1.02*s+a
 veil=-1.75-5.95*s
 B=Rxyz(0.,yaw-53.19,0.)@Rxyz(curl,0.,veil)
 d=A+B@vec(0,392.,0)
 C=B@Rxyz(-39.78-1.68*s+b,-1.-.1*s,-3.41*s)
 return SimpleNamespace(joint=A,terminal=d,B=B*(392./428.),C=C*.888,s=s)

def cast(legs):
 w=World(None)
 for j,l in enumerate(legs):shin(w,l,3+j*4,False)
 return w
def show(v,legs,cam=CAM):
 img=studio().image(cast(legs),1.34,WINDOW,cam)
 edge=sk.Paint(AntiAlias=True,ColorFilter=sk.ColorFilters.Blend(0xff152544,sk.BlendMode.kSrcIn))
 with v.at(.33,1.65):v.c.drawImageRect(img,rect4(*WINDOW),sampler('best'),edge)
 v.c.drawImageRect(img,rect4(*WINDOW),sampler('best'))

@lru_cache(None)
def oldlegs():
 return shape((121,859),(143,889),(157,891,197,877,242.9,903.3),
    (248,878),(273,874,318,895,350,939),(362,951),(365,999),
    (452,1147),(496,1410),(-16,1410),(-15,852),())
def hidden(v):
 v.curve([(159,868),(182,843),(277,852),(383,973),(389,1002),
    (365,1002,325,990,291,976),(245,963,190,940,175,922),
    (164,909,184,902,171,891),(165,887,152,881,159,868),()],0xff152544)
@lru_cache(None)
def swing(s):
 # Heel pushes off on the sung lift and again just before the tap.
 # The nearer leg trails and has less range.
 return dangle.integrate(dangle.Load(drag=.154 if s<0 else .196),
        ((-.213,.149,26),(.416,.172,-15),(1.129,.205,29),(1.77,.184,-12),(2.359,.211,12)))
def phase(s,t):
 x=swing(s)
 lag=0. if s<0 else .129
 def pos(dt):return float(np.interp(t-lag-dt,x[:,0],x[:,1]))
 bend=17.73+pos(0)
 point=.44*(17.7+pos(.074))
 if s==1:
  bend*=.656
  point*=.788
 return s,bend,point,1.52*sin((t-lag)*3.24-.78)
def legs_at(u):
 return [leg(*phase(s,u)) for s in (-1,1)]

def place(q,u):
 x,y,r=q.crown(-19.)
 return x,y+9.,.61*r+1.+.62*sin(2.68*u-.436),420.*q.scale/1394.
def compose(v,legs):
 hidden(v)
 show(v,legs)
 with v.at():
  v.clipshape(oldlegs(),True)
  v.clipshape(indicate.armhole(),True)
  # One compact ink plate on the unlit edge. Keep the shadow sharp.
  v.art('aeronaut',.33,1.72,1394,0,0,quality='best',sil=0xff152544)
  v.art('aeronaut',0,0,1394,0,0,quality='best')
 indicate.draw(v,indicate.pose(v.t-173.39))

def sit(v,q,u):
 x,y,r,s=place(q,u)
 with v.at():
  v.clipshape(q.outline)
  with v.at(x,y,s,r):
   v.oval(-97.,57.,565.,80.,q.mid,.57)
   v.oval(-126.,43.,467.,76.,q.ink,.12)
 with v.at(x,y,s,r):
  v.c.translate(-638,-852)
  compose(v,legs_at(u))
