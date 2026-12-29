"""The white kitten stops at a blue rail to answer the shutter.
The day portrait and the film gate are drawn in the same square."""
from hankie import *
from graphics import cloud
from nestline import unit
from dataclasses import dataclass
T0=85.194
SNAP=87.299-T0
RAIL=833.

# She has heard something behind the lens. The eyes turn before the
# nose and the breeze only catches the ribbon after she settles.
X=K(-.27,486.,.163,485.,.434,501.,.716,524.,1.091,523.,1.531,541.,1.928,536.,2.246,538.)
Y=K(-.237,588.,.113,545.,.422,508.,.608,492.,.842,516.,
    1.071,516.,1.296,496.,1.557,502.,1.742,515.,2.014,492.,2.275,496.)
YAW=K(-.24,-16.,.206,-13.,.417,-14.31,.72,3.5,.939,4.2,1.39,-3.5,1.88,-6.,2.182,-3.7)
PITCH=K(-.177,-15.,.13,-9.,.361,-16.,.555,-8.,.877,3.66,1.229,-2.,1.581,.0,1.776,3.13,2.059,-1.,2.339,1.)
BANK=K(-.27,12.,.172,7.2,.45,10.5,.739,1.31,1.021,-4.86,1.407,-16.1,1.711,-13.,2.096,-19.6,2.524,-17.)
EYES=K(-.071,-.81,.365,-.78,.503,.71,.729,.54,.813,.42,1.092,-.068,1.286,-.09,2.161,.14)
LEVEL=K(-.228,-.52,.188,-.59,.433,-1.,.525,.21,.862,.13,1.313,-.17,2.169,-.06)
VOICE=K(-.06,.0,.338,.0,.526,.144,.749,.0,.873,.0,1.116,.419,1.37,.327,1.65,.061,1.739,.098,1.975,.859,2.27,.767)

def pose(u):
 a=1.-breath(u,.61,.698,.796)
 b=1.-S(u,1.634,1.856)
 k=breath(u,.086,.32,.579)
 c=breath(u,.573,.802,1.033)
 d=S(u,.915,1.364)
 f=breath(u,1.587,1.95,2.19)
 return Look(YAW(u),PITCH(u),BANK(u),a,min(a,b),complex(EYES(u),LEVEL(u)),VOICE(u),
        5.*k-4.8*c-3.66*f,-2.21*k+3.92*c-1.55*d+6.6*f,
        .72+.28*d,.458*d+.352*f,.38*sin(u*3.2)+.54*f,.67*sin(5.*u))
def ribbon(u,z,g,color=R):
 ang=.41*g.roll-3.43-6.*S(u,.762,.124)
 knot=z+complex(142.+.216*g.yaw,166.)*turn(.32*g.roll)
 return Cloth(knot,ang,.439*sin(4.41*u),.53*sin(4.18*u+.983),.54*sin(4.86*u-1.617),
    .54*sin(4.81*u-1.11),.91,.894,color)
def torso(v,u,z):
 x,y=xy(z)
 p=shape((x-106.,y+56.),(x-110.,y+171.,277.,668.,271.,862.),
    (735.,861.),(724.,725.,x+111.,y+163.,x+99.,y+49.),())
 ink(v,p)
def bolster(v):
 # Parallel highlighted plane and front of the painted handrail.
 v.box(-139.,RAIL-14.,1241.,62.,N)
 v.box(-139.,RAIL-10.,1241.,9.,0xff415b87)
 v.line(-131.,RAIL,1143.,RAIL,C,2.67)
 v.box(-139.,RAIL+47.,1241.,279.,N)
def fingertips(v,side,p):
 # In paw coordinates, the front three toes wrap around the viewer's edge.
 x=500.+side*111.
 with v.at(x,RAIL+4.*p+side*1.3,-side*(1.+.043*p),side*1.95+.72,1.-.037*p):
  # The last point of the outside contour is tucked above both edges
  # of the rail. No straight seam across the soft part of the paw.
  top=((-86.,-43.),(-55.,-91.,17.,-105.,60.,-71.))
  sidewall=((102.,-38.,95.,28.,56.,40.),
     (44.,47.,25.,49.,7.,47.),
     (-42.,49.,-70.,24.,-71.,-22.))
  pad=shape(*top,*sidewall,(-72.,-32.,-78.,-37.,-86.,-43.),())
  v.path(pad,FUR)
  v.path(shape(top[-1][-2:],*sidewall),INK,8.59)
  v.curve([(-67.,-22.),(-68.,-34.,-78.,-41.,-86.,-43.),
     (-80.,-40.,-75.,-31.,-75.,-22.),(-67.,-22.)],INK)
  v.curve([(-86.,-43.),(-55.,-91.,17.,-110.,63.,-74.),
           (58.,-67.),(15.,-101.,-55.,-87.,-86.,-43.)],INK)
  v.curve([(6.,48.),(9.,32.,9.,17.,1.,5.),
     (14.,16.,18.,33.,15.,47.),()],INK)
  v.curve([(52.,41.),(58.,28.,57.,14.,47.,1.),
     (62.,11.,66.,26.,61.,42.),()],INK)
def kitten(v,u,rail=True):
 g=pose(u)
 z=complex(X(u),Y(u))
 c=ribbon(u,z,g)
 flag(v,221.+888.j,.62*sin(u*3.255),.46*sin(u*3.679-.767),.511*cos(u*2.171),.811)
 torso(v,u,z)
 tails(v,c)
 collar(v,c,z)
 knot(v,c)
 with v.at(*xy(z)):Head(g).show(v)
 if rail:
  bolster(v)
  for s in (-1,1):
   pressure=.94*breath(u,.512+s*.044,.846+s*.04,1.386)+.61*breath(u,1.56,1.81+s*.054,2.03)
   fingertips(v,s,pressure)
