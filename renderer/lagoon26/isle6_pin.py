"""A thumb finds the underside of the flower. The front finger presses,
shifts a fraction toward the hair and lifts free a moment before the thumb."""
from paper import *
from dataclasses import replace
from indicate import xy,turn
from relay import pool,tint
from stagebody import local,Rxyz
import sorrel
import barrette as pin
A=113.51
B=116.349
def amount(t):return S(t,A,113.74)*(1.-S(t,116.079,B))
def action(t):
 g,c,(bank,tilt,roll)=pin.pins(t)
 k=amount(t)
 follow=event(t,114.384,.268)
 skim=event(t,114.632,.542)
 leave=event(t,115.347,.34)
 settle=event(t,115.611,.319)
 late=event(t,115.766,.41)
 g=replace(g,finger=g.finger+k*(2.86*follow-1.67*skim-3.41*leave),
   curl=g.curl+k*(.228*event(t,114.146,.292)-.134*follow+.126*skim-.281*settle))
 # A small drag while it is held, then a delayed rebound about the pin.
 c+=k*complex(1.19*follow+1.43*skim-1.44*settle+.613*late,
    1.84*follow-1.67*skim+1.67*settle-.974*late)
 bank+=k*(1.78*follow+1.49*skim-2.24*settle+.84*late)
 tilt+=k*(-2.41*follow+.93*skim+2.17*settle-.76*late)
 roll+=k*(2.12*follow+.57*skim-1.92*settle+.69*late)
 return g,c,(bank,tilt,roll)
INDEX=pin.INDEX[:5]+(
 (304.22,307.73,330.6,307.58,343.33,313.29),
 (356.1,319.34,346.87,335.11,314.,337.86))+pin.INDEX[7:]
NAIL=((344.49,318.723),(338.05,324.1,317.8,322.,311.05,315.98),
   (307.89,313.17,308.19,310.33,313.15,310.64),
   (324.32,311.43,337.37,312.9,344.49,318.723),())
class Rig(pin.Bones):
 def __init__(self,g,t):
  super().__init__(g)
  self.k=amount(t)
  # Do not approach with the thumb already intersecting a petal.
  # Rotate from the thumb joint, keeping its whole seam under the palm.
  root=local(245.,496.,-24.)
  wind=S(t,A,113.608)*(1.-S(t,114.134,114.408))
  back=event(t,115.604,.42)
  r=Rxyz(-21.9*wind-5.4*back,-9.13*wind-2.6*back,1.37*wind-.27*back)
  self.last=tuple(b.joint(root,r) for b in self.last)
 def curve(self,ops,channel='palm'):
  fix=INDEX if ops is pin.INDEX else NAIL if ops is pin.NAIL else None
  if fix is not None:
   ops=tuple(tuple(lerp(i,j,self.k)for i,j in zip(a,b))for a,b in zip(ops,fix))
  return super().curve(ops,channel)

def lip(v,tip,color,k):
 brush=sk.Paint(pm(WH))
 brush.setShader(sk.GradientShader.MakeLinear([xy(.348*tip),xy(.846*tip)],
   [tint(color,.0),tint(color,k*.43),tint(color,k)],[.0,.428,1.]))
 v.c.drawPaint(brush)
def dress(v,p,r,axes,k):
 pin.pin(v,p,r,axes)
 bank,tilt,roll=axes
 f=sorrel.STYLE
 lobes,cs,sn=sorrel.profile(*axes,f)
 with v.at(*xy(p),r,bank):
  top=turn(-111.-bank)
  for depth,i,path,clr in lobes:
   arc=shape(*path)
   att=cos(radians(roll+72.*i+21.))
   tip=complex(*path[2][-2:])
   with v.at():
    v.clipshape(arc)
    with v.at():
     v.c.translate(*xy(-.053*top))
     v.clipshape(arc,True)
     lip(v,tip,0xffffcb8c,k*(.389+.281*att))
    with v.at():
     v.c.translate(*xy(.086*top))
     v.clipshape(arc,True)
     lip(v,tip,0xffb72c2a,k*(.232-.159*att))
  rise=f.lift*.46*sn
  with v.at(.0,-rise,1.,.0,cs):
   v.curve([(-.163,.09),(-.062,.192,.156,.144,.197,-.057),
      (.239,.06,.063,.338,-.163,.09),()],0xffffbc6b,a=.759*k)
   pool(v,-.071,-.069,.129,.134,0xffffdd80,.657*k)
   v.dot(-.067,-.071,.056,WH,k)
def rear(v,r,grip,k):
 if k<=.001:return
 back=r.curve(pin.HAND,'base')
 thumb=r.put(350.,363.,'base')
 # Keep the reflected red and the thumb under the nearest petal.
 with v.at():
  v.clipshape(back)
  pool(v,*xy(thumb-3.+2.j),38.,44.,0xffff9061,k*(.11+.229*grip))
  v.c.translate(-6.7,-3.73)
  v.clipshape(back,True)
  pool(v,*xy(thumb+6.+16.j),58.,65.,0xfff49872,k*.411)
 with v.at():
  v.disc(*xy(thumb),76.)
  v.path(back,pin.INK,4.68,.92*k)
def shade(v,r,p,axes,grip,k):
 if grip<.002:return
 finger=r.curve(pin.INDEX,'index')
 # Project the tip on the pin. Only the left half can receive it.
 with v.at():
  mask=sk.Path()
  lobes,cs,sn=sorrel.profile(*axes,sorrel.STYLE)
  for _,_,path,_ in lobes:
   mask.addPath(shape(*path))
  orig=v.c.getTotalMatrix()
  v.c.translate(*xy(p))
  v.c.scale(74.6,74.6)
  v.c.rotate(axes[0])
  v.clipshape(mask)
  v.c.setMatrix(orig)
  v.c.translate(1.55,5.21)
  v.path(finger,0xffb63233,.0,.438*k*grip)
def pad(v,r,k,grip):
 if k<=.001:return
 tip=r.put(346.,318.,'index')
 finger=r.curve(pin.INDEX,'index')
 with v.at():
  v.clipshape(finger)
  v.clipshape(r.curve(pin.NAIL,'index'),True)
  pool(v,*xy(tip-1.+11.j),38.,29.,0xffff8853,k*(.146+.19*grip))
  with v.at(-1.7,-5.5):
   v.clipshape(finger,True)
   pool(v,*xy(tip-6.+14.j),84.,58.,0xffef9267,k*(.226+.242*grip))
 with v.at():
  v.disc(*xy(tip),68.)
  v.path(finger,pin.INK,4.11,.81*k)
 with v.at():
  v.clipshape(r.curve(pin.NAIL,'index'))
  v.oval(*xy(r.put(322.,314.,'index')),8.1,3.18,WH,.9*k)
def folds(v,r,k,grip):
 # The warm lips of two folds stay on the dorsal side of the
 # ink contours. These follow the knuckle as she relaxes her hand.
 if k<=.001:return
 for p in (
  ((192.,397.),(212.,377.,223.,363.,234.,361.),
    (249.,358.,261.,379.,272.46,414.91),
    (265.5,397.78,258.83,388.88,250.92,377.8),
    (241.48,365.73,234.87,365.18,223.12,374.),
    (211.,384.,205.,388.,192.,397.),()),
  ((170.,440.),(203.,418.,225.,401.,234.,398.),
    (250.,392.,264.,425.,270.87,454.12),
    (264.,437.2,256.21,424.69,248.3,412.88),
    (241.38,402.85,237.47,403.06,228.39,408.45),
    (214.93,416.08,195.69,427.05,170.,440.),()),
  ((193.,463.),(212.,451.,222.,443.,232.,431.),
    (233.,439.,238.,453.,239.33,461.08),
    (235.3,452.38,233.33,448.75,231.86,440.58),
    (225.16,449.36,214.62,455.29,202.21,458.97),
    (199.,460.,196.,461.,193.,463.),()),
  ((240.8,495.),(243.,484.,245.,477.,258.,470.),
    (245.,482.,244.,487.,240.8,495.),())
 ):
  v.path(r.curve(p),0xfff5b57e,.0,k*(.292+.044*grip))
def paint(v,t):
 k=amount(t)
 g,p,axes=action(t)
 r=Rig(g,t)
 pin.brace(v,r)
 grip=S(t,114.296,114.421)*(1.-S(t,115.401,115.537))
 rear(v,r,grip,k)
 dress(v,p,74.6,axes,k)
 shade(v,r,p,axes,grip,k)
 pin.fingers(v,r)
 pad(v,r,k,grip)
 folds(v,r,k,grip)
 light=pin.breath(t,114.617,114.925,115.268)
 if light>.001:
  v.star(*xy(p+turn(-47.)*51.1),24.*light,C,1.,11.+24.*light,1.18)
_original=pin.move
def place(v):
 if A<v.t<B and amount(v.t)>1e-6:return paint(v,v.t)
 return _original(v)
def install():
 if getattr(pin,'_isle6_pin',False):return
 pin._isle6_pin=True
 pin.move=place
