"""The aperture contracts to a bead and the very same flower turns in it.
Positions relative to the water mark. No change to the face camera.
"""
from paper import *
from dataclasses import dataclass
from tearglass import BREAK, LAND, WATER, HOME, V0
import tearglass as wet
from petalcatch import FLOWER

@dataclass(frozen=True)
class Lens:
 diameter:float
 mist:float
 first:float

 @property
 def magnification(self):return self.diameter*.5/wet.radius(LAND)
 @property
 def gravity(self):
  # Preserve the derivative at the cut and make the lowest point meet
  # the contact plane on exactly the original frame.
  d=LAND-BREAK
  return 2.*(WATER-HOME.imag-self.diameter*.5*wet.ringing(LAND)-V0*d)/d**2

GLASS=Lens(136.,1.,1.28)
LINE=Lens(111.,0.,1.08)

def pose(t,L):
 u=t-LAND
 d=t-BREAK
 h=HOME.imag+V0*d+.5*L.gravity*d*d-WATER
 r=lerp(wet.radius(BREAK),.5*L.diameter,S(t,BREAK,LAND-.055))
 q=wet.ringing(t)*(1.-.291*S(u,.0,.068))
 tip=.165*(1.-S(d,0.,.041))
 return h,r,q,tip

def flower(v,t):
 # A virtual image enters from the high side of the meniscus. Its radial
 # foreshortening vanishes as it moves to the optical axis.
 u=S(t,201.58,201.753)
 if u<.004:return
 z=S(t,201.747,201.992)
 x=.429-.209*u-.163*z
 y=-.989+.812*u+.296*z
 scale=(.506+.031*z)*(.265+.735*sqrt(u))/63.
 flat=.623+.377*u-.102*S(t,201.925,201.977)
 with v.at(x,y,scale,51.*u+21.*z-42.,scale*flat):
  v.path(FLOWER,mix(0xffeb8060,R,S(u,0.,.51)))
  v.dot(0.,0.,14.74,C)

def glass(v,t,L):
 y,r,q,tip=pose(t,L)
 b=S(t,BREAK,201.708)
 shine=sin(t*16.)
 wet.bead(v,1j*y,r,q,.0,tip,1.,shine)
 if not b:return
 with v.at(0.,y,r/sqrt(q),0.,r*q):
  v.clipshape(wet.convex(tip))
  flower(v,t)
  v.curve([(-.801,.238),(-.716,.594,-.273,.879,.294,.696),
         (.071,.84,-.594,.832,-.801,.238)],WH,0.,.67*b)
  # One narrow source. A small warm line slides along the refracting rim,
  # opposite the broad reflection already present in the tear.
  k=S(t,201.644,201.951)
  with v.at(0.,0.,1.,-25.+47.*k):
   v.curve([(.39,-.844),(.75,-.766,1.063,-.206,.865,.395),
          (.921,-.233,.748,-.568,.39,-.844)],0xffdfefff,0.,.671*b)
   v.curve([(.498,-.799),(.719,-.702,.934,-.446,.929,-.175),
          (.848,-.496,.623,-.688,.498,-.799)],WH,0.,.83*b)
  # Screen-left key eases into focus as its light is caught by the rim.
  glint=event(t,201.652,.249)
  if glint>.002:
   with v.at(-.436+.06*shine,-.421-.046*tip,1.,-51.):
    v.curve([(-.55,0.),(-.17,-.016,-.031,-.028,0.,-.346),
          (.03,-.064,.117,-.027,.546,.0),
          (.118,.028,.029,.049,.0,.346),
          (-.029,.049,-.1,.03,-.55,0.)],WH,0.,glint*.79)

def field(v,x,y,w,h,c,a):
 if a<.003 or w<.05 or h<.05:return
 with v.at(x,y,w,0.,h):
  p=sk.Paint(AntiAlias=True)
  p.setShader(sk.GradientShader.MakeRadial((0.,0.),1.,
   [op(c,a),op(c,.743*a),op(c,.175*a),op(c,.0)],[.0,.244,.74,1.]))
  v.c.drawCircle(.0,.0,1.,p)

def glimmer(v,x,y,w,h,c,a):
 if a<.006 or w<.2 or h<.21:return
 with v.at(x,y,w,0.,h):
  v.curve([(-1.,.0),(-.35,-.641,.347,-.453,1.,.0),
         (.34,.643,-.186,.574,-1.,.0)],c,0.,a)

def looking_glass(v,t,L):
 u=t-LAND
 gate=S(t,201.603,201.817)*(1.-S(u,-.018,.024))
 if gate<.001:return
 y,r,q,tip=pose(t,L)
 # The mirrored image moves up to meet the falling one. Water tremors
 # divide it into horizontal bands. There is no second free bead.
 h=max(.0,-y-r*q)
 close=S(h,159.,0.)
 rad=r*(1.127-.176*close)
 pos=13.+h*.415
 tall=11.+19.*close
 field(v,.0,5.,rad*2.87,17.,U,.157*gate)
 if L.mist:
  field(v,0.,pos,rad*1.76,tall*1.87,J,.76*gate)
  v.oval(0.,pos,1.94*rad,1.409*tall,U,gate*.46)
  v.oval(0.,pos-.212*tall,1.83*rad,.704*tall,J,gate*.88)
  glimmer(v,13.-10.*close,pos+1.,.52*rad,.83*tall,R,gate*(.27+.46*close))
  glimmer(v,-.43*rad,pos-.17*tall,.333*rad,.424*tall,WH,gate*.94)
  glimmer(v,4.7,pos+.32*tall,1.518*rad,.294*tall,C,gate*.97)
  glimmer(v,7.,pos-.49*tall,1.447*rad,.159*tall,WH,gate*.865)
 else:
  glimmer(v,0.,pos*.21,rad*1.68,12.3,U,.42*gate)
  glimmer(v,0.,pos*.21,rad*.69,6.3,J,.9*gate)
