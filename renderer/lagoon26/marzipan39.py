"""Turn the three free fingertips toward the hollow of the palm.
Thumb and index, cloud deformation and frame time remain the same."""
from paper import *
import wx_hand, sugargrip as hand,gesture
from indicate import turn,xy
from dataclasses import dataclass
from contextvars import ContextVar
@dataclass(frozen=True)
class Grip:
 steps:tuple=(9.,-11.,-15.)
 spread:tuple=(0.,0.,1.)
 curl:tuple=(-.76,-1.7,-2.9)
 reach:float=.61
 glow:float=.68
 band:float=.68
 inner:float=1.
 soft:float=.73
 cast:float=.55
 hold:float=.95
 tip:float=1.
 fan:float=.0
 dim:float=.0
 nail:int=0
 cut:float=0.
 dots:float=0.
 def copy(self,**kw):
  from dataclasses import replace
  return replace(self,**kw)
k=Grip()
def digit(F,i=2):
 # Tilt the curled ends in successively shorter arcs, as seen from
 # the index side. The last root is also the palm silhouette.
 p,r=wx_hand.digit(F,i)
 after=(S(F.t,.244+.074*i,.486+.068*i)-S(F.t,.597+.052*i,.976+.082*i))
 press=S(F.t,.729+.048*i,1.047+.043*i)
 let=S(F.t,1.295+.028*i,1.602+.031*i)
 m=(after*.71+press-.893*let)
 d=k.hold*(k.curl[i]+m*2.65)
 gap=k.hold*k.spread[i]
 y=k.hold*k.steps[i]
 rot=r*turn(d)
 anchor=complex(40.,-112.)if i!=2 else complex(76.,-108.)
 q=p+(r-rot)*anchor+complex(gap,y)
 return q+(-2.7-6.38j)*m*k.reach,rot
def folded(v,F,i):
 z,r=digit(F,i)
 theta=degrees(atan2(r.imag,r.real))
 with v.at(*xy(z),abs(r),theta):
  # Smooth over the nail: only a sliver of the underside can be seen.
  # Keep a straighter metacarpal side and a more rounded cushion below.
  d=k.inner
  e=k.tip
  u=k.soft
  m=(-2.,-3.,-7.)[i]+(k.tip-1.)*25.
  l=[(22,-162),(-12,-102,-35+6*d,-57,-45+4*d,-17),
       (-51+7*d,3,-53+7*d,21,-36+3*d,34),
       (-24,44,-1,62+m,18,65+m),
       (37+u,68+m,51+1*d,56+m,52-u*5.,38+m),
       (53-u*5.,20+m,38-u*3.,6,32,-10)]
  side=[(32,-10),(44,-41,65,-66,76,-108)]
  field=l+side[1:]+[(29,-161)]
  sun=S(v.t*60.,2211.5,2221.5)
  deep=mix(0xffc5c9dc,0xffffce96,sun)
  color=mix(C,mix(X,deep,k.cast),min(.62,k.band*(.18+.281*i)))
  hand.skin(v,field,C,0)
  with v.at():
   v.clipshape(shape(*field,()))
   if k.band:
    # Fade into the palm, avoiding seams across the proximal phalanges.
    p=sk.Paint(AntiAlias=True)
    p.setShader(sk.GradientShader.MakeLinear([(3.,-86.),(-8.,55.)],[C,mix(C,color,.94),color],[0.,.82,1.]))
    v.c.drawPath(shape(*field,()),p)
   f=mix(color,mix(0xfff7c999,deep,k.cast*.61),k.glow*(.46+.129*i))
   brush=sk.Paint(AntiAlias=True)
   brush.setShader(sk.GradientShader.MakeLinear([(8.,-78.),(-5.,38.)],[C,mix(C,f,.87),f],[0.,.674,1.]))
   v.c.drawPath(shape((1.,-106.),(-23,-53,-40,-18,-32+3*d,13),
       (-26,37,-3,50+m,16,51+m),(31,52+m,44,43+m,55,20+m),
       (61,60+m,33,82+m,9,71+m),(-61,47,-79,13,-30,-77),()),brush)
  # The crease narrows as it turns around the knuckle. Keep it
  # subordinate to the edges where one finger hides the next.
  if i==0:
   hand.line(v,[(-13,-82),(-24,-59,-37+6*d,-46,-45+4*d,-17)]+l[2:],6.4)
  else:
   a,b,c0,d0,e,f=l[2]
   t=.51 if i==2 else .41
   a0,b0=l[1][-2:]
   ka,kb=lerp(a0,a,t),lerp(b0,b,t)
   ca,cb=lerp(a,c0,t),lerp(b,d0,t)
   ea,eb=lerp(c0,e,t),lerp(d0,f,t)
   c1,c2=lerp(ka,ca,t),lerp(kb,cb,t)
   c3,c4=lerp(ca,ea,t),lerp(cb,eb,t)
   hand.line(v,[(lerp(c1,c3,t),lerp(c2,c4,t)),(c3,c4,ea,eb,e,f)]+l[3:],6.15)
  if i<2:hand.line(v,side,6.26)
  else:
   # The exposed side of the little finger is the rest of the web.
   # Feather the nib from palm to tip without a second round cap.
   a,b=complex(32.,-10.),complex(44.,-41.)
   c,h=complex(65.,-66.),complex(76.,-108.)
   n0=(b-a)*1j/abs(b-a)
   n1=(h-c)*1j/abs(h-c)
   near=3.077;far=3.55/.815
   hand.shade(v,[xy(a-near*n0),(*xy(b-near*n0),*xy(c-far*n1),*xy(h-far*n1)),xy(h+far*n1),
      (*xy(c+far*n1),*xy(b+near*n0),*xy(a+near*n0))])
  hand.shade(v,[(6.+11*u,10.-9*u),(16+4*u,-7,25,-10,34,-13),(30,-9,20+3*u,-6,6.+11*u,10.-9*u)],mix(N,color,.173+.23*u))
  if k.nail and (i==0 or k.nail>1):
   hand.shade(v,[(-27,19),(-20,30,-14,31,-5,38),(-17,34,-24,30,-27,19)],mix(N,color,.328))

def fore(v,F):
 if not 2161.1<v.t*60.<2245.95:return previous(v,F)
 left,right,I,T=hand.wrist(F)
 rim=right+T[2:9]
 x0=np.array(T[8][-2:]);x1=np.array(T[-1][-2:])
 d2=hand.norm(F.j[2]-F.j[1]);d1=hand.norm(F.j[1]-F.j[0])
 rim.append(hand.cubic(x0-64*d2,x1+73*d1,x1))
 # Share a tangent between the last finger and the inside of the palm.
 # This is also the visible edge of the aperture above the cloud.
 p,r=digit(F)
 joint=np.array(xy(p+r*complex(76.,-108.)))
 tangent=hand.norm(np.array(xy(r*complex(11.,-42.))))
 c1=x1-60.*d1;c2=joint+77.*tangent
 web=[hand.cubic(c1,c2,joint)]
 support=[hand.cubic(joint-42.*tangent,hand.vec2(-51.,-163.),hand.vec2(-94.,-168.)),
          (-136,-215,-157,-246,-161,-283)]
 outside=rim+web+support+[tuple(I[0]),(-82,-429,-61,-420,69,-524),(180,-613,210,-619,372,-988)]
 hand.skin(v,outside,C,0)
 hand.line(v,rim,7.1)
 for i in (2,1,0):folded(v,F,i)
 hand.line(v,[tuple(x1)]+web,7.1)
 hand.line(v,left,7.1)
 hand.shade(v,[(252,-538),(204,-507,178,-462),(191,-478,245,-520,252,-538)])
 centre=(x1+3.*c1+3.*c2+joint)/8.
 with v.at(*(centre+(-12.,-17.))):
  hand.shade(v,[(-29.,7.),(-12.,-6.,4.,-12.,26.,-10.),
    (11.,-9.,-4.,-3.,-29.,7.)])
 y=hand.norm(F.j[3]-F.j[2]);n=hand.perp(y);a=F.j[2]
 hand.shade(v,[tuple(a-21*n),hand.cubic(a-n*17-y*8,a+n*7-y*11,a+n*16),
       hand.cubic(a+n*8-y*4,a-n*15-y*4,a-21*n)])

def install():
 if getattr(hand,'_hush39',False):return
 global previous
 previous=hand.fore
 hand.fore=fore
 hand._hush39=True
