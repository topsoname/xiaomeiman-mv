"""Hold a little raincloud over two ears, then pass it to the girl."""
from peepstage import *
from functools import lru_cache
def at(t):
 from weather import catpose
 x,y,tilt,bob,act=catpose(t)
 u=t-32.938
 hit=breath(t,33.079,33.218,33.47)
 gust=breath(t,33.892,34.203,34.484)
 back=breath(t,34.492,34.811,35.148)
 tuck=breath(t,34.766,34.98,35.19)
 gone=S(t,35.55,35.993)
 look=S(t,33.274,33.439)
 right=S(t,34.096,34.238)
 left=S(t,34.638,34.78)
 g=complex(-.589*look+1.273*right-1.08*left+.95*gone,
           -.076-.853*look+.556*tuck-.113*gone)
 yaw=-9.1*S(t,33.363,33.674)+17.3*S(t,34.17,34.506)-12.6*S(t,34.722,35.116)+19.*gone
 pitch=-12.1*S(t,33.347,33.68)+7.8*hit+8.73*tuck-3.12*gone
 roll=1.57+tilt*.56-6.8*S(t,33.35,33.793)-5.3*gust+13.42*S(t,34.21,34.754)-12.54*S(t,34.894,35.343)+6.41*gone
 ear=3.24*gust+2.45*back
 flick=breath(t,34.766,34.92,35.061)
 z=1.-act.blink
 look=Look(yaw,pitch,roll,z,z,g,.122*hit+.21*tuck+.078*gone,
        -7.32*hit+ear-2.14*flick,-2.68*hit-6.85*flick+1.4*gust,.84+.16*tuck,
        act.blink,.56*gust+.47*back,.81*gust)
 pos=complex(-3.+12.1*gust+7.7*back+.142*yaw,-35.3+act.breath+2.31*hit+.48*bob)
 b=Bust(look,pos,.6415,-.246-.402*gust-.272*back+.18*tuck,
           .28*sin(3.76*u+.32)-.36*gust,2.555-1.577*gust,.823,8.81)
 return complex(x,y+15.2),b
ZOOM=1.624
@lru_cache(maxsize=256)
def ears(t):
 p,k=at(t)
 return np.array([xy(p+ZOOM*q) for q in k.ear_tips()])

def plume(v,t):
 from weather import tail_xy
 a=tail_xy(t)
 r=np.linspace(0.,1.,len(a))
 arc=a[:,0]+1j*a[:,1]+(28.+1j*5.)*np.sin(.5*np.pi*r)
 rad=24.3+7.3*r**1.6
 brush(v,arc,rad,.703,5.83)

TOUCH=34.878
def crown(t):
 p,b=at(t)
 return p+ZOOM*(b.center+b.head.skin(0.,-177.)*b.size),b.pose.roll
def pearl(v,z,size,angle,a=1.):
 with v.at(*xy(z),size,angle):
  v.curve([(-.071,-1.52),(-.36,-1.13,-1.,-.59,-1.,.193),
        (-1.,1.53,1.02,1.62,1.,.18),(1.,-.52,.27,-1.3,-.071,-1.52),()],U,0.,a)
  v.oval(-.367,.16,.401,.736,C,a*.93)
def one_drop(v,t):
 # One foreground drop lands squarely on the crown. Her ears respond
 # independently. A small spray leaves the surface along its normal.
 tau0=t-TOUCH
 if not -.306<tau0<.415:return
 origin,roll=crown(TOUCH)
 angle=turn(roll)
 if tau0<0.:
  f=S(tau0,-.297,-.216)
  u=(tau0+.306)/.306
  z=origin+angle*complex(-38.*(1.-u),-16.-154.*(1.-u**1.75))
  pearl(v,z,13.4*f,-10.,f)
 else:
  t0=tau0
  touch,slant=crown(t)
  amp=1.-S(t0,.016,.126)
  if amp>.001:
   with v.at(*xy(touch),1.,slant):v.oval(.0,-6.,34.+25.*(1.-amp),20.*amp,U,amp)
  for i,vx,vy,r,k in [(-1,265.,689.,7.7,.312),(1,362.,753.,9.34,.362),(-1,449.,426.,5.15,.26),(1,168.,494.,4.45,.262)]:
   f=S(t0,.008,.081)*(1.-S(t0,k-.136,k))
   if f<.001:continue
   z=origin+angle*complex(i*(8.+vx*t0),-7.-.858*vy*t0+1320.*t0*t0)
   pearl(v,z,r*f,-i*(23.+57.*S(t0,.084,.325)),min(1.,f*2.))

def display(v,t):
 p,b=at(t)
 with v.at(*xy(p),ZOOM):
  plume(v,t)
  b.draw(v)
 one_drop(v,t)
