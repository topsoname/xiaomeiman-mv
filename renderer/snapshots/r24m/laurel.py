"""Painted leaves. Stems grow out of the midrib, not the corners of a bounding box."""
from paper import *
from indicate import xy,turn,stamp
from nestline import unit
from dataclasses import dataclass
from breezy import breath

@dataclass(frozen=True)
class Enamel:
 face:int
 dark:int
 vein:int
 light:int
 eye:int=N
 cheek:int=R
 tongue:int=R
 blush_gap:float=0.
 vein_inset:float=0.
WHITE=Enamel(C,0xffffdec0,0xffe89056,0xffffad84)
GOLD=Enamel(P,0xffffa14e,0xffd85c3e,0xfffff4c6)
AZURE=Enamel(L,0xff81aef1,0xff466dda,C)
BLUE=Enamel(0xff4a75db,0xff2f50a7,0xffa2c9ff,0xff9ec4ff,C,0xffffcf64,0xffffdc66)
CORAL=Enamel(R,0xffe1382c,0xffffb57d,C,C,P,P)
NIGHT=Enamel(N,0xff253e6e,0xff6d9cee,0xff99c3ff,C,P,P)
JADE=Enamel(0xff2d4887,0xff22396a,0xff6383ca,0xff6e91e7)
DEEP=Enamel(0xff1c345e,0xff243e74,0xff4b68a7,0xff30467f)
FAR=Enamel(0xff253f80,0xff223974,0xff3f5689,0xff284880)
HAZE=Enamel(0xff5383da,0xff396bc8,0xff97b6f2,L)

def tendon(v,a,b,c,d,w,final,col):
 # Slight bulge at the node, a much finer tip.
 p=unit(b-a)*.5j*w;q=unit(c-b)*.5j*w
 r=unit(d-c)*.5j*final
 v.path(shape(xy(a-p),stamp(b-.821*q,c-.867*r,d-r),
       stamp(d-r*.37,d+r*.71,d+r),stamp(c+r,b+q,a+p),()),col)
def stalk(v,a,b,c,w=11.,final=2.,bend=11.):
 if abs(b-a)<.12:return
 d=b-a
 z=bend*1j*unit(d)
 tendon(v,a,a+.466*d+z,b-.355*d+.351*z,b,w,final,c)
def lip(v,g,m):
 m=sat(m)
 # A restrained arc opens into laughter in the same silhouette.
 x=32.+7.*m
 y=14.1+34.*m
 top=((-x,.0),(-21.,10.-6.8*m,19.,10.-6.5*m,x,-2.3))
 end=((x,-2.3),(24.,y*1.31,-25.,y*1.28,-x,.0))
 p=shape(*top,*end[1:],())
 v.path(p,g.eye)
 if m>.185:
  with v.at():
   v.clipshape(p)
   a=S(m,.185,.94)
   v.oval(.0,y+3.7,67.,46.*a,g.tongue)
def expression(v,g,look=.0j,happy=.0,mouth=.0,tilt=.0,wink=.0):
 for s in [-1.,1.]:
  k=sat(happy+wink*s)
  lift=9.*k
  with v.at(s*67.,-12.-lift+5.*s*tilt,1.,6.*s-2.*tilt):
   w=13.+13.*k;h=22.-16.*k
   # The lids meet in a single gently tapered crescent.
   shell=shape((-w,7.),(-w+.9*k,7.-1.411*h-16.*k,w-1.4*k,7.-1.435*h-16.*k,w,7.),
               (w-14.*k,7.+1.23*h-25.*k,-w+12.*k,7.+1.3*h-25.*k,-w,7.),())
   v.path(shell,g.eye)
   a=1.-S(k,.18,.58)
   if a>.0:
    c=C if g.eye==N else N
    with v.at():
     v.clipshape(shell)
     v.dot(look.real*3.71+4.,look.imag*3.2-1.82-6.*k,5.68,c,a)
     v.dot(look.real*3.71-5.,look.imag*3.+12.4-5.*k,2.7,c,a)
  with v.at((88.+.6*g.blush_gap)*s,24.+3.*s*tilt-7.*k+g.blush_gap):
   for i in [-1,0,1]:v.line(13.*i+6.,-7.,13.*i-6.,6.,g.cheek,5.38,.904)
 with v.at(.0,9.4-4.*happy,1.,tilt*5.):
  lip(v,g,mouth)

def oval_ops(a=.0,b=.0):
 # Move the two quarters of the blade differently when it takes wind.
 return ((0.,.0),(56.,-146.-14.*a,218.,-192.-17.*a,333.,-100.+28.*b),
  (396.,-53.+28.*b,424.,-18.+6.*b,460.,.0),
  (413.,20.+14.*a,368.,77.+17.*a,269.,96.+15.*a),
  (123.,123.+25.*a,32.,64.+11.*a,.0,.0),())
def broad(a=.0,b=.0):return shape(*oval_ops(a,b))
def ornament(v,g,a=0.,b=.0,mask=True):
 p=broad(a,b)
 v.path(p,g.face)
 with v.at():
  v.clipshape(p)
  v.curve([(-1.,-3.),(57.,52.,176.,103.+21.*a,283.,83.+17.*a),
      (355.,71.+13.*a,405.,32.,463.,-3.),
      (472.,167.),(-1.,167.),()],g.dark)
  # The fine side veins stop before the eyes.
  if g.vein_inset:
   v.curve([(g.vein_inset,-6.5),(36.,-22.,62.,-30.,96.,-34.),
      (58.,-26.,32.,-11.,g.vein_inset,-6.5)],g.vein)
  else:
   v.curve([(-12.,3.),(31.,-24.,62.,-30.,96.,-34.),
      (58.,-26.,32.,-11.,-7.,14.)],g.vein)
  v.curve([(32.,-14.),(40.,-37.,58.,-48.,78.,-66.),
    (57.,-46.,44.,-28.,39.,-14.)],g.vein)
  v.curve([(57.,-24.),(77.,-15.,88.,.0,94.,10.),
    (82.,.0,63.,-15.,48.,-19.)],g.vein)
  v.curve([(352.,-13.),(401.,-17.,443.,-9.,462.,1.),
      (417.,-7.,391.,-8.,352.,-13.)],g.vein,.0,.867)
  v.curve([(394.,-12.),(389.,-33.,376.,-47.,365.,-54.),
           (376.,-49.,395.,-31.,399.,-12.)],g.vein,.0,.811)
  v.curve([(391.,-10.),(381.,.0,360.,6.,354.,18.),
           (356.,11.,372.,1.,383.,-11.)],g.vein,.0,.761)
  v.curve([(96.,-93.),(141.,-138.-15.*a,220.,-150.-18.*a,283.,-114.+5.*b),
          (230.,-134.-14.*a,171.,-129.-18.*a,129.,-103.-5.*a),
          (111.,-93.,103.,-90.,96.,-93.)],g.light,.0,.883)
def small(v,g,a=.0,b=.0):
 p=broad(a,b)
 v.path(p,g.face)
 v.curve([(.0,.0),(114.,-53.,367.,-36.,460.,.0),
          (235.,-37.,87.,-12.,.0,.0)],g.vein,.0,.695)
 v.curve([(176.,-30.),(151.,-60.,136.,-62.,110.,-75.),
          (148.,-68.,162.,-61.,188.,-31.)],g.vein,0.,.755)
 v.curve([(232.,-29.),(213.,14.,160.,33.,140.,37.),
         (170.,29.,206.,5.,219.,-30.)],g.vein,0.,.755)

def blade(v,z,k,a,h,g,mood=None,ripple=.0,sway=.0):
 with v.at(*xy(z),k,a,k*h):
  if mood is None:small(v,g,ripple,sway)
  else:
   ornament(v,g,ripple,sway)
   with v.at(225.,-24.-2.8*sway,.943,-a*.781,1.035):
    expression(v,g,*mood)
 return z+460.*k*turn(a)
def bud(v,orig,position,k,a,h,g,mood=None,ripple=.0,sway=.0,bend=13.):
 if k<.001:return position
 stalk(v,orig,position+turn(a)*7.12*k,g.face,14.3*k,7.9*k,bend)
 return blade(v,position,k,a,h,g,mood,ripple,sway)
