"""One reflected rosette in the bead, from her jaw through contact.
A reverse-mapped water sphere samples the five original lobes of the hairpin.
All distances inside the aperture are in instantaneous water-drop radii.
"""
from paper import *
from petalcatch import LOBES
from dataclasses import dataclass
from indicate import xy
import lowtide as l, tearglass as wet, wellwater as pond
import dew6_glass as drop, dew6_plane as sea, dew6_splash as spray
from tearglass import BREAK,LAND

@dataclass(frozen=True)
class Photo:
 begin:float=201.319
 end:float=201.711
 diameter:float=258.
 up:float=8.
 r:float=1.026
 card:float=4.477
 eye:float=.152
 parallax:float=.502
 shift:float=-.082
 time:float=.098
features=Photo()
water=drop.Lens(features.diameter,1.,1.534)
def petals():
 r=[complex(30.02,.66)]
 for l in LOBES:
  a,b,c,d=r[-1],complex(*l[:2]),complex(*l[2:4]),complex(*l[4:])
  for u in np.linspace(0.,1.,23)[1:]:
   v=1.-u
   r.append(v**3*a+3.*u*v**2*b+3.*u*u*v*c+u**3*d)
 return np.array(r)/63.
LOB=petals()
PIST=np.exp(1j*np.linspace(.0,tau,92))
# Two Snell events through a water sphere, viewed from +z. Invert the odd
# map in radius on the post-focus screen. Everything is in drop radii.
rho=np.linspace(.0,.997,3073)
ia=np.arcsin(rho);tr=np.arcsin(rho/1.333)
exit_angle=2.*tr-ia
slope=np.tan(2.*(ia-tr))
def plane(D):
 return slope*(D-np.cos(exit_angle))-np.sin(exit_angle)
def warp(pts,g):
 rad=abs(pts)
 proj=pts*np.interp(rad,g,rho)/np.maximum(rad,1.e-10)
 return np.c_[proj.real,proj.imag].tolist()
def size(t,B,s=wet.MAG):
 return lerp(s*wet.R0,B.diameter*.5,S(t,B.begin,B.end))/s
def climb(t,B):
 return -B.up*S(t,B.begin,201.512)*(1.-S(t,BREAK,LAND))
def approach(v,t,old,B,words):
 if t<=B.begin or t>=BREAK:return old(v,t,words)
 # Let the iris be occluded by the gathering bead as it contracts.
 d,s=l.carriage(t)
 p,r,cx,cy,sz=l.sky(t,d,s)
 with v.at():
  v.disc(*xy(p),r)
  v.dot(cx,cy,sz,l.color(t))
  l.watercolour(v,t,d,s)
  alpha=S(t,201.032,201.274)*(1.-S(t,201.453,201.522))
  if alpha>0:v.dot(*xy(p),r-2.,J,.87*alpha,4.)
  with v.at(*xy(d),s):
   wet.onface(v,t)
   wet.neck(v,t)
 with v.at(*xy(d),s):
  args=wet.stretch(t)
  wet.bead(v,wet.head(t)+1j*climb(t,B)/s,size(t,B,s),*args[1:])
 if words:
  l.letters(v,t)
  l.recede(v,t)

def focus(t,Q,B):
 y,r,q,tip=drop.pose(t,Q)
 return y+climb(t,B),size(t,B)*wet.MAG,q,tip
def flower(v,t,B):
 d=t-BREAK
 u=S(d,B.shift*.38,B.shift*.47+.203)
 a=S(d,.002,.052)
 if a<.001:return
 z=S(t,LAND-.234,LAND+.062)
 g=plane(B.card+.44*(1.-u)-.24*z)
 c=complex(.262+(B.parallax-.262)*(1.-u)-.106*z,-.962+.767*u+.284*z)
 c*=np.interp(min(.989,abs(c)),rho,g)/max(.001,abs(c))
 w=B.r*(.864+.136*u+.027*z)
 turn=np.exp(1j*radians(-38.+44.*u+15.*z))
 p=w*turn*LOB
 p=p.real+1j*p.imag*(.79+.173*u)
 v.poly(warp(c+p,g),mix(0xffec8662,R,.42+.58*u),.0,a,True)
 v.poly(warp(c+B.eye*w*PIST,g),C,.0,a,True)
def relight(v,t,Q,B):
 y,r,q,tip=focus(t,Q,B)
 b=S(t,BREAK,201.647)
 k=S(t,201.652,201.968)
 warm=event(t,201.594,.358)
 dark,c,h=wet.INKS
 dark=mix(dark,N,.71)
 c=mix(c,U,.96)
 h=mix(h,0xffa3ceff,.86)
 shift=.632
 with v.at(0.,y,r/sqrt(q),0.,r*q):
  body=wet.convex(tip)
  v.path(body,c)
  v.clipshape(body)
  # Reuse the exact contour and the blue tones off her eyelash, and
  # let the open horizon turn slightly at the top of the lens.
  v.curve([(-1.43,.452),(-.55,.566,.32,.803,1.14,-.029),(1.76,1.3),(-1.45,2.),()],h)
  s=b*(1.-.69*k)*.115
  v.curve([(-1.4,.212-s),(-.64,-.36-s,.335,-.794,1.3,-.251+s),
           (1.6,-1.6),(-1.41,-1.711),()],mix(dark,c,.397))
  v.curve([(-1.281,-.395+.09*b),(-.56,-.699-.22*b,.514,-.158-.327*b,1.311,-.305+.37*b),
           (1.21,-1.614),(-1.48,-1.773),()],dark)
  # Two outside cards light the water. The red object stays behind both.
  flower(v,t,B)
  v.curve([(-.931,.185),(-.742,.811,.258,1.092,.81,.332),(.523,.99,-.673,1.188,-.931,.185)],WH)
  if shift>0.:
   with v.at(0,0,1.,-7.+10.*k):
    v.curve([(-.778,.567),(-.304,.964,.295,1.079,.727,.546),
             (.303,1.103,-.406,1.015,-.778,.567)],0xffffd99f,0.,warm*(.5+.4*shift))
  if warm>.0001:
   drop.field(v,.06,.807,.562,.209,P,.347*warm)
  with v.at(.0,.0,1.,-26.+45.*k):
   v.curve([(.39,-.844),(.75,-.766,1.063,-.206,.865,.395),
           (.921,-.233,.748,-.568,.39,-.844)],0xffdfefff,0.,.667*b)
   v.curve([(.498,-.799),(.719,-.702,.934,-.446,.929,-.175),
           (.848,-.496,.623,-.688,.498,-.799)],C,0.,.94*b)
  # Small refracted spot and the softbox reflect once, at the front.
  x=-.436+.06*sin(16.*t)-.103*b-.042*k
  h=-.421-.046*tip-.057*b+.063*k
  with v.at(x,h,.836-.153*b,38.+8.2*b-6.*k):
   v.oval(.0,.0,.315,.615,WH)
   if warm>.005:
    v.curve([(.0,-.659),(.023,-.123,.071,-.044,.427,.0),
           (.084,.038,.034,.064,.0,.656),
           (-.041,.092,-.073,.042,-.427,.0),
           (-.073,-.043,-.037,-.064,.0,-.659)],WH,0.,warm*.855)
  v.dot(-.673+.059*sin(16.*t)-.064*b,.027-.024*b,.078-.023*b,WH)
def sinking(t,Q):
 # At the plane, match the same vertical speed as before contact. The
 # optically heavy cap sinks through the rising wall instead of flattening
 # about a point which is still in the air.
 u=max(0.,t-LAND)
 s=u/features.time;r=Q.diameter*.5
 rate=wet.V0+Q.gravity*(LAND-BREAK)
 k=wet.ringing(LAND)
 h=-r*k+rate*u+(2.021*r*k-features.time*rate)*(s**2*(1.318-.318*s))
 width=1.+.079*S(u,.0,features.time)
 height=1.-.194*S(u,0.,.091)
 return h,width,height
def dome(v,cam,t,Q):
 u=t-LAND
 if u>=features.time:return
 # The reflection and the cap always share the contact point.
 height,xs,ys=sinking(t,Q)
 with v.at():
  v.clip(-261.,-388.,522.,388.+pond.RAIL(u)*spray.scale(Q)*.072)
  with v.at(0.,height,xs,0.,ys):
   v.c.translate(.0,-focus(t,Q,features)[0])
   relight(v,t,Q,features)
def looking_glass(v,t,L):
 u=t-LAND
 gate=S(t,201.603,201.817)*(1.-S(u,-.018,.024))
 if gate<.001:return
 y,r,q,tip=focus(t,L,features)
 # The mirrored image moves up to meet the falling one. Water tremors
 # divide it into horizontal bands. There is no second free bead.
 h=max(.0,-y-r*q)
 close=S(h,159.,0.)
 rad=r*(1.127-.176*close)
 pos=13.+h*.415
 tall=11.+19.*close
 drop.field(v,.0,5.,rad*2.87,17.,U,.157*gate)
 if L.mist:
  drop.field(v,0.,pos,rad*1.76,tall*1.87,J,.76*gate)
  v.oval(0.,pos,1.94*rad,1.409*tall,U,gate*.46)
  v.oval(0.,pos-.212*tall,1.83*rad,.704*tall,J,gate*.88)
  drop.glimmer(v,13.-10.*close,pos+1.,.52*rad,.83*tall,R,gate*(.27+.46*close))
  drop.glimmer(v,-.43*rad,pos-.17*tall,.333*rad,.424*tall,WH,gate*.94)
  drop.glimmer(v,4.7,pos+.32*tall,1.518*rad,.294*tall,C,gate*.97)
  drop.glimmer(v,7.,pos-.49*tall,1.447*rad,.159*tall,WH,gate*.865)
 else:
  drop.glimmer(v,0.,pos*.21,rad*1.68,12.3,U,.42*gate)
  drop.glimmer(v,0.,pos*.21,rad*.69,6.3,J,.9*gate)
def draw(v,t,shine):
 cam,c=pond.sky(t);u=t-LAND
 Q=water
 with v.at(*xy(c)):
  sea.silence(v,t,cam,Q)
  looking_glass(v,t,Q)
  if u<.0:return relight(v,t,Q,features)
  shine(v,cam,t,Q)
  pin=sea.passage(t,c)
  for i in range(3):sea.ridge(v,cam,t,i,Q,pin)
  spray.beads(v,cam,u,Q,False)
  spray.sheet(v,cam,u,Q,True)
  spray.hollow(v,cam,u,Q)
  dome(v,cam,t,Q)
  spray.jet(v,cam,t,Q)
  spray.sheet(v,cam,u,Q,False)
  spray.beads(v,cam,u,Q,True)
