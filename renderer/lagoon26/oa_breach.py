"""Follow a single falling glint from the moon to the low water camera.
The distant blue and the whole moving waterline share the same camera.
"""
from paper import *
from relay import pool,ray,tint,wavelet
from nightquay import wall
from voyage_whale import pathxy
from indicate import xy
import voyage,soundings,wavelet as tide,breakwater
AMBER=0xffffd283
SILVER=0xffadcffe
COBALT=0xff315aaf
COLD=0xff698fda
BERRY=0xfffa6f3f
LAGOON=0xff234682

def pump(t,l,m,r):
 return S(t,l,m)*(1.-S(t,m,r))
def lastlight(v):
 return S(v.t,165.651,166.288)*(1.-S(v.t,168.191,168.849))
def horizon(v,mx,my,r):
 # The closer the moon comes to the sea, the longer and warmer its halo.
 a=lastlight(v)
 if a<.001:return
 ch=soundings.Channel(v.t)
 y=ch.horizon
 dawn=S(v.t,166.884,167.719)
 with v.at():
  wall(v,-35.,y-793.,1961.,y+8.,[tint(0xff2f5390,0.),tint(0xff3158a1,.16*a),
     tint(0xff4365ae,.51*a),tint(0xff7da4e3,.87*a)],[0.,.54,.842,1.])
  pool(v,mx,my,4.2*r,3.58*r,SILVER,a*.154)
  pool(v,mx,my,(2.2+.61*dawn)*r,1.98*r,AMBER,a*(.217+.11*dawn))
  pool(v,mx,my,1.35*r,1.4*r,C,.211*a)
  # The headland recedes into a little blue mist on either side of her view.
  with v.at(ch.center-960.,y,1.,0.,1.-.271*S(v.t,166.315,167.969)):
   v.curve([(-533.,-53.),(41.,-69.,156.,-41.,193.,-49.),(331.,-77.,486.,-29.,665.,-17.),
            (782.,-9.,811.,-3.,842.,11.),(-521.,11.),()],0xff325194,a=.581*a)
   v.curve([(1177.,6.),(1278.,-19.,1366.,-42.,1426.,-36.),(1551.,-25.,1681.,-82.,1825.,-76.),
         (2513.,-37.),(2501.,25.),(1177.,27.),()],0xff345198,a=.458*a)
def setting(v,x,y,r):
 a=lastlight(v)
 if a<.002:return
 # Both the crescent and the warmed moon are the color of the paper lantern.
 with v.at():
  v.disc(x,y,r-.33)
  k=(.538+.257*S(v.t,166.504,167.602))*a
  wall(v,x-r-1.,y-r-1.,x+r+1.,y+r+2.,[tint(0xffffebbc,.683*k),tint(0xffffd080,.869*k),
       tint(0xffffb370,.951*k)],[0.,.664,1.])
def lens(v,u,mx,my,r):
 if not .47<u<2.65:return
 p,arc,q,pos,x,y=tide.starcoords(u)
 a=(1.-S(u,2.498,2.645))*S(y,-44.,55.)
 # The warm trace rolls through the actual lunar limb, never across its face.
 z=34.+11.*event(u,1.14,.898)
 with v.at():
  v.disc(mx,my,r,True)
  pool(v,x,y,3.*z,3.*z,P,.236*a)
  pool(v,x,y,1.32*z,1.33*z,C,.347*a)
  v.trace(arc,q,P,9.,.098*a,sat(q-.091))
 with v.at():
  v.disc(mx,my,r)
  pool(v,x,y,2.11*z,2.11*z,R,.237*a)
  v.trace(arc,q,BERRY,8.,.095*a,sat(q-.104))
 if y>368:
  xx,yy=tide.reflection(x,y,tide.ORIGIN[1])
  g=S(y,376.,697.)*a
  pool(v,xx,yy,59.,169.,P,.318*g)
  pool(v,xx,yy,88.,31.,WH,.205*g)
def charge(v,horizon):
 t=v.t
 dt=t-165.54
 if dt<-.132 or dt>1.118:return
 ch=None
 if t<soundings.BEGIN:
  x,y=tide.ORIGIN
 else:
  ch=soundings.Channel(t)
  x,y=ch.ox,ch.oy
 q=pump(dt,-.13,.054,1.114)
 k=S(dt,.04,.727)
 with v.at():
  v.clip(-55.,horizon+2.,2024.,656.)
  pool(v,x,y,172.+249.*k,52.+44.*k,AMBER,.249*q)
  pool(v,x,y,72.+166.*k,24.+23.*k,C,.277*q)
  for j in range(14):
   age=dt-.064*(j%4)
   if age<=.0:continue
   phase=4.731*j+age*2.27
   r=238.*age**.692*(.53+.02*j)
   X,Y=tide.ripple(horizon,(x,y),r,phase,ch)
   g=pump(age,.0,.231+.072*(j%3),.791)*q
   wavelet(v,X,Y,7.+13.*g,3.7+3.*g,P if j%2 else C,.757*g)
  # Spark drops below blue rather than vanishing on the impact frame.
  a=pump(dt,-.012,.045,.51)
  if a>.003:
   rad=27.*a
   with v.at(x,y+6.*S(dt,.0,.412),1.,0.,.61):
    ray(v,0.,0.,rad,.679*a,11.+43.*dt,.74)
def reflection(v,h,mx):
 a=lastlight(v)
 if a<=.0:return
 u=v.t-166.14
 with v.at():
  v.clip(-5.,h+.5,1932.,558.)
  wall(v,-5.,h,1930.,h+313.,[tint(0xff83aaef,.41*a),tint(0xff415fa3,.063*a),tint(0xff163360,.27*a)],[0.,.47,1.])
  pool(v,mx,h+13.,229.,321.,0xffacd1fc,.23*a)
  pool(v,mx,h+5.,117.,158.,AMBER,.207*a)
  for i in range(22):
   z=i/21.;l=5.17*u+2.149*i
   b=.484+.386*sin(l)
   y=h+4.+139.*z**1.28+2.09*cos(l*.719)
   x=mx+(46.+56.*z)*sin(4.41*i+.79)+7.*cos(l*1.12)
   wavelet(v,x,y,18.+21.*b+11.*z,3.7+b*3.23,P if i%3 else C,.814*b*a)
def slab(x,y):
 return pathxy(np.c_[np.r_[x,2112.,-180.],np.r_[y,1500.,1500.]],True)
def ribbon(v,x,y,d,clr,a):
 if a<.003:return
 v.path(pathxy(np.c_[np.r_[x,x[::-1]],np.r_[y,(y+d)[::-1]]],True),clr,0.,a)
def luster(s,v,x,level):
 # One exposure of the moon on the nearer face of the swell.
 u=s.t;mx=s.ch.mx
 k=S(u,-.12,.289)*(1.-S(u,1.44,1.94))
 front=pump(u,.032,.47,1.264)
 for j in range(22):
  z=(j+.149)/22.
  p=5.93*u+j*3.44
  a=(.49+.486*sin(p))**1.21
  cx=mx+(83.+191.*z)*cos(j*2.411)+27.*sin(.8*p)
  gap=11.+139.*z**1.27
  b=(1.-.86*front*(1.-S(abs(cx-747.),167.,481.)))*k
  w=(27.+41.*a)*(1.+.224*z)
  q=np.linspace(-1.,1.,18)
  X=cx+q*w
  y=np.interp(X,x,level)+gap+6.*sin(6.1*z+1.9*u)
  d=(1.-q*q)**1.483*(1.94+3.1*a)
  ribbon(v,X,y,d,C if j%5 else P,.776*a*b)
def shelf(s,v):
 if not s.live:return
 q=s.strength
 if q<.002:return
 t=s.t;x=s.x
 # Preserve the existing impact surface exactly. The spacing of the two
 # undertones changes with the local curvature and the travelling shoulders.
 force=pump(t,-.093,.481,1.257)
 near=np.exp(-((x-642.+401.*t)/214.)**2)+.838*np.exp(-((x-664.-742.*t)/245.)**2)
 swell=force*(.248+near)
 ripple=3.7*np.sin(x*.022-4.2*t)+1.75*np.sin(x*.046-7.84*t)
 ice=s.crest
 lace=(s.white-s.crest)*(.363+.21*swell)+ripple*.426*q
 thin=ice+lace
 front=thin+(.546+.332*swell)*(s.blue-s.white)
 slant=front+(14.+3.4*np.sin(x*.014-3.2*t)+12.*swell)*q
 if q<1.:v.c.saveLayerAlpha(None,round(q*255))
 # Draw a continuous opaque mask before the face tones, including across the whale.
 v.path(slab(x,ice),C)
 v.path(slab(x,thin),0xff9fd2fb)
 v.path(slab(x,front),0xff5c91d9)
 floor=slab(x,slant)
 v.path(floor,LAGOON)
 with v.at():
  v.clipshape(floor)
  lo=s.level-24.
  wall(v,-47.,lo,2104.,lo+245.,[tint(0xff456cc7,.74),tint(0xff295298,.51),tint(0xff162951,.944)],[.0,.297,1.])
  pool(v,s.ch.mx,lo+85.,233.,206.,L,.157)
  for i in range(10):
   a=(i*293.+177.)%2311.-109.-68.*t+37.*sin(1.78*t+i*2.433)
   z=cos(i*4.8+1.39*t)
   p=np.linspace(-1.,1.,41);X=a+p*(73.+45.*z+24.*(i%3))
   jump=(9.+13.*(i%4)+9.*z)+161.*((i%5)/5.)**2
   y=np.interp(X,x,slant)+jump+np.sin(p*2.94+i+4.*t)*5.
   ribbon(v,X,y,(3.36+1.74*z)*(1.-p*p)**1.78,COLD,.493)
  luster(s,v,x,slant)
 for i in range(16):
  p=4.52*i-3.7*t
  cx=3.+149.*i-112.*t+28.*sin(.608*p)
  g=.5+.475*cos(p)
  r=np.linspace(-1.,1.,22);X=cx+r*(28.+77.*g)
  y=np.interp(X,x,thin)+(4.7+.87*np.sin(1.55*r+p))*q
  ribbon(v,X,y,3.67*(1.-r*r)**1.43,C,.836*g*q)
 if q<1.:v.end()
def install():
 if getattr(voyage,'_oa_breach',False):return
 voyage._oa_breach=True
 moon0=voyage.moon;sea0=voyage.pool;star0=tide.crossing
 def moon(v,x,y,r,*a,**kw):
  # A print uses a fresh Paper at a captured time and paints its moon
  # directly. Mark only the continuous camera as it sees the live moon.
  if 163.45<v.t<165.66:v._oa_live_moon=v.t
  if not 165.65<v.t<168.85:return moon0(v,x,y,r,*a,**kw)
  horizon(v,x,y,r)
  moon0(v,x,y,r,*a,**kw)
  setting(v,x,y,r)
 def water(v,t,sea_y,sx=945,*a,**kw):
  sea0(v,t,sea_y,sx,*a,**kw)
  if 165.4<v.t<168.85:
   reflection(v,sea_y,sx)
   charge(v,sea_y)
 def trail(v,u,xm,ym,r):
  if getattr(v,'_oa_live_moon',None)==v.t and 163.45<v.t<165.66:lens(v,u,xm,ym,r)
  return star0(v,u,xm,ym,r)
 voyage.moon=moon
 voyage.pool=water
 tide.crossing=soundings.crossing=trail
 prior=breakwater.Swell.paint
 def paint(self,v):
  if 165.97<v.t<168.17:shelf(self,v)
  else:return prior(self,v)
 breakwater.Swell.paint=paint
