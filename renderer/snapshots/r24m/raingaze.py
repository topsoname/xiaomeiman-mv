"""Three-quarter reverse from the laugh. All positions are in the source
portrait's own coordinates. Eyelashes, pupils, highlights and brows each
have their own timing. Fringe and cheek never pull the eyelid ink.
"""
from paper import S,lerp,shape,sin,cos,pi,mix,R
from acting_curves import Curve as K
import acting_eyes as ae
import motion_eyes as me
from dataclasses import dataclass
from acting_ink import INK,TOOTH,fill,oval
SKIN=0xfffbefdf
@dataclass
class Lane:
 top:tuple
 bottom:tuple
 rest:tuple
 merry:tuple
 sad:tuple
 pupil:tuple
 glints:tuple
 weight:float

FAR=Lane((256.,646.,231.,610.,284.,563.,345.,618.),
 (265.,656.,278.,668.,314.,647.,340.,646.),
 (240.,628.,278.,647.,305.,635.,339.,620.),
 (236.,632.,255.,598.,310.,596.,342.,616.),
 (246.,642.,274.,661.,314.,649.,338.,638.),
 (293.5,624.5,31.3,43.8,-32.),
 ((280.9,608.4,10.3,8.7,-17.),(274.7,621.3,3.1,3.1,0.),(308.,626.2,5.1,4.8,0.),(303.2,644.1,12.,8.6,-14.)),15.65,
)
NEAR=Lane((585.5,580.,620.,532.,469.,506.,438.,580.),
 (584.,590.,556.,601.,510.,606.,470.,616.),
 (604.,562.,584.,597.,497.,591.,455.,577.),
 (607.,563.,581.,524.,490.,541.,452.,580.),
 (596.,586.,568.,608.,497.,607.,458.,595.),
 (505.,568.,42.,51.5,-27.),
 ((489.,550.3,13.5,10.9,-14.),(478.,565.,4.9,4.45,0.),(524.4,570.8,7.3,6.3,0.),(513.3,592.1,17.8,10.2,-13.)),19.9,
)
def tween(a,b,t):return tuple(lerp(u,v,t)for u,v in zip(a,b))
def paths(e,close,up,down,k):
 end=tween(tween(e.rest,e.merry,up),e.sad,down)
 return tween(e.top,end,lerp(close,1.,k*.62)),tween(e.bottom,end,lerp(close**1.24,1.,k*.84))
def eye(c,e,close=0.,up=0.,down=0.,k=0.,dx=0.,dy=0.,size=1.):
 sign=1. if e is FAR else -1.
 q,b=paths(e,close,up,down,k)
 c.save()
 if close<.956:
  r=tuple(a if j%2==0 else a-1.3*S(close,.956,.31) for j,a in enumerate(q))
  p=shape(r[:2],r[2:],b[6:],b[4:6]+b[2:4]+b[:2],())
  c.clipPath(p,True)
  x,y,rx,ry,theta=e.pupil
  dx*=rx/42.
  dy=(dy-3.7*close)*ry/51.5
  oval(c,x+dx,y+dy,rx*size,ry*size,theta,INK)
  for a,l,w,h,r in e.glints:
   z=size*S(close,.752,.33)
   if z>.001:oval(c,a+dx*.84,l+dy*.91,w*z,h*z,r,TOOTH)
 c.restore()
 if close<.956:
  w=S(close,.974,.536)*e.weight*.235
  z=lambda u:ae.cubic(b,u)
  for j in range(3 if e is FAR else 2):
   u=.062+.111*j
   x,y=z(u)
   fill(c,INK,(x,y),(x-sign*.77*w,y-.10*w,x-2.04*w*sign,y+1.9*w),(x-.88*w*sign,y+.37*w,*z(u+.13)))
  fill(c,INK,z(.052),
       (z(.36)[0],z(.36)[1]-.693*w,z(.67)[0],z(.67)[1]-.68*w,*z(1.)),
       (z(.67)[0],z(.67)[1]+.46*w,z(.36)[0],z(.36)[1]+.75*w,*z(.052)))
 me._ribbon(c,q,e.weight,3,1.,close)
 fan=S(close,.54,.04)
 if fan and e is NEAR:
  def loc(u,k):
   x,y,nx,ny=me._point(q,u)
   return x+nx*k*e.weight,y+ny*k*e.weight
  for j in range(4):
   u=(.741,.788,.845,.911)[j]
   x,y=loc(u,.365)
   a,b,nx,ny=me._point(e.top,u)
   a+=nx*.365*e.weight
   b+=ny*.365*e.weight
   tx,ty=((438.,520.),(426.,537.),(416.,548.),(424.,575.))[j]
   vx,vy=(tx-a)*fan,(ty-b)*fan
   dx,dy=vy,-vx
   loft=(.134,.117,.093,.061)[j]
   start=loc(u-.057*fan,.286)
   end=loc(u+.062*fan,.224)
   fill(c,INK,start,(x+vx*.28+dx*loft,y+vy*.28+dy*loft,x+vx*.68+dx*loft,y+vy*.68+dy*loft,x+vx,y+vy),
        (x+vx*.64+dx*(loft+.077),y+vy*.64+dy*(loft+.077),x+vx*.14+dx*.18,y+vy*.14+dy*.18,*end))

@dataclass(frozen=True)
class Face:
 close:float=0.
 joy:float=0.
 ache:float=0.
 squeeze:float=0.
 dx:float=0.
 dy:float=0.
 size:float=1.
 brow:float=0.
 tilt:float=0.
 smile:float=.71
 width:float=1.
 breath:float=0.
 def look(self):return self.close,self.joy,self.ache,self.squeeze,self.dx*.94,self.dy*.766,1.+(self.size-1.)*.236

base=Face()
def lips(c,f):
 a=f.breath
 k=f.smile
 c.save()
 c.translate(438.,760.5-3.3*k)
 c.rotate(-12.3)
 w=42.7*f.width
 h=10.8*k
 join=S(a,.012,.071)
 top=h-.242*48.*a
 d=top+3.42+35.*a
 g=.131*w*(1.-join)-.92*join
 for sign in (-1.,1.):
  c.save()
  c.scale(sign,1)
  pinch=(d-top)*.464*(1.-join)
  fill(c,INK,(g,top+pinch),
   (.361*w,top+.23*pinch,.814*w,.239*top,w,-.61),
   (w-.38,.54*d,.548*w,d,g,d-pinch))
  c.restore()
 # Only the tapered ink line parts. No painted colour on the lip.
 c.restore()

def drawbrows(c,f):
 h=f.brow
 z=f.tilt
 # action concentrated at the inner end, drawn independently of the hair
 def point(x,y,far):
  p=(x-237.)/34. if far else (485.-x)/90.
  return x+(z*.079 if far else -z*.11),y-h-z*p
 for far,set0 in enumerate((
    ((378.,472.),(414.,451.,488.,450.,549.,466.),(489.,462.,421.,457.,378.,472.)),
    ((197.,559.),(215.,531.,238.,511.,275.,496.),(260.,508.,227.,526.,197.,559.)))):
  coords=[tuple(e for x,y in zip(s[::2],s[1::2])for e in point(x,y,far))for s in set0]
  fill(c,INK,*coords)

SK=0xfffbefe0
def newbangs(c,wind):
 a,b,d=wind
 fill(c,INK,
   (197.,377.),(255.,339.),(280.,323.),(297.,320.),(327.,395.),(348.,415.),(378.,437.),
   (366.,338.),(386.,311.),(426.,376.),(474.,412.),(530.,437.),(587.,482.),(631.,516.),
   (645.,558.),(646.,580.),(545.,564.),(404.,580.),(280.,643.),(178.,633.),
   (177.,577.),(198.,545.),(193.,498.),(192.,450.),(190.,416.))
 fill(c,SK,
   (195.,505.8),(194.,474.,202.9,438.1,217.9,407.),
   (205.,478.,219.5+a*.63,546.,265.+a,591.-a*.62),
   (219.4+.55*a,556.2-.42*a,208.,449.,256.7,366.4),
   (248.,391.,246.4,412.,249.,431.),
   (251.,392.,264.,355.,271.,342.),
   (248.,442.,267.+b*.44,542.,351.+b,587.-.6*b),
   (332.+.88*b,575.-.59*b,308.+.37*b,548.,292.,506.),
   (308.,529.,328.,542.,357.,551.),
   (293.,520.,277.1,447.,283.6,379.),
   (289.,470.,333.+.49*b,551.,402.+b,578.-b*.83),
   (367.+b*.66,559.-.52*b,334.,521.,312.,464.),
   (341.,516.,394.,557.,431.5,568.),
   (387.,548.,368.,487.,361.,433.),
   (376.,470.,404.,518.,433.,534.),
   (395.,496.,377.,417.,383.,347.4),
   (400.,395.,438.+d*.5,468.,504.+d,512.-d*.67),
   (455.+d*.59,470.,431.,419.,423.,363.),
   (461.,431.,517.+.52*d,489.,576.+d,515.-d*.56),
   (529.+.64*d,484.,493.,436.,471.,391.),
   (517.,444.,579.,490.,611.,505.),
   (630.,524.,649.,560.,649.6,585.),(642.,607.),
   (611.,599.),(575.,613.),(505.,622.),(437.,634.),(391.,631.),(354.,644.),
   (325.,665.),(280.,679.),(262.,677.),
   (246.,643.,220.,608.,200.,561.),
   (212.,581.,219.,585.,227.,590.),
   (206.,567.,196.,539.,195.,505.8))
 fill(c,INK,(251.,367.),(244.,448.,254.,518.,303.,553.),
   (255.,500.,246.,429.,263.,352.))

# The cut stays inside the last smile. On the next held vowel she
# squeezes both eyes shut. The drop escapes as the pressure lifts.
CLOSE=K(199.06,1.,199.137,1.,199.19,.774,199.291,.062,199.349,0.,
        200.207,0.,200.274,.178,200.355,1.,200.481,1.,
        200.543,.821,200.673,.148,200.784,0.)
MERRY=K(199.03,.72,199.102,.691,199.303,.216,199.663,.056,
        199.964,0.,200.275,.011,200.493,.036,200.813,.35,201.151,.385,201.723,.489)
HOLD=K(199.083,.04,199.27,.275,199.59,.684,199.813,.576,200.174,.783,
       200.368,.507,200.526,.373,200.877,.418,201.09,.311,201.7,.083)
TIGHT=K(199.089,.043,199.26,.123,199.391,.052,199.613,.194,199.876,.096,
        200.171,.206,200.365,.378,200.456,.328,200.726,.068,
        201.123,.12,201.709,.085)
# Eye darts settle before she lowers or raises her chin.
LOOK_X=K(199.052,-7.,199.453,-7.,199.542,-11.65,199.636,-11.15,
         199.888,-11.15,199.968,-9.71,200.327,-9.71,
         200.584,-7.05,200.751,-7.05,200.848,-3.21,201.274,-3.21,201.592,-3.72)
LOOK_Y=K(199.07,5.9,199.453,5.9,199.542,10.32,199.636,9.49,
         199.888,9.49,199.968,8.2,200.208,8.2,200.448,3.9,
         200.694,6.56,200.751,6.56,200.854,2.16,201.679,2.16)
SIZE=K(199.075,1.,199.54,1.037,199.856,1.011,200.27,1.063,
       200.685,1.037,201.129,1.066,201.742,1.018)
BROW=K(199.053,3.3,199.201,5.24,199.312,7.49,199.62,4.6,199.99,4.15,
       200.235,2.74,200.421,-2.84,200.55,-.24,200.891,5.33,201.414,3.91)
TILT=K(199.064,2.6,199.204,4.23,199.492,9.5,199.68,12.4,199.865,11.4,
       200.114,14.47,200.382,11.9,200.591,7.43,200.836,10.69,
       201.233,7.24,201.695,5.53)
SMILING=K(199.01,.94,199.143,.771,199.325,.433,199.493,.203,199.654,-.125,
        199.851,-.018,200.03,.194,200.253,.237,200.423,.097,200.558,.373,
        200.891,.887,201.161,1.132,201.541,1.046,201.78,.92)
WIDTH=K(199.03,.967,199.191,.94,199.41,.713,199.67,.853,
        199.99,.939,200.353,.853,200.655,.964,201.156,1.149,201.742,1.103)
BREATH=K(199.05,.038,199.19,.017,199.321,.089,199.51,.055,
         199.69,.086,199.823,.062,200.039,.118,200.224,.082,
         200.316,.025,200.384,.009,200.503,.045,
         200.719,0.,201.61,0.)

def base_act(t):
 return Face(CLOSE(t),MERRY(t),HOLD(t),TIGHT(t),LOOK_X(t),LOOK_Y(t),SIZE(t),
             BROW(t),TILT(t),SMILING(t),WIDTH(t),BREATH(t))
def act(t):
 f=base_act(t)
 if t<=200.896:return f
 # The last look folds into the closed expression after the splash.
 from dataclasses import replace
 u=S(t,200.94,201.124)
 return replace(f,close=lerp(f.close,1.,u),joy=lerp(f.joy,.704,u),ache=f.ache*(1.-u),
  dy=f.dy+6.12*S(t,200.896,201.035),tilt=f.tilt-1.39*u)
def read(t):
 return act(t-.009),act(t)
def tint(c,t,f):
 # The third hatch ends inside the cheek, clear of the tear's track.
 # Slightly narrower strokes at the bottom of the breath.
 flush=.74+.26*S(f.smile,-.125,.94)-.09*S(f.ache,.65,.81)
 def hatch(x,y,r,g,d):
  oval(c,x,y,r*flush,g*(.86+.14*flush),d,mix(0xfff99f76,R,flush))
 fill(c,SKIN,(492.,679.),(522.,631.),(585.,622.),(577.,651.),(552.,680.))
 fill(c,SKIN,(280.,719.),(278.,706.),(291.,681.),(333.,672.),(331.,696.),(311.,718.))
 for i in range(3):
  hatch(507.9+i*18.8,658.-i*4.11,1.82,23.2-i*.57,37.-1.2*i)
  hatch(289.75+i*14.62,697.-i*3.63,1.52,15.1+i*.39,24.+1.17*i)
def clean(c,t,wind):
 f,g=read(t)
 newbangs(c,wind)
 drawbrows(c,g)
 fill(c,SKIN,(380.,730.),(488.,720.),(499.,780.),(399.,795.),(381.,786.))
 tint(c,t,g)
 eye(c,FAR,*f.look())
 eye(c,NEAR,*g.look())
 lips(c,g)
