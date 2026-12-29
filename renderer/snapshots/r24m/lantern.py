"""Follow the black cat's glance. The dial, red glass and sun occupy
the same area of the sky. Only the glass outlives its housing."""
from paper import *
from graphics import cloud,trail
from moonwake import blend
from indicate import xy,turn
import windward,tidewatch,thunderhead as th
from tidewatch import CENTER,watch,seed

START=23.056
END_GLASS=27.199
Z=1.066
TOP=1370.+142.j
def hinge(t):
 u=t-23.65
 a=-2.73*exp(-.77*max(.0,u))*cos(4.23*u-.54)-.76
 z=TOP+Z*143j*turn(a)
 return z,a
def towards(t):
 return S(t,23.082,23.935)
def away(t):
 return S(t,26.156,27.071)
def sign(t):
 d=towards(t)
 g=away(t)
 p,a=hinge(t)
 h=th.solar(t)
 u=t-26.602
 z=lerp(lerp(CENTER,p,d),complex(h[0],h[1]),g)
 r=lerp(lerp(404.,85.*Z,d),278.*(1.+.027*sin(4.*u)),g)
 return z,r,a
def sun(t):
 z,r,a=sign(t)
 return z.real,z.imag,r,13.*(t-26.602)

def visor(v,y):
 with v.at(.0,y):
  v.curve([(-94.,-19.),(-83.,-134.,74.,-144.,94.,-19.),
          (50.,-84.,-49.,-88.,-94.,-19.),()],N)
  v.curve([(-88.,-48.),(-46.,-124.,45.,-124.,88.,-48.)],C,3.3)
def dark(v,y):
 v.dot(0.,y,98.,N)
 v.dot(0.,y,93.,D)
 v.dot(0.,y,85.,0xff334975)
 v.arc(.0,y,76.,53.,63.,N,4.5,.32)
 v.arc(.0,y,79.,101.,16.,C,3.,.16)
 v.arc(.0,y,83.,1.,178.,J,3.75,.77)
 v.arc(0.,y,65.,202.,48.,C,5.,.32)
 v.dot(*pt(0.,y,65.,262.),3.3,C,.32)
 visor(v,y-12.)
def cable(v,t,x,y):
 # Bar and connector meet at the hinge at all times.
 level=lerp(-149.,83.,S(t,23.307,23.987))
 with v.at(x,level):
  v.curve([(-2011.,-291.),(-1440.,-131.,-624.,42.,0.,.0),
       (273.,-17.,499.,-109.,918.,-191.)],N,6.9)
  v.line(0.,.0,.0,y+8.-level,N,21.)
  v.line(-4.,9.,-4.,y-12.-level,L,3.)
  v.sq(0.,-3.,75.,21.,N,8.)
  for i in (-1,1):v.sq(i*22.,-2.,6.,16.,C,2.)
 with v.at(x,y):
  v.sq(0.,.0,56.,35.,N,5.)
  v.sq(0.,.0,44.,9.,L,2.)
def case(v,k):
 d=207.*k
 span=258.+2.*d
 # The bottom edge uncovers the unlit lenses as it travels.
 v.sq(0.,d,259.,span,N,72.)
 with v.at():
  v.clip(-113.,-114.,226.,span-31.,60.)
  for j in (2,1):dark(v,207.*j)
 for j in (-1.,1.):
  for i in (0.,207.,414.):
   f=S(2*d,i-56.,i+16.)
   if f>0.:v.sq(j*(127.+6.*f),i,12.,72.*f,N,4.)
  for a in (1.,-1.):
   v.dot(91.*j,d+(d+89.)*a,5.4,C)
   v.dot(91.*j,d+(d+89.)*a,2.4,N)
 v.sq(0.,d,241.,span-18.,C,63.,1.,4.92)
 v.dot(0.,0.,98.,N)
 v.dot(0.,0.,93.,mix(R,N,.28))
 visor(v,-12.)
def corona(v,t):
 a=(.16+.84*pulse(t,1))*(1.-S(t,26.081,26.621))*S(t,23.751,24.232)
 if a<=.01:return
 for s in (-1,1):
  with v.at(.0,.0,s,.0,1.):
   for i in range(3):
    angle=(i-1)*21.
    rr=153.+10.*a
    v.line(*pt(.0,.0,rr,angle),*pt(.0,.0,rr+42.*(1. if i==1 else .78)*a,angle),R,7.8*a,a)
def fixture(v,t,z,a):
 k=S(t,23.402,24.177)
 if k<.0001 or t>26.642:return
 g=S(t,23.487,23.761)*(1.-S(t,26.203,26.588))
 h=S(t,26.133,26.791)
 scale=1.-.621*h
 alpha=1.-S(t,26.315,26.633)
 k*=1.-.514*h
 anchor=z-Z*scale*143j*turn(a)
 if g>0.:blend(v,g,cable,t,*xy(anchor))
 with v.at(*xy(z),Z*scale,a):blend(v,alpha,case,k)
def lamp(v,t):
 z,r,a=sign(t)
 g=S(t,23.386,23.876)
 fixture(v,t,z,a)
 if t>=26.608:return
 if g<1.:
  with v.at(*xy(z),r/404.):
   v.c.translate(-1401.,-466.)
   watch(v,t)
   seed(v,t)
   if g>.0:v.dot(1401.,466.,404.*g,R)
 else:
  with v.at(*xy(z),Z,a):
   ll=(1.-S(t,26.186,26.608))*S(t,23.876,24.121)
   pulse_t=.21+.79*pulse(t,1)
   v.dot(.0,.0,r/Z,mix(R,N,.17*ll*(1.-pulse_t)))
   v.arc(.0,.0,76.,53.,63.,N,4.5,.14*ll)
   v.arc(.0,.0,79.,101.,16.,C,3.,.45*ll)
   v.arc(.0,.0,65.,202.,48.,C,7.6,(.74+.25*pulse_t)*ll)
   v.dot(*pt(.0,.0,65.,262.),4.52,C,(.74+.25*pulse_t)*ll)
   corona(v,t)

def lettering(v,t):
 # Let the last syllable hold while the first pulse draws out its arc.
 lifted=-28.*S(t,26.341,26.674)
 with v.at(.0,lifted):
  v.sing('signal',493.,327.,106.,N,'m650',1.175,0,4,how='rise',lead=.176,amplitude=.569)
  v.sing('signal',369.,541.,190.,R_ON_SKY,'m900',1.074,4,6,how='bloom',amplitude=.683,lead=.172)
  v.sing('signal',796.,546.,138.,N,'m800',1.108,6,how='rise',lead=.172,amplitude=.58)
  p=S(t,24.427,26.21)
  if p>0.:
   trail(v,[(177.,708.),(311.,724.,370.,663.,563.,690.),(702.,709.,782.,707.,1011.,684.)],N,4.7,p)

def walk_up(v,t):
 if t>24.156:return
 d=S(t,23.206,24.167)
 with v.at(-92.*d,439.*d):
  v.box(-3.,936.,2076.,150.,C)
  v.line(-4.,936.,2147.,936.,N,3.)
  v.box(-3.,945.,2076.,150.,N)
  tidewatch.cat(v,t)
def shorelight(v,t):
 d=S(t,23.111,23.926)
 e=S(t,26.155,26.857)
 u=t-23.655
 v.all(mix(C,L,d*(1.-e)))
 p=S(t,26.17,27.1)
 ell=t-26.602
 ink=mix(C,L,S(t,26.187,26.931))
 cloud(v,lerp(1865.+475.*(1.-d)-27.*u,2006.-46.*ell,p),182.-60.*p,405.-48.*p,ink)
 cloud(v,lerp(-56.-351.*(1.-d)+19.*u,130.-54.*ell,p),232.-144.*p,327.+166.*p,ink)
 if t>23.3 and e<1.:
  rise=137.+213.*(1.-S(t,23.319,24.203))+286.*S(t,26.107,26.918)
  with v.at(0.,rise):windward.houses(v,.519+u*.057)
def view(v,t):
 shorelight(v,t)
 if t<23.57:blend(v,1.-S(t,23.086,23.567),tidewatch.letters,t)
 lamp(v,t)
 walk_up(v,t)
 if 23.681<t<26.691:blend(v,1.-S(t,26.341,26.674),lettering,t)
 if t>=26.608:
  u=t-26.602
  import weather
  weather.sunlight(v,t)
  weather.swell(v,u)
  p=S(t,26.578,27.114)
  with v.at(1620.-74.*u+381.*(1.-p),800.+146.*(1.-p),1.,.0,628./505.):
   cloud(v,0.,0.,505.,L,None,S(p,.0,.646))
  v.sing('sun',450,394,99,N,'m600',1.26,0,5,how='bloom')
