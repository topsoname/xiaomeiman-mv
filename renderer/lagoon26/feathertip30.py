"""An open hand in perspective. Use joint rotations to spread the four
fingers in time while keeping the exact index trajectory and the lengths
of the phalanges. The thumb adducts first and relaxes after the wrist."""
from paper import *
from functools import lru_cache
from dataclasses import dataclass
import offering as hand,handstar
import pollen
import touchspring30 as blossom
from handstar import INK,TONE,spin,taper,norm,perp,cubic
from floret30 import pulse
import lightcatch30
@dataclass(frozen=True)
class Performance:
 thumb:tuple=(-2.7,11.,-5.,4.,-7.,1.)
 spread:float=1.
 pad:float=.665
 roll:float=1.
 ripple:float=1.
 shade:float=.8
 edge:float=.715
 thumbtrail:float=.71
 point:float=.0
profiles={
 1:Performance(),
 2:Performance((-3.,16.,-16.,9.,-9.,2.2),.947,.85,1.621,.64,1.,1.),
 3:Performance((4.52,6.,-9.,12.,-14.,6.7),1.15,.93,1.46,1.361,.932,.744),
 4:Performance((-2.3,-4.,4.,13.,-6.,6.),.76,.61,.82,.83,.66,.91),
 5:Performance((.237,9.16,-12.7,9.,-8.3,-1.65),.64,.84,1.02,.16,.82,.77),
 6:Performance((-3.,18.,-12.26,5.,-11.,4.4),.25,.491,1.58,1.24,.711,.93),
 7:Performance((-1.,-3.71,1.1,5.,-3.53,.18),.79,.91,1.25,.91,.83,1.,.97),
 8:Performance((6.,-2.,5.,6.,1.7,3.),.97,.89,1.37,1.12,.79,1.,.94),
 9:Performance((-6.6,-1.,-4.9,3.,2.1,3.1),1.,.83,.88,1.12,.83,1.,.54),
 10:Performance((-2.76,-5.37,-2.1,7.41,1.7,2.66),.867,.862,.991,1.18,.832,.91,1.02),
 11:Performance((-3.,-8.,-6.27,2.38,-4.11,9.18),.62,.966,1.28,.832,.81,.76,1.09),
 12:Performance((.86,-9.31,1.42,9.844,-7.8,-2.977),1.05,.922,1.619,1.282,.818,.942,1.17),
}
prior=hand.grip
ink=hand.linework
outer=hand.outline
def amount(u):
 return S(u,.044,.492)*(1.-S(u,1.954,2.343))
def grip(u):
 s=amount(u);q=acting
 if s<.00001:return prior(u)
 e=hand.INDEX(u);c=hand.LITTLE(u);a=hand.FLEX(u)
 m=hand.OTHERS(u);n=hand.OTHERS(u-.052);r=hand.OTHERS(u-.082)
 body=np.array([hand.TILT(u),hand.ROLL(u),-7.+2*sin(3.8*u-.4),.969,
  -5.-6*e,-9.*e,15.-13*e+7*a,6.-18*e+9*a,
  0.,23.-12.*m+3*a,67.-39.*m,65.-46.*m,
  3.,27.-10.*n+3*c,82.-43.*n+6*c,86.-53.*n+9*c,
  9.,27.-9.*r+3*c,92.-34.*r+11*c,102.-46.*r+16*c,
  -39.,21.+8*c,-18.+7.*e,4.,-6.+5*e,-9.])
 # The palm responds to the touch. The index releases at 1.117 s,
 # then the middle, ring and little finger open in a soft cascade.
 for j in range(3):
  f=u-(.049,.104,.16)[j]*q.ripple
  pressure=pulse(f,.649,.991,1.321)
  openhand=pulse(f,1.039,1.365,1.903)
  gather=pulse(f,.202,.503,.896)
  delta=(pressure*4.37-openhand*5.14+gather*2.032)*q.roll
  rest=np.array([(-2.2,-1.6,-1.94,-.41),(-1.4,-.7,-4.3,1.4),(1.6,.87,-8.9,-3.4)][j])*q.spread
  body[8+4*j:12+4*j]+=s*(rest+delta*np.array([.18+.07*j,.337,.996,1.19]))
 thumbpress=pulse(u,.662,1.028,1.35)-.809*pulse(u,1.16,1.54,1.93)
 body[20:]+=s*(np.array(q.thumb)+q.thumbtrail*thumbpress*np.array([-1.6,.736,-2.3,-1.06,-4.2,1.4]))
 return hand.fingers(body)
def outline(p,s):
 if s<.00001:return outer(p)
 # Gently round the wrist, avoiding a sharp transition into the palm.
 high=np.array(p.digits[0][1][-1][-2:])
 low=np.array(p.digits[3][0][1][-2:])
 knuckle=np.array(p.digits[3][0][0])
 tangent=norm(knuckle-low);h=p.digits[3][0][1]
 knuckle+=2.5*tangent
 def web(i,f):
  a,b=p.F[i,:2]
  return a+f*(b-a)
 root=web(1,.31)
 z=norm(p.F[0,0]-p.F[0,1])
 x=p.hand((13.55,-10.62))+spin((1.207,-.72),p.c)*s
 y=p.hand((-13.45,11.82))+spin((-1.081,1.32),p.c)*s
 e=p.arm((20.71,-16.43));f=p.arm((-20.21,16.03))
 unit=spin((34.6,39.3),.5*(p.a+p.b))
 theta=spin((11.,11.),p.c*.512+p.b*.488)
 def lerp(a,b):return np.array(a)*(1.-s)+np.array(b)*s
 return shape(tuple(p.shoulder((349.,338.))),
    cubic(p.shoulder((276.,274.)),e+.6*unit,e),
    cubic(e-.6*unit,lerp(p.hand((26.,4.)),x+theta),x),
    cubic(lerp(p.hand((4.,-22.)),x-1.187*theta),high+z*22.,high),
    cubic(high-z*4.,root+(-3.,-6.),root),
    cubic(root+(0.,5.),web(2,.305)-(1.,6.),web(2,.305)),
    cubic(web(2,.305)+(2.,7.),web(3,.26)+(0.,-6.),web(3,.26)),
    tuple(low),cubic(2*low-h[2:4],knuckle-tangent*7.,knuckle),
    cubic(knuckle+8*tangent,lerp(p.hand((-28.,2.)),y-1.245*theta),y),
    cubic(lerp(y+spin((12.,11.),p.b),y+theta),f-.62*unit,f),
    cubic(f+.58*unit,p.shoulder((276.,335.)),p.shoulder((312.,385.))),())
def shade(v,p,path,s):
 # Warm occlusion behind the thumb and narrow cool shade where the
 # forearm disappears into the inside of the sleeve.
 with v.at():
  v.clipshape(path)
  a,b=p.thumb
  with v.at(-1.79,2.38):
   v.curve([a[2][-2:]]+a[3:]+b[1:4]+[tuple(p.T[1]+(1.9,-.7)),()],0xffe6855a,a=.349*s)
  edge=p.arm((-18.5,15.3));along=spin((24.,24.),p.b)
  v.curve([(280.,349.),cubic((249.,319.),edge+along,edge),
    cubic(edge-.77*along,p.hand((-11.,5.)),p.hand((-21.,7.))),
    (158.,222.),(263.,378.),()],0xfff6b177,a=.184*s)
  v.curve([(280.,269.),(292.,289.,286.8,315.,254.,363.),
    (320.,365.),(356.,320.),(302.,255.),()],0xffd17e56,a=.262*s)
  v.curve([(288.,270.),(294.,297.,287.,322.,254.,370.),
    (305.,365.),(356.,320.),(302.,255.),()],0xffc8755b,a=.162*s)
def glint(v,p,path,u,s):
 if s<=.0001:return
 # Keep the corner of the nail free of dark linework.
 with v.at():
  v.clipshape(path)
  j,k=p.digits[0]
  tip=p.tip();d=norm(tip-p.F[0,2]);r=perp(d)
  with v.at(*tip,1.,degrees(atan2(d[1],d[0]))):
   v.curve([(-21.,-6.),(-14.,-7.,-4.,-7.,0.,-.5),(-6.,-4.,-14.,-4.2,-21.,-6.),()],0xffffb849,a=.736*s)
   v.oval(-7.3,-2.97,6.,1.09,WH,a=.954*s)
def linework(v,p):
 u=v.t-169.39
 w=amount(u)
 if w<=.00001:return ink(v,p)
 t=acting
 path=outline(p,t.pad*w)
 for a,b in [*p.digits,p.thumb]:
  path=sk.Op(path,shape(*(a+b[1:]+[()])),sk.PathOp.kUnion_PathOp)
 v.path(path,TONE)
 shade(v,p,path,t.shade*w)
 glint(v,p,path,u,t.edge*pulse(u,.701,1.023,1.413))
 for i in (2,1,0):
  a,b=p.digits[i]
  start=np.array(a[0])+spin((.45,3.),p.c)
  end=np.array(a[1][-2:])
  tangent=np.array(a[1][2:4])
  taper(v,start+(end-start)*.32*w,tangent,end,1.13-.046*w)
  v.curve([a[1][-2:],a[2],a[3]],INK,2.27)
 a,b=p.thumb
 v.curve(a+b[1:]+[()],TONE)
 v.curve([a[2][-2:]]+a[3:]+b[1:4],INK,2.54)
 taper(v,np.array(a[1][2:4])+spin((3.,-2.3),p.c),a[1][2:4],a[2][-2:],1.22)
 taper(v,np.array(b[5][-2:])-(.4,.5),b[4][:2],b[3][-2:],1.27)
 v.path(path,INK,2.57)
 if w<.999:
  c,d=p.T[2:];h=norm(d-c);n=perp(h)
  taper(v,c+9.5*h-3.9*n,c+4*h+.2*n,c+5*h+3*n,.78*(1.-w))
 return path
def tryout(t):
 global acting
 acting=t
 hand.grip=grip;hand.linework=linework
 hand.knot.cache_clear();blossom.raw.cache_clear()
 lightcatch30.install()
def install():tryout(profiles[8])
