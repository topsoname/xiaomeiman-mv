"""A glance at the kitten before she shuts her eyes. The lid travels
over the iris. The iris turns below the lash and never into the fringe."""
from paper import *
from indicate import turn,xy,stamp
from acting_curves import Curve as K
import cv2
from dataclasses import dataclass
from math import atan2
INK=0xff162747
FLESH=0xfffceedd
PEARL=0xfffff8ef
GLASS=0xff172944
AXES=((468.3,600.2,-22.13,1.026,1.),(686.1,514.8,-22.13,.982,.989))
@dataclass(frozen=True)
class Look:
 open:float=.859
 radius:float=35.4
 x:float=-18.8
 y:float=21.
 breadth:float=1.
 rise:float=0.
 wing:float=1.
POSE=Look()
def clean():
 # Separate two brows, upper lids, folds and hair on the reference plate.
 # Only the two lids and their folds are replaced. Everything else is
 # held above the new drawings as a foreground ink matte.
 from softportrait import headbase
 tile=np.asarray(headbase())[387:665,353:790].copy()
 B,G,R,A=np.moveaxis(tile,-1,0)
 crow=(G<87)&(A>148)
 _,idx,stats,m=cv2.connectedComponentsWithStats(crow.astype('uint8'),8)
 ids=[]
 for i,(x,y,w,h,n)in enumerate(stats):
  if 105<n<2200 and w>58 and 389<x+353<639 and 455<y+387<582:ids.append(i)
 assert len(ids)==4,stats[ids]
 lid=np.isin(idx,ids).astype('uint8')
 ext=cv2.dilate(lid,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
 inkDark=(G<202)&(R<180)&(A>164)
 front=cv2.dilate(((inkDark)&(ext==0)).astype('uint8'),np.ones((3,3),np.uint8))>0
 paint=np.zeros_like(tile)
 # Keep the original wash between the lashes and the hair. The new crease
 # must not leave a ghost of the old eyelid in the open drawing.
 p=cv2.GaussianBlur((ext*1.).astype('float32'),(7,7),.685)
 paint[:]=[219,236,252,255]
 paint=np.uint8(np.rint(p[:,:,None]*paint))
 above=np.zeros_like(tile)
 alpha=np.clip((235.-G.astype(float))/(235.-36.),0.,1.)*front
 alpha*=A/255.*(B.astype(float)>R.astype(float)-77.)
 yy,xx=np.indices(alpha.shape)
 keep=np.zeros_like(alpha)
 for x,y,ang,a,b in AXES:
  z=(353.+xx-x+1.j*(387.+yy-y))*turn(-ang)
  r=np.hypot(z.real/105.,(z.imag+25.)/91.)
  keep=np.maximum(keep,np.clip((.96-r)/.18,0.,1.))
 alpha*=keep
 above=np.uint8(np.rint(alpha[:,:,None]*np.array([71,39,22,255.])))
 def imageof(a):return sk.Image.fromarray(a,sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
 return imageof(paint),imageof(above)
plates_=lru_cache(1)(clean)
def unit(z):return z/max(abs(z),1.e-8)
def anchor(a,b,c,d,t):
 u=1.-t
 return a*(u**3)+b*(3*u*u*t)+c*(3*u*t*t)+d*t**3
def tri(v,a,b,c,col=INK):
 v.curve([xy(a),stamp(lerp(a,b,.43),lerp(b,c,.23),c),
           stamp(lerp(b,c,.73),lerp(a,b,.24),a),()],col)
def eye(v,s,o,sight=0.,g=POSE):
 # Positive x here extends outward on both sides.
 # Endpoint slopes match the margins of the eye from the shut cel.
 z0=complex(-59.+o,-3.5+14.5*o)
 z1=complex(-39.+o,5.-82.*o)
 z2=complex(21.+13.*o,15.-88.*o)
 z3=complex(51.+3.*o,-11.+14.*o)
 # Fold and lash are displaced to different heights on the sphere.
 def rule(x):return anchor(z0,z1,z2,z3,x)
 def derivative(x):return unit((z1-z0)*(1.-x)**2+2.*(z2-z1)*x*(1.-x)+(z3-z2)*(x**2))
 def width(x):return (15.-2.07*o)*max(0.,sin(x*pi))**.586*(.752+.466*x)
 def boundary(x,h=.5):return rule(x)+1j*derivative(x)*width(x)*h
 # Inner rim of the upper lid, with a soft lower arc attached to the same ends.
 skin=shape(xy(z0),stamp(z1,z2,z3),
         stamp(lerp(z2,28.+27.j,o),lerp(z1,-37.+21.j,o),z0),())
 if o>.001:
  v.path(skin,PEARL)
  with v.at():
   v.clipshape(skin)
   # Match the direction of the lower light on the camera portrait.
   c=s*(g.x-6.06*sight)-1.56
   y=-19.35+g.y-6.37*sight+6.4*(1.-o)
   w=g.radius
   with v.at(c,y,w,0.,w*(.95-.082*(1.-o))):
    v.oval(0.,0.,1.882,2.,GLASS)
    shine=S(o,.18,.63)
    v.oval(-.352*s,-.495,.513,.482*max(.16,shine),PEARL)
    v.oval(.476*s,-.069,.316,.359*max(.16,shine),PEARL)
    v.dot(-.481*s,.137,.072,PEARL)
    v.oval(.118*s,.468,.698,.367,0xfffceedd)
  alpha=S(o,.18,.75)
  z=lambda u:anchor(z0,lerp(z1,-37.+21.j,o),lerp(z2,28.+27.j,o),z3,u)
  a=z(.115);b=z(.62);d=z(.79)
  v.curve([xy(a),stamp(z(.264)-.78j,z(.562)+1.117j,d),
           stamp(z(.466)+3.1j,z(.266)+1.12j,a)],INK,.0,alpha)
  for k in (.826,.88):
   p=z(k)-.17j
   v.curve([xy(p),stamp(p+3.,p+4.+1.j,p+5.+3.j),
           stamp(p+3.66+2.31j,p+1.+2.j,p)],INK,0.,alpha*.921)
 # A continuous navy arc, then four individual tapered lashes on the
 # moving edge. A lash near the nose is shorter than an outer lash.
 samples=[i/44. for i in range(45)]
 top=[xy(boundary(x,-.518)) for x in samples]
 under=[xy(boundary(x,.564)) for x in samples[::-1]]
 v.curve(top+under+[()],INK)
 for i,(x,n,b) in enumerate(((.245,10.1,.051),(.407,12.4,.054),
           (.573,14.5,.063),(.725,16.3,.064),(.846,18.28,.061),(.939,20.1,.051))):
  u=S(o,.0,.749)
  p=lerp(x,.378+.493*i/5.,u)
  edge=.383-.756*u
  gap=b*(1.-.323*u)
  a=boundary(p-gap,edge*.448)
  r=boundary(min(.993,p+gap),edge*.736)
  ang=lerp(60.-8.77*i,-67.+9.7*i,u)
  w=boundary(p,edge)
  tend=turn(ang)*(n-(1.36 if i<3 else .41)*u)*g.wing
  end=w+tend
  h=unit(derivative(p))
  bow=h
  v.curve([xy(a),stamp(a+tend*.38,end-.365*tend-4.57*bow,end),
           stamp(end-.28*tend-2.8*bow,r+.137*tend-.73*h,r),()],INK)
 # Soft taper at each corner.
 v.curve([xy(boundary(.159,.24)),stamp(z0+8.-7.j,z0+6.-4.j,z0-6.+3.j*o),
          stamp(z0+5.+1.5j,z0+13.+(5.-16.*o)*1j,boundary(.159,.24))],INK)
 a=boundary(.832,-.397)
 b=boundary(.961,.39)
 p=z3+complex(2.3,-11.3)
 v.curve([xy(a),stamp(a+8.+2.j,p-4.+7.j,p),
           stamp(p-2.+6.j,p-4.+10.j,b),()],INK)
 # The upper fold is lighter and never closes the outer corner.
 A=boundary(.049,-.38)-(14.66+5.*o)*1.j
 B=boundary(.233,-.55)-(13.+23.1*o)*1.j
 Z=boundary(.811,-.45)-17.4j
 D=boundary(.632,-.58)-(5.43+11.44*o)*1j
 v.curve([xy(A),stamp(B-1.7j,D-1.8j,Z),stamp(D+1.76j,B+1.92j,A),()],INK)
LEVEL=K(204.169,0.,204.241,.139,204.352,.827,204.492,1.,
        204.83,.966,205.196,.92,205.709,.91,206.101,.794,
        206.343,.748,206.532,.394,206.69,0.)
def draw(v,t,g=POSE,override=None):
 paint,hair=plates_()
 v.c.drawImage(paint,353.,387.)
 for j,(x,y,a,sx,sy) in enumerate(AXES):
  s=2*j-1
  o=g.open*(LEVEL(t+.0043*s)if override is None else override)
  with v.at(x,y,sx*s*g.breadth,a,sy):
   eye(v,s,o,(.266*S(t,204.697,204.947)+.734*S(t,205.007,205.63)),g)
 v.c.drawImage(hair,353.,387.)
