"""The film opens and closes through the same eight curved blades.
At the beginning light blossoms into a lens. At the end the stop gives the
real flower to the girl. The registration drum is distinct from the cage."""
from paper import *
import firstroll as lens,focusdial as old,foils29 as iris
from relay import tint,ray,pool
import softstop26 as cues
from indicate import keys
import numpy as np
from dataclasses import dataclass
@dataclass(frozen=True)
class Stock:
 start:float=1.685997
 speed:float=-3.499
 shut:float=1.946
 stop:float=.331
 ready:float=2.276
 wait:float=.530
 offset:float=26.4
 follow:float=.0
 side:int=-1
 tone:float=.95
 line:float=1.
 rim:float=1.
 steel:float=.98
 curl:float=.7
 hand:float=1.
 exchange:float=.0
 fade:float=.0
@lru_cache(8)
def openings():
 c=iris.Treatment(begin=0.,end=1.,turn=0.)
 yy=np.linspace(1.,0.,241)
 xx=np.array([(iris.radius-abs(iris.pose(float(y),c)[0]))/iris.seat for y in yy])
 assert np.diff(xx).min()>0.
 return xx,yy
def advance(t,u,c):
 k=keys(t,((c.start,1.,c.speed),(c.shut,c.stop,0.),(c.ready,c.wait,0.)))
 if t>c.ready:k=c.wait-(c.wait-.056)*event(u,1.38,.42)+.147*S(t,3.91,4.23)
 return k
def cycle(t,u,spin,c):
 k=advance(t,u,c)
 x,y=openings()
 j=float(np.interp(k,x,y))
 m,n,_=iris.pose(j,iris.Treatment(begin=.0,end=1.,turn=c.offset))
 travel=(spin-95.)*c.follow
 return k,travel,iris.paths(m,n)
def stain(v,t,z,rot,c):
 R0=iris.radius;D=iris.seat;du=iris.unit
 crescent=S(D-z.rho,.0,49.)
 mot=S(t,c.start,c.shut)
 light=(-81.+65.*S(t,2.227,3.418)+88.*S(t,3.415,3.707))
 light=du(radians(light-rot)*c.side)
 for i in range(8):
  a=i*iris.PITCH;u=du(a)
  beam=max(.0,(z.line.conjugate()*light*u.conjugate()).real/D)**14
  bright=.58+.42*(z.n*u*light.conjugate()).real
  k=min(1.,(.68+.304*bright+.196*beam)*c.tone)
  with v.at(0,0,1.,i*45.):
   with v.at():
    v.clipshape(z.facet)
    b=R0+242.
    iris.gauge(v,z.m,b,[tint(col,q*k)for col,q in
       [(0xffa3bdff,.624),(0xff648cc9,.522),(0xff294d85,.59),(0xff203361,.764),(0xff0d1834,.8)]],
      [R0/b,(R0+16.)/b,(R0+59.)/b,(R0+133.)/b,1.])
    if crescent>.0001:
     w=18.+23.*crescent
     iris.gauge(v,z.m*du(-iris.PITCH),R0,
      [tint(0xff040f29,q*.69*c.steel*crescent)for q in (.0,.162,.74,.99)],
      [1.-w/R0,1.-.48*w/R0,1.-.1*w/R0,1.])
    if beam>.001:
     pool(v,*iris.pair(z.line*du(-.071)),119.,119.,0xffffdc91,.213*beam*mot)
    if t<2.09:
     heat=cues.e(t,c.start,c.shut-.013,2.09)
     pool(v,0,0,267.,267.,0xffffc573,.195*heat)
 with v.at():
  v.clipshape(z.window,True)
  iris.gauge(v,0j,D,[tint(0xff07122b,q*mot)for q in (.0,.025,.126,.26,.36)],
             [.0,.798,.931,.966,1.])
 for i in range(8):
  a=i*iris.PITCH;u=du(a)
  beam=max(.0,(z.line.conjugate()*light*u.conjugate()).real/D)**13
  tilt=.61+.39*(z.n*u*light.conjugate()).real
  color=mix(0xff84ace7,0xffffebb4,.17+.572*beam+.18*tilt)
  with v.at(0,0,1.,45.*i):
   if z.gamma>z.beta:
    v.path(z.seam,color,4.65*c.line,crescent*(.48+.16*tilt+.15*beam))
   v.path(z.lip,color,3.8*c.rim,(.45+.30*tilt+.148*beam)*S(D-z.gap,1.,68.))
def sign(v,t,r,z0,spin,c):
 # Same highlights as focusdial, now seen through the moving leaves.
 ang=42.*t+48.*S(t,.76,1.35)
 k=S(t,.14,.692)*(1.-S(t,1.679,1.991))
 spread=.47+.53*S(t,.01,.69)
 w=r*(1.-.57*S(t,1.742,2.052)*(1.-c.hand))/z0
 with v.at(0,0,1.,-spin):
  v.flower(.0,.0,w,R,None,ang,arrive(t,-.05,.19),spread)
  v.dot(.0,.0,.224*r*(1.-S(t,1.875,2.018))/z0,C)
  with v.at(.0,.0,w,ang):
   for j in range(5):
    with v.at(0.,0.,1.,72.*j,spread):
     q=.46+.41*cos(radians(ang+j*72.+42.))
     v.curve([(-.292,-.565),(-.305,-.842,-.143,-.99,-.011,-.946),(-.19,-.91,-.252,-.791,-.292,-.565),()],0xffffd5a1,0.,k*q)
     v.curve([(.105,-.231),(.14,-.441,.183,-.46,.271,-.544),(.20,-.389,.198,-.302,.105,-.231),()],0xffcc301e,0.,k*.32)
   v.dot(.0,.0,.189,0xffffdda3,k*.48,.042)
   pool(v,-.104,-.126,.261,.27,0xffffcf77,.66*k)
   v.dot(.0,.0,.119,WH,k*.49)
def aperture(v,t,u,z0,r,spin,c):
 k,roll,z=cycle(t,u,spin,c)
 # The movement of the aperture leaves is in lens coordinates.
 # Light and the flower are both locked to the camera plate.
 f=181./iris.seat
 angle=roll-spin
 a=S(t,1.906,2.24)
 b=181.*k
 morph=S(t,1.846+c.exchange,1.935+c.exchange)
 turn=S(t,3.616,3.718)
 if z is None:
  v.dot(0.,0.,181.,C)
  sign(v,t,r,z0,spin,c)
  return
 v.dot(0,0,181.,N)
 with v.at():
  v.disc(0,0,181.)
  p=sk.Path(z.window)
  M=sk.Matrix.RotateDeg(angle);M.preScale(f,f*c.side)
  p.transform(M)
  v.clipshape(p)
  v.all(mix(mix(C,R,morph),0xff1b345e,turn))
  if t<2.061:sign(v,t,r,z0,spin,c)
  if a>.0 and turn<1.:
   with v.at(0,0,1.,96.-spin+c.curl*(spin-96.)):
    v.dot(0.,0.,b*.676*a,mix(N,0xff1b345e,turn))
    v.star(-b*.118*a,-b*.173*a,b*.371*a,C,1.-turn)
 with v.at(0,0,f,angle,c.side*f):
  v.disc(.0,.0,iris.seat)
  stain(v,t,z,roll,c)
def glass(v,t,u,z,r):
 k=S(t,2.213,2.795)*(1.-S(t,4.182,4.421))
 if k<=.001:return
 e=S(t,2.233,3.411)
 pinch=cues.e(t,3.436,3.617,3.878)
 run=S(t,3.61667,4.336)
 tinge=cues.e(t,3.568,3.701,4.114)
 with v.at():
  v.disc(0.,0.,119.8)
  mat=sk.Paint(pm(WH))
  mat.setShader(sk.GradientShader.MakeLinear([(-91.,-92.),(75.,91.)],[tint(0xff80d4ff,.34*k),tint(0xff6db7f1,.055*k),tint(0xff2474c9,.266*k),tint(0xff8ebbff,.176*k)],[.0,.4,.88,1.]))
  v.c.drawCircle(0.,0.,124.,mat)
  q=73.-116.*e+39.*run
  vy=42.+57.*e-100.*run
  pool(v,q,vy,99.,57.,0xff9dc9f8,.197*k)
  with v.at(0.,vy,1.,-18.+24.*e):
   v.curve([(-125.,-18.),(-61.,3.,66.,4.,125.,-18.),(56.,8.,-43.,11.,-125.,-18.),()],0xffffdf91,0.,k*(.221+.537*tinge))
   for i in range(7):
    dx=23.*sin(i*5.85+t*2.18)
    v.oval(q+dx,8.+i*5.5,9.+11.61*cos(t*3.22+i*.99)**2,1.71,WH,k*(.38+.195*sin(t*3.5+i*.914)))
   pool(v,q,2.,52.,17.,P,(.146+.518*tinge)*k)
   ray(v,q,2.,3.83+12.*tinge,k*.775,-15.*e)
  a=-42.+26.*e
  v.arc(0.,0.,114.,a-104.,53.,C,2.65,k*.629)
  v.arc(0.,0.,111.,a-105.,32.,L,1.13,k*.58)
  v.arc(0.,0.,116.,a+74.,51.,0xffa6cbfa,2.41,k*.677)
  if pinch>.0 or tinge>.0:
   pool(v,1.,0.,43.,43.,R,.281*pinch)
   pool(v,.0,.0,132.,93.,P,.228*tinge)
   ray(v,0.,0.,21.*tinge+19.3*run,tinge,-11.,1.36)
 with v.at():
  v.disc(0.,0.,123.,True)
  v.disc(0.,0.,196.)
  h=1.-S(t,3.338,4.037)
  a=-164.+43.*h
  v.arc(0.,0.,190.,a+105.,57.,P,2.,.78*k)
  v.arc(0.,0.,190.,a+204.,64.,L,2.,.72*k)
def outer(v,t,u,z,r):
 q=S(t,1.346,1.869)
 # Register marks are kept on the same physical line as the lens turns.
 spin=96.*S(t,1.092,1.94)+41.*S(u,.0,2.325)+74.*S(u,.515,1.218)
 k=.56-.53*event(u,1.38,.42)+.147*S(t,3.91,4.23)
 z0=z*193./300.
 if t>1.081:
  with v.at(.0,.0,193./300.,spin):
   f=S(t,1.403,1.935)
   size=arrive(t,1.081,.615)
   if t>1.56:v.dot(.0,.0,300.,C,S(t,1.56,1.73))
   v.arc(.0,.0,300.,.0,360.*size,N,5.95,1.-f)
   def register(color):
    for i in range(60):
     a=6.*i-1.22*spin
     hot=i%5==0
     grow=S(60.*size-i,.0,2.)
     if grow:v.line(*pt(.0,.0,279.-(32.1 if hot else 14.)*grow,a),
         *pt(.0,.0,279.,a),color,4.65 if hot else 2.52,grow)
   if f<1.:register(N)
   if f>.0001:
    with v.at():
     if f<1.:
      p=sk.Path()
      p.addArc(sk.Rect.MakeLTRB(-331.,-331.,331.,331.),-159.,360.*f)
      p.lineTo(.0,.0);p.close()
      v.clipshape(p)
     v.dot(.0,.0,268.5,N,1.,63.)
     v.dot(.0,.0,285.5,C,1.,4.)
     register(C)
     v.dot(*pt(.0,.0,263.,-88.),10.*S(t,1.61,1.85),R)
   band=S(t,1.556,2.001)
   if band>.0:
    radius=228.*(1.-band)
    v.dot(.0,.0,.5*(228.+radius),N,1.,228.-radius)
   v.dot(.0,.0,207.,C,.65*q,2.)
   v.dot(.0,.0,195.,C,q,6.)
 return spin,z0
def optic(v,t,u,z,r):
 if not stock.start<t<4.218:return old.cel(v,t,u,z,r)
 spin,z0=outer(v,t,u,z,r)
 with v.at(0.,0.,193./300.,spin):
  aperture(v,t,u,z0,r,spin,stock)
 glass(v,t,u,z,r)
def test(k):
 global stock
 stock=Stock() if k==1 else k
 lens.optic=optic if k else old.cel
def install():
 test(1)
