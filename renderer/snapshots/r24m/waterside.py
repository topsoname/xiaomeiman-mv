"""Sea breeze at the bench. The two ends of the girl's scarf are
inextensible centre lines. Paint them, then the sleeve. The cat has
a separate, shorter tie and a fixed shoulder under the knot."""
from paper import *
from dataclasses import dataclass
from motion import _ease, _Rig
from stagebody import matte
import backpleat
from acting_curves import Curve as K

@dataclass(frozen=True)
class Wind:
 crest:float=1.58
 power:float=.272
 fall:float=.135
 warp:float=.133
 delay:float=.49
 lag:float=.19
 light:float=.069
 width:float=.974
 hair:float=.905
 breath:float=1.061
 head:float=.891
 fly:float=.642
 cue:tuple=(.851,.764,.169,4.3,4.31,1.34)

PIER=Wind()

@lru_cache(16)
def template(j,d):
 # Re-sample two cubic strokes as evenly spaced segments.
 t=np.linspace(0.,1.,1025)
 if j:
  p0=555.+563j;p1=677.+588j;p2=695.+481j;p3=760.+1j*(538.)
  width=[(0.,15.5),(.33,16.),(.53,14.4),(.752,12.63),(.956,5.1),(1.,.42)]
 else:
  p0=555.+551j;p1=671.+593j;p2=689.+421j;p3=802.+1j*(457.)
  width=[(0.,18.),(.24,16.5),(.56,14.7),(.788,12.19),(.937,6.1),(1.,.38)]
 s=1.-t
 m=p0*s**3+p1*3.*t*s*s+p2*3.*t*t*s+p3*t**3
 l=np.r_[0.,np.cumsum(np.abs(np.diff(m)))]
 f=np.linspace(0.,1.,85)
 g=np.interp(f*l[-1],l,m)
 y=K(*np.array(width).ravel())
 r=np.array([y(a) for a in f])*d.width
 return f,g[0],np.diff(g),r

def gust(w,d):
 # Slow lift, then the weight of the cloth brings the tip back down.
 q=(w-d.crest)
 def e(z):return np.exp(-z*z)
 return -e(q/(.517-.12*np.tanh(q*4.)))+d.fall*e((q-.613)/.285)-.347*e((q-1.748)/.419)+.175*e((q-2.299)/.49)
def turnrate(x,u,j,d):
 t=u-j*d.lag
 p=gust(t-d.delay*(x-.6),d)
 env=1.+.626*np.exp(-((t-d.crest-.205)/.78)**2)
 w=(t-.617*x+.134*j)
 q=x**1.08
 a=(.719*np.sin(w*6.02+1.1)+.346*np.cos(8.95*w+1.21))
 b=d.warp*np.sin(4.83*t-5.76*x-.414*j+1.344)
 return _ease(.162,.552,x)*(d.power*p*(.462+1.39*q)*(1.-.307*j)+env*(d.light*a*(.33+.738*q)+b*q**1.778))
def pennon(u,j,d):
 f,base,segment,width=template(j,d)
 a=turnrate((f[:-1]+f[1:])*.5,u,j,d)
 ds=segment*np.exp(1j*a)
 g=np.r_[base,base+np.cumsum(ds)]
 h=np.gradient(g)
 n=1j*h/np.maximum(.01,abs(h))
 p=g+n*width
 q=g-n*width
 return g,p,q
def XY(z):return float(z.real),float(z.imag)
def ink(v,u,d,j):
 g,p,q=pennon(u,j,d)
 # The fill and its stroke share one edge, including at the sharp tip.
 path=sk.Path()
 path.moveTo(*XY(p[0]))
 for z in p[1:]:path.lineTo(*XY(z))
 for z in q[::-1]:path.lineTo(*XY(z))
 path.close()
 v.path(path,backpleat.RIBBON)
 v.path(path,backpleat.INK,3.67)

breathe=K(.0,-.13,.35,-.12,.76,.27,1.374,1.,1.729,.91,2.484,.14,3.17,-.24,3.741,.11,4.13,.16,4.6,-.09,5.,-.13)
look=K(.23,-.14,.79,.11,1.613,.98,1.857,1.,2.313,.642,2.97,-.12,3.39,-.04,3.942,.182,4.694,.087)
def air(u):
 def e(x):return np.exp(-x*x)
 return -e((u-1.207)/(.637-.124*np.tanh((u-1.207)*3.6)))+.248*e((u-1.978)/.326)-.316*e((u-3.022)/.548)+.154*e((u-3.75)/.41)
def push(f,t,a,z,x,n=5):
 # Partition travel time, not the hair into chunks; the same gust
 # reaches the nape after the upper lock.
 k=np.clip(z*(n-1.),0.,n-1.)
 for i in range(n):
  amount=a*np.maximum(.0,1.-abs(k-i))
  f.pose(lambda u,i=i:t(u,i/(n-1.)),x*amount,amount)
def clothmat(v,img):
 p=shape((810.81,719.48),(827.,704.),(868.,697.),(926.,699.),(921.,814.),
  (854.,814.),(826.,766.),(819.2,753.1),(811.1,739.4),(810.04,734.6),(810.81,719.48),())
 with v.at():
  v.clipshape(p,True)
  v.c.drawImage(img,.0,.0)
 # Anchor a short stroke on the right side of the collar.
 v.curve([(808.36,719.15),(810.62,725.42,808.97,728.6,808.47,735.71),
  (811.38,740.22,814.58,744.72,818.71,756.58)],backpleat.INK,3.84)
@lru_cache(1)
def bare():
 return matte(backpleat.sea_collars(0),clothmat)
def fluff(u,j,d):
 # Centre of rotation is on the knot, behind the right edge.
 L,A,dt,dip,high,flare=d.cue
 root=808.+728j
 if not j:
  w=[(807.,723.),(832.,719.,848.,699.+high,869.,708.+high*.67),(882.,713.,889.,715.+high*.5,896.,711.+high*.5),
   (882.,724.,879.,742.-flare,855.,736.-flare),(837.,736.-flare*.42,818.,731.,806.,728.),()]
 else:
  w=[(806.,725.),(830.,735.,839.,731.+dip,861.,749.+dip*.9),(873.,757.,880.,765.,885.,783.),
     (865.,769.+dip*.6,860.,786.+dip*.83,843.,772.+dip*.91),(831.,759.+dip*.4,814.,739.,807.,735.),()]
 k=u-dt*j
 def turn(x,y):
  z=complex(x,y)-root
  q=min(1.,abs(z)/86.)
  b=k-.331*q
  a=(A if j else L)*((.191+.073*j)*float(air(b-.325))+.062*sin(b*5.143+2.11)+.043*sin(6.78*b-.78)+.096*q*cos(b*6.42+.73))
  a*=S(q,.19,1.045)
  return XY(root+z*complex(cos(a),sin(a)))
 out=[tuple(v for i in range(0,len(p),2) for v in turn(p[i],p[i+1])) for p in w]
 for i in (1,3):
  a,b=out[i],out[i+1]
  c=complex(*a[4:])
  l=c-complex(*a[2:4]);r=complex(*b[:2])-c
  h=l/abs(l)+r/abs(r)
  out[i]=a[:2]+XY(c-h/abs(h)*abs(l))+a[4:]
  out[i+1]=XY(c+h/abs(h)*abs(r))+b[2:]
 return out
def tie(v,u,d):
 for j in (1,0):
  w=fluff(u,j,d)
  v.curve(w,backpleat.RIBBON)
  v.curve(w,backpleat.INK,3.35)

def lace(r,d):
 f=r.patch((57,0,961,805),11)
 f.edge_y=f.edge
 x,y=f.x,f.y
 # The flowers, ear and jaw turn together. The roots of the collar lift
 # but the lower edge of the shirt and the resting palm hardly move.
 h=_ease(744.,301.,y)*_ease(749.,627.,x-.643*np.maximum(0.,556.-y))
 tilt=_ease(397.,295.,y)*_ease(894.,595.,x-.18*(344.-y))*radians(2.24)*d.head
 f.pose(breathe,.99*h*d.breath,-7.8*h*d.breath)
 f.pose(look,-(y-346.)*tilt,(x-424.)*tilt)
 f=r.patch((470,18,983,442),7)
 x,y=f.x,f.y
 k=_ease(501.,883.,x)
 hair=_ease(392.,308.,y)+_ease(628.,691.,x)*(_ease(437.,342.,y)-_ease(392.,308.,y))
 strand=_ease(308.,129.,y)
 q=(.44+.56*k)*(.74+.26*strand)*hair*_ease(507.,751.,x)
 stagger=np.clip(.83*k+.312*(1.-strand)-.095,0.,1.)
 # free locks, light at the roots and travelling farther near the tips
 f.wave(.565,-3.07*k+1.23*strand,1.96*q*d.hair,7.52*q*d.hair)
 f.wave(1.054,2.43-2.68*k+.62*strand,.822*q*d.hair,3.28*q*d.hair)
 f.wave(1.818,-.68-5.3*k-2.1*strand,.29*q*d.hair,1.84*q*d.hair)
 push(f,lambda u,z:air(u-.46*z+.026),53.*q*d.hair,stagger,-.167+.225*strand)
 # The small arc of hair above the head.
 f=r.patch((307,0,675,161),5)
 f.edge_y=f.edge
 x,y=f.x,f.y
 tuft=_ease(94.,26.,y)*_ease(382.,503.,x)*_ease(636.,533.,x)
 f.wave(.68,-1.25,3.8*tuft*d.fly,1.93*tuft*d.fly)
 f.pose(lambda u:-air(u-.047),9.4*tuft*d.fly,1.72*tuft*d.fly)

@lru_cache(2)
def body(d):
 return _Rig('together',bind=lambda r:lace(r,d))

def pose(v,u,d=PIER):
 with v.at(1.61*breathe(u),-4.11*breathe(u)*d.breath):
  for j in (0,1):ink(v,u,d,j)
 tie(v,u,d)
 rig=body(d)
 rig.render(v.c,u,bare(),1024.,1536.,sk.Paint(AntiAlias=True),sampler('best'),False)
