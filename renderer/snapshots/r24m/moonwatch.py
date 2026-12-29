"""Separate cel levels for the moon watcher. The fringe and scarf travel
in the sea air. The chin and the cat have two independent pivots."""
from paper import *
from acting_curves import Curve as K
import skycat as cat
from acting_body import hinge,ramp
BLUE=0xff152544
SKIN=0xfffdeddb
EDGE=0xfffcf5e5
ZERO=127.861

def wind(r):
 r.hair((590,12,1319,591),643,1173,29,.074,lambda x,y:ramp(575,460,y))
 r.cloth((699,553,1364,1010),846,1284,38.,
      lambda x:818-.256*(x-1016),.22,lambda x,y:ramp(751,847,x+.192*(y-731.)))
 # The two ends of the much smaller cat ribbon flare up separately.
 r.cloth((145,448,347,607),305,213,9.5,lambda x:519-.397*(x-257),.34,
     lambda x,y:ramp(282,227,x)*ramp(453,504,y)*ramp(584,535,y))
 f=r.patch((31,364,294,693),6)
 w=ramp(258,205,f.x)*ramp(699,599,f.y)
 track=K(127.55,-.38,128.04,.19,128.49,-.27,128.734,-.86,129.022,.33,
          129.219,.89,129.495,-.12,129.74,.24,130.19,-.45,130.74,.43,131.221,.19)
 w*=1.-ramp(432,522,f.y)*ramp(176,224,f.x)*ramp(605,546,f.y)
 hinge(f,233,640,w,11.,track)
 f.pose(lambda t:sin(t*5.18),-3.61*w,w*3.4)

def erase(v,path):
 v.c.drawPath(path,sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kClear))
def line(v,p,c=BLUE):
 v.curve(p+[()],c)

@lru_cache(None)
def head():
 # The small gap under the chin runs between the two profiles.
 return shape((372,-30),(390,280),(425.,290),(426.,408),(461,458),(499,508),
         (562,516),(651,519),(660,532),(725,532),(927,558),(1314,543),(1337,-30),())
tilt=K(-.4,-1.17,.13,-.49,.71,.91,1.109,.83,1.564,3.68,1.851,3.27,2.176,3.71,2.479,1.9,2.976,-.95,3.29,-.42)
blink=K(-.4,1.,.317,1.,.449,.0,.487,.0,.631,1.,2.214,1.,2.305,0.,2.352,0.,2.512,1.)
interest=K(-.279,.36,.365,.44,.671,.78,1.135,.84,1.29,1.,1.961,1.,2.141,.6,2.291,.15,2.481,.04,2.824,0,3.31,.094)
def lashes(v,t):
 u=blink(t)
 q=interest(t)
 # Leave the crossing bang and the brow. Restore only the socket.
 line(v,[(486.8,254.),(488.,242.,490.,215.,494.,207.),(510.3,205.2),(516.7,209.),(516.8,215.4,528.2,214.,535.,223.5),
         (537.1,234.1,539.4,238.2,541.,246.),(548.5,259.,554.,264.,557.4,267.3),(556.,281.,524.,296.),
         (483.,295.),(482.,264.)],SKIN)
 line(v,[(510.4,201.2),(510.4,209.,512.8,212.8,515.8,216.1),
          (513.6,211.6,513.95,206.6,514.4,202.)])
 def lerpPt(a,b):return np.array(a)*u+np.array(b)*(1.-u)
 # The eyelids meet on one shallow arc. The outer lashes shorten in profile.
 P=lerpPt([(501,232),(513,226),(526,245),(538,268)],
          [(490,286),(496,293),(523,289),(539,277)])
 Q=lerpPt([(499,225),(520,218),(535,247),(541,266)],
          [(490,281),(503,288),(526,282),(538,273)])
 X,Y,Z,W=P
 A,B,H,I=Q
 lid=[tuple(X),tuple(np.r_[Y,Z,W])]
 if u>.025:
  with v.at():
   v.clipshape(shape(*(lid+[(519.,289.,493.,286.),()])))
   v.curve([tuple(X),tuple(np.r_[Y,Z,W]),(512.,290.,493.,286.),()],C)
   with v.at(502.4+q*1.35,263.-9.*q,1,23.8):
    v.oval(0,0,14.65,68.2,BLUE)
    v.oval(-.6,-7.5,5.26,10.4,EDGE)
    v.oval(1.2,12.3,4.35*S(u,.24,.71),7.1*S(u,.24,.71),0xfff4a15d)
    k=event(t,1.56,.78)
    if k>0:v.star(-2.,2.,8*k,C,1,t*6.,.76)
  line(v,[(489.,287.4),(494.,283.,500.,284.,506.,285.6),
        (501.,286.,492.,290.,489.,288.7)])
 line(v,lid+[tuple(I),tuple(np.r_[H,B,A])])
 left=np.array([[-8,-15],[-14,-3],[-9,4]],float)
 anchor=.42*X+.33*A+.25*Y+(1.53,0.)
 for i,delta in enumerate(left):
  tip=anchor+(1.13-.35*(1-u))*delta+(-4,1)
  mid=lerpPt(anchor+(-8.,-2.+i*3),anchor+(-7.,2.3))
  line(v,[tuple(anchor+(3,-4+i)),(*mid,*tip),(*tuple(mid+(-1,3.3)),*tuple(anchor+(2,4)))])
 def endpt(x,y):return tuple(W+np.array((x,y))*(.61+.39*u))
 line(v,[endpt(-4.,-4.),(*endpt(1.,-7.),*endpt(5.9,1.6),*endpt(12.4,2.2)),
    (*endpt(7.,3.5),*endpt(2.,2.7),*endpt(.4,1.7)),
    (*endpt(-4.,3.5),*endpt(-12.,8.)),
    (*endpt(-3.6,1.4),*endpt(-4.,-4.))])
 if u>.12:
  tip=.51*I+.26*H+.23*W
  k=S(u,.12,.82)
  line(v,[tuple(tip+(-4.,-3.*k)),(*tuple(tip+(3*k,-2*k)),*tuple(tip+(10*k,4.*k))),
       (*tuple(tip+(3.*k,1*k)),*tuple(tip+(-3.5,0)))])
 with v.at(0,5.6*(1-u)):
  line(v,[(504,220),(513,211,527,229,535,238),
    (521,224,512,217,504,221.8)])

def original(canvas,absolute):
 t=absolute-ZERO
 v=Paper(canvas,absolute)
 erase(v,cat.mask())
 erase(v,head())
 # Underlying neck continues behind the head level. Its anchors on
 # the collar are fixed while the top follows the turn of the chin.
 rad=radians(tilt(t))
 x0=531.+41*sin(rad);x1=644.+28*sin(rad)
 v.curve([(x0,464),(x1-12,476),(641,504),(640,515,647,536,647,540),
        (544,529,524,528),(527,494)],SKIN)
 v.curve([(635,482),(639.,505.,641.,527.,648.,540.)],BLUE,4.46)
 with v.at(582,516,1,tilt(t)):
  v.c.translate(-582,-516)
  with v.at():
   v.clipshape(head())
   v.c.drawImage(imagefile('lunar'),0.,0.,sampler('best'))
  line(v,[(973.,256.),(1024,257,1041,247,1076,226),
      (1055,247,1024,267,1001,273)])
  lashes(v,t)
 # Tangency to the ink on the chin is carried to the fixed collar.
 ax=582.-57.*cos(rad)+57.*sin(rad)
 ay=516.-57.*sin(rad)-57.*cos(rad)
 erase(v,shape((500,ay+.65),(550,ay+.65),(550,527),(509,527),()))
 stalk=[(ax,ay),(ax+4.-23*sin(rad),ay+24.,529.1,513.,526.1,528.9)]
 v.curve(stalk+[(550.9,527.5),(550.9,ay-.85),(ax,ay-.48),()],SKIN)
 v.curve(stalk,BLUE,4.82)
 # The upper edge of the tied scarf passes behind the cheek.
 v.curve([(239.,486.),(269,486,295,470,308,472),(321,494),
          (291,486,275,501,242,489)],0xfffd5836)
 v.curve([(239.,486.),(256.,488.,287.,476.,306.,473.)],BLUE,3.9)
 from listen_turn import watch
 cat.show(v,watch(t))
