"""The drop of sunlight that the first leaf keeps on its tip.
On the opening guitar figure the drop is flicked up to twelve o'clock.
All animated positions, including the points used in the diagram,
are taken in projected view. Units are 1080p frame coordinates.
"""
from night import *
from acting_curves import axes,Curve as K
from functools import lru_cache
import glideleg as g
import handstar as hs

DIAL=960+536j
PIVOT=753+530j
TOUCH=147.3975
CUT=148.156
OUT=145.329
def camera(t):
 u=(t-OUT)/2.827
 f=S(t,145.018,147.71)
 return (1246.-114.*f,537.-78.*sin(pi*u)+32.*u,
         .671+.123*f,-4.+5.*sin((t-145.305)*2.03))
def onfilm(T,w):
 x,y,z,r=T
 a=radians(r)
 return x+1j*y+z*(cos(a)+1j*sin(a))*(w-PIVOT)
def finger(t):
 return onfilm(camera(t),complex(*hs.Stroke(t).fingertip()))

X,Y=axes(145.012,571.,562.,145.13,583.,528.,145.329,616.,342.,
         145.695,625.,155.,146.035,602.,111.,146.46,540.,141.,
         146.96,469.,145.,147.212,493.,165.,147.356,522.,198.,
         147.398,531.3,204.,147.436,538.8,201.,147.518,556.,159.,
         147.667,641.,113.,147.819,793.,99.,148.04,942.,79.,CUT,960.,77.)
SIZE=K(144.95,18.,145.21,28.,145.64,46.,146.184,54.,146.78,47.,
       147.26,50.,147.354,52.6,147.405,54.,147.56,68.,147.84,33.,148.11,21.,148.1875,32.,148.292,19.5,148.412,22.)
SPIN=K(144.86,-180.,145.329,-147.,145.97,-90.,146.68,-52.,147.279,-21.,
       147.386,-18.7,147.48,-16.,147.75,47.,CUT,90.)
SPRING=145.064
def perched(t):
 from moonbranch import sprig
 from indicate import turn as unit
 z=sprig(t,0)
 r=SIZE(t)*z.k
 return z.end-unit(SPIN(t)-90.)*max(0.,r*1.12-3.6),r
@lru_cache(1)
def takeoff():
 h=.0001
 a=perched(SPRING)[0]
 b=complex(X(OUT),Y(OUT))
 ab=OUT-SPRING
 m=(perched(SPRING+h)[0]-perched(SPRING-h)[0])*(.5*ab/h)
 n=complex(X(OUT+h)-X(OUT-h),Y(OUT+h)-Y(OUT-h))*(.5*ab/h)
 return a,b,m,n
def lamp(t):
 # The golden surface expands as it nears the glass. The small
 # squash at contact preserves the projected area.
 q=1-.069*event(t,147.351,.098)+.114*event(t,147.45,.182)
 r=SIZE(t)
 if t<=SPRING:z,r=perched(t)
 elif t<OUT:
  a,b,m,n=takeoff()
  u=res(t,SPRING,OUT)
  z=lerp(a,b,sc(u))+u*(1.-u)*((1.-u)*m-u*n)
 else:z=complex(X(t),Y(t))
 return z.real,z.imag,r/q,SPIN(t),1.12*q*q
def gold(v,S0=None):
 t=v.t
 x,y,r,z,h=lamp(t) if S0 is None else S0
 v.star(x,y,r,P,1,z,h)
 v.star(x,y,r*.331,C,1,z,h)

def cel(v):
 obj=sk.PictureRecorder()
 c=obj.beginRecording(rect4(-276.,-310.,2154.,1692.))
 g.figure(Paper(c,v.t,1.))
 return obj.finishRecordingAsPicture()
def actor(v,T=None):
 x,y,z,r=T or camera(v.t)
 o=cel(v)
 with v.at(x,y,z,r):
  v.c.translate(-PIVOT.real,-PIVOT.imag)
  # Backlight on the hair and just enough reflected sky on the soles.
  lamp=sk.Paint(AntiAlias=True,ColorFilter=sk.ColorFilters.Blend(L,sk.BlendMode.kSrcIn))
  with v.at(-3.,-3.):
   v.c.drawPicture(o,None,lamp)
  v.c.drawPicture(o)

def lyrics(v,alpha=1.):
 v.sing('dwhisper',281,457,165,C,'m900',1.16,0,2,how='drift',r=-8,a=alpha)
 v.sing('dwhisper',349,673,139,[C,P,P],'m800',1.09,2,how='drift',r=-5,a=alpha)

def lit(v,T=None,power=1.,flood=(0.,0.)):
 from starlight import lamp as illuminator
 x,y,z,r=T or camera(v.t)
 light=complex(*lamp(v.t)[:2])
 source=PIVOT+(light-complex(x,y))*complex(cos(radians(r)),-sin(radians(r)))/z
 join=event(v.t,147.236,.403)
 with v.at(x,y,z,r):
  v.c.translate(-PIVOT.real,-PIVOT.imag)
  illuminator().draw(v,(source.real,source.imag),join,power,flood)

def disc(t):
 # The upper shoe deliberately crosses behind the circular rim.
 # Keep the second heel, the hand and the hair clear of that rim.
 x,y,_,_=camera(t)
 f=S(t,145.021,147.688)
 a=sin(pi*res(t,OUT,CUT))
 return x-7.+23.*f-39.*a,y-25.7+1.9*f+74.92*a,429.6+45.56*f+21.55*a
def calendar(t):
 t=min(t,150.625)
 u=t-OUT
 if u<0:return u*.078
 a=1.74
 z=max(0.,u-a)
 b=150.625-OUT-a
 return min(u,a)+z-.5*z*z/b
def holes(x,y,rect,b=100.):
 a,c,e,f=rect
 return S(max(max(a-x,x-e),max(c-y,y-f)),0.,b)
def field(v):
 t=min(150.625,v.t);u=t-OUT
 slow=calendar(t);drop=S(t,147.612,148.227)
 # The quicker ribbons are closer. Fade density before crossing the type.
 rng=rseed(29)
 for j in range(126):
  x=(rng.uniform(0.,2290.)+(20.5+151.*slow)*(.73+rng.random()))%2290.-160.
  y=rng.uniform(-12.,1100.)+drop*48.
  w=sin((1.577+slow)*rng.uniform(1.31,3.36)+j*23)
  r=rng.uniform(1,4)
  clear=S(hypot(x-960.,y-536.),519.,596.)
  for d0,u0,rad in [(618.,174.,81.),(687.,504.,114.),(618.,820.,73.)]:
   clear*=S(hypot(abs(x-960.)-d0,y-u0),rad,rad+84.)
  a=lerp(holes(x,y,(102,319,563,782)),clear,drop)
  a*=.625+.315*w
  d=hypot(x-X(t),y-Y(t))
  a*=S(d,117.,197.)
  if j%7==0:v.star(x,y,9+6*w,P if j%3==0 else C,a,12*sin(.31*slow+j),1.28)
  else:v.dot(x,y,r,C,a)
 if drop<1.:
  cloud(v,334+245*u,1254+219.*drop,1119,MN)
  cloud(v,1570+255*u,-21-223.*drop,919,MN)
  rng=rseed(739)
  for j in range(22):
   z=rng.uniform(.21,.95)
   x=(rng.uniform(0,2800)+u*1250*z)%2790-407.
   y=rng.uniform(46.,1080.)+92.*sin(x*.0026+j)
   a=holes(x,y,(-141,226,660,801),145.)*(1.-drop)
   a*=S(hypot(x+72-X(t),y-Y(t)),113.,281.)
   if a>0.:v.line(x,y,x+z*153.,y+z*21.,SB,1.17+2.54*z,a*z*.52)

def picture(v,hide=1.,T=None,body=True):
 x,y,r=disc(min(CUT,v.t))
 v.dot(x,y,r,U)
 v.dot(x,y,r+21,L,.43,2.)
 if body:lit(v,T,power=.955)
 if hide>0.:lyrics(v,hide)
@lru_cache(2)
def release_point(offset):
 return finger(TOUCH+offset)
def sparks(v):
 # Two reflections trail the fingertip. Let the hand read against
 # clear sky while the large star accelerates to twelve o'clock.
 t=v.t-TOUCH
 if not .009<t<.398:return
 for dt,span,r,h,w,bend,spin,c in (
    (.009,.329,13.25,-38.,-116.,93.,27.,P),
    (.082,.316,9.8,-92.,-92.,22.,-18.,C)):
  p=(t-dt)/span
  if 0.<p<1.:
   d=p*(2.-p)
   z=release_point(dt)+complex(w*d+bend*p*p,h*d-9.*p+14.*p*p)
   shape=S(p,.012,.243)*(1.-S(p,.243,1.))
   v.star(z.real,z.imag,r*shape,c,1.,-11.+spin*d,1.203)
def tail(v):
 t=v.t
 if TOUCH+.09<t<CUT+.085:
  trail=[lamp(t-.146+i*.146/16) for i in range(17)]
  u=S(t,147.51,147.774)*(1.-S(t,148.088,148.242))
  v.poly([(q[0],q[1]) for q in trail],P,2.7,.72*u)
  v.poly([(q[0]+4,q[1]-13.+7*j/16.) for j,q in enumerate(trail[4:])],C,1.7,.6*u)

IRIS=K(147.637,908.,147.727,817.,147.818,573.,147.927,302.,
       148.009,159.,148.076,127.,148.172,127.,148.318,.0)
def centre(t):
 x,y,r=disc(min(CUT,t))
 d=S(t,147.614,148.11)
 return (lerp(x,960.,d),lerp(y,536.,d),lerp(r+21.,459.,d))
def nod(t,mag=1.18):
 x,y,z,r=camera(t)
 f=S(t,147.647,148.082)
 gap=complex(446.,468.)-PIVOT
 tilt=-6.+6.15*event(t,147.81,.49)
 aim=DIAL-gap*(mag*complex(cos(radians(tilt)),sin(radians(tilt))))
 return lerp(x,aim.real,f),lerp(y,aim.imag,f),lerp(z,mag,f),lerp(r,tilt,f)
def narrow(v,mag=1.11,k=0):
 t=v.t
 sparks(v)
 if t<147.503:gold(v)
 if t>=147.617:
  from moonpendant import SIX,paint
  if t<SIX:paint(v,t)
 else:
  cx,cy,size=centre(t)
  with v.at():
   v.disc(cx,cy,IRIS(t))
   v.dot(cx,cy,size-21.,U)
   v.dot(cx,cy,size,L,.43,2.)
   lit(v,nod(t,mag),.955)
 a=1.-S(t,147.624,147.89)
 if a>0.:lyrics(v,a)
 tail(v)
 if t>=147.503:gold(v)
