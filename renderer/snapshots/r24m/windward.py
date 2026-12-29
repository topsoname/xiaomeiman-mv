"""The same harbour on the two sides of the title cut.

The wave travelling below the sun matches the sea level in the shot
above. Wall, village and island are lifted at independent camera speeds.
"""
from types import SimpleNamespace
from paper import *
from graphics import marks,clouds,flock,walkingcat
from moonwake import blend
from portrait_title import little_wing,pose,lettering
from indicate import xy
import coastline
import daylight as day
import daywind
import gait

END_PORT=7.786
def loc(t):
 u=t-4.388
 p=S(t,6.851,7.607)
 return lerp(1087.-35.*u,1416.,p),lerp(596.-260*arrive(u,-.25,2.65),407.+10.*(1.-S(t,7.16,8.477)),p),226.+208.*p
def headland(v,j):
 v.poly([(-15,432),(151,391),(266,420),(448,353),(512,365),(713,444),(843,473),(1385,461),(1732,364),(1919,333),(1964,689),(-5,701)],j)

@lru_cache(4)
def cottages(far):
 rng=rseed(196 if far else 35)
 X=-236.
 homes=[]
 while X<2740.:
  w=rng.uniform(44.,90.) if far else rng.uniform(78.,156.)
  h=rng.uniform(60.,128.)
  roof=w*rng.uniform(.201,.378)
  width=w*rng.uniform(.51,.726)
  dy=rng.uniform(3.,11.)
  stack=rng.random()<.36
  choice=rng.randrange(5);dots=rng.randrange(2,4);style=rng.randrange(4)
  homes.append((X,w,h,roof,width,dy,stack,choice,dots,style))
  X+=w*rng.uniform(.853,.989)
 return tuple(homes)

def houses(v,u):
 for far in (True,False):
  for X,w,h,r,d,q,flue,kind,n,e in cottages(far):
   x=X-(55. if far else 122.)*u
   if x<-w*1.16 or x>1950.:continue
   a=S(X,488.,130.)+S(X,1668.,1981.)
   high=a>.29
   if far:
    y=906.-53.*a-.42*h+17.*sin(X*.00737)
    side=L;front=0xffd7e8f3;ridge=J;slate=J
    r*=.72
   else:
    low=12.*sin(X*.00662-1.57)
    y=960.-127.*a+low-.583*h+(1.-a)*7.
    front=C if kind else 0xffe6f1f5
    side=J if high else L
    slate=N if high else J
    ridge=(R if kind!=3 else N) if high else (J if e else L)
   with v.at(x,y):
    c=d*.5
    v.poly([(0.,0.),(c,-r),(d,0.),(d,389.),(.0,389.)],front)
    v.poly([(d-1.,.0),(w+2.,-q),(w+2.,389.),(d-1.,389.)],side)
    v.poly([(c,-r),(c+w-d,-r-q),(w+4.,1.-q),(d+3.,1.)],ridge)
    v.line(-3.,1.,c,-r,ridge,3.6)
    if not far:
     v.line(c,-r,d+2.,1.,ridge,3.5)
     if e==2:v.dot(c,-r*.34,4.1,slate)
     for l in range(n):
      for j in range(4):
       v.sq(d*(l+1)/(n+1),19.+j*29.,d*.117,14.,slate,.6)
     v.line(d+3.,4.,w+1.,4.-q,slate,3.6,.32)
     if d/w<.642:
      for j in range(3):
       v.sq((d+w)*.5,18.+j*29.-q*.5,7.,12.,slate,.48,.66)
    if flue:
     xx=lerp(c,c+w-d,.71)
     v.box(xx,-r-12.-q,6.,19.,ridge)

def sill(v,u):
 # Light on the upper edge of a navy parapet. Steps run to the right.
 x=657.+u*180.;ph=u*342/(232*1.08)
 g=gait.pose(x,939.,1.08,ph,look=event(u,1.42,1.35))
 v.box(-5.,922.,1930.,49.,C)
 v.box(-5.,956.,1930.,145.,N)
 for i in range(14):
  xx=(i*174-162*u)%2436-230
  v.line(xx-9.,923.,xx+5.,956.,J,2.2)
  v.line(xx+6.,961.,xx+56.,1080.,L,2.3,.36)
 v.oval(x+8.,939.,339.,12.,U,.17)
 for p in g.paws:
  a=S(p.lift,41.,.0)
  v.oval(p.contact[0]+4.,940.,41.-6.*a,5.3+4.1*a,N,.31*a)
 walkingcat(v,x,939.,1.08,ph,N,R,look=event(u,1.42,1.35))

def lights(v,u,x,h):
 t=u+4.388
 a=1.-S(t,7.036,7.582)
 if a<.0001:return
 for xt,f,_,w,_,j,shade in coastline.wavefield()[:128]:
  px=(xt+u*(15.+57.*f))%2640.-346
  if px<-121. or px>2041.:continue
  y=h+7.+f*353.+1.83*cos(1.37*u+j)
  m=.62+.36*sin(2.76*u+j)
  v.bar(px,y,(22+146*f)*w*m,.0,N if shade<2 else C,1.78+3.64*f,
        a*(.33+.39*m)*(1.-S(y-h,203.,341.)))
 for j in range(21):
  f=(j+.31)/21.
  c=(j*23%37)/36.-.5
  py=h+8.+f**1.24*175.+1.8*sin(j*.71+u*1.83)
  px=x+(99.+175.*f)*c+12.*cos(1.4*u+j*3.77)
  w=(24.+103.*f)*(.62+.34*cos(4.7*u+j*13.366))
  v.bar(px,py,w,.0,C,2.67+5.1*f,a*.86*(1.-S(f,.744,1.07)))
 for dx,y,at,r in [(-15.,64.,4.421,17.),(-74.,130.,4.874,22.),(67.,47.,5.174,14.),
     (-48.,85.,5.73,17.),(58.,129.,6.09,24.),(-33.,54.,6.75,17.),(38.,88.,7.054,11.)]:
  z=event(t,at-.435,.87)
  v.star(x+dx+6.*sin(u*3.14+at),h+y,r*z,C,a,-4.,1.21)

def send(v,u,h):
 t=u+4.388
 boat=SimpleNamespace(u=u,ferry=(0.,0.),pier=(0.,0.))
 drop=S(t,7.133,7.755)
 if t<=7.709:
  x=241.+u*27.
  with v.at(x,586.+505.*h+201.*drop,1.112-.5*drop):
   coastline.rock(v,boat)
 if t<=7.741:
  travel=S(t,6.555,7.579)
  x=1270.+u*96.+642.*travel
  y=617.+505.*h+5.*sin(3*u)
  with v.at(x,y,1.):coastline.ferry(v,boat)

def lace(v,t):
 for j,(x,y,l) in enumerate(((243.,1033.,128.),(560.,991.,84.),(723.,959.,164.),(901.,943.,92.),(874.,977.,27.))):
  time=t-7.57
  d=3.7*time+1.146*j
  length=l*(.6+.25*sin(.891*d)+.15*cos(1.388*d+.7))
  v.sq(x+4.9*time,y-1.14*time,length,4.85,C,2.41)


def tide(h,lower=0):
 if not lower:
  y=lerp(470.,993.,h)
  return shape((-1.,y),(417.,lerp(470.,1082.,h),702.,lerp(470.,864.,h),1062.,lerp(470.,930.,h)),(1517.,lerp(470.,991.,h),1599.,lerp(470.,1066.,h),1921.,lerp(470.,902.,h)),(1922.,1085.),(-1.,1086.),())
 else:
  y=lerp(1212.,1055.,h)
  return shape((-1.,y),(615.,lerp(1212.,1058.,h),771.,lerp(1212.,921.,h),1054.,lerp(1212.,979.,h)),(1495.,lerp(1212.,1063.,h),1703.,lerp(1212.,1046.,h),1921.,lerp(1212.,960.,h)),(1922.,1222.),(-1.,1222.),())
def flock2(v,t,carry):
 for j,(px,py,r) in enumerate(((229.,154.,.766),(91.,189.,.438))):
  age=t-7.535-.138*j
  x=px+60.*age-2.14*age*age
  y=py-36.*S(age,-.17,2.77)+14.*S(age,3.49,6.35)
  little_wing(v,x+carry,y,r,t,j)

def disc(v,x,y,r,t):
 e=S(t,7.179,7.761)
 v.arc(x,y,r+32.,103.,171.*e,R,2.65)
 for angle,u in ((152.,8.),(189.,5.),(213.,8.)):
  v.dot(*pt(x,y,r+32.,angle),u*arrive(e,(angle-103.)/171.,.22),R)

def anchor(t):
 q=day.scene(t)
 base,k=q.camera
 return base+k*daywind.trace(q,daywind.PIN)
PROFILE=((0.,7.064,7.126),(11.,7.081,7.138),(26.,7.101,7.187),(58.,7.156,7.242),
 (90.,7.178,7.318),(107.,7.207,7.385),(330.,7.207,7.385),(381.,7.221,7.403),
 (468.,7.25,7.435),(562.,7.281,7.449),(675.,7.332,7.478),
 (854.,7.386,7.538),(1024.,7.422,7.58))
def expose(v,t):
 l=PROFILE
 if t<=l[0][1]:return
 if t>=l[-1][2]:pose(v,t);return
 z=anchor(t)
 # Linger on the eyes. The inky values inside the annulus all
 # develop together, then the exposure resumes at the outer edge.
 s=np.asarray(l)
 positions,open_,shut=s.T
 r=np.unique(np.r_[positions,np.linspace(10.,1001.,36)])
 k=np.clip((t-np.interp(r,positions,open_))/(np.interp(r,positions,shut-open_)),0.,1.)
 c=k*k*(3.-2.*k)
 colors=[(int(round(n*255))<<24)|0xffffff for n in c]
 mask=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
 mask.setShader(sk.GradientShader.MakeRadial(xy(z),max(r),colors,r/max(r)))
 v.c.saveLayerAlpha(None,255)
 pose(v,t)
 v.c.drawPaint(mask)
 v.end()

def morning(v):
 t=v.t
 u=t-4.388
 x,y,r=loc(t)
 h=S(t,6.722,7.754)
 sky=S(t,6.853,7.476)
 v.all(mix(L,C,sky))
 v.dot(x,y,r,R)
 disc(v,x,y,r,t)
 blend(v,1.-S(t,6.924,7.248),clouds,u,C,64,0)
 dy=505.*h
 drop=S(t,7.113,7.686)
 if drop<1.:
  with v.at(0.,dy+126.*drop):
   headland(v,mix(J,C,S(t,7.049,7.482)))
 with v.at():
  v.clipshape(tide(h))
  v.all(U)
  lights(v,u,x,470.+dy)
 send(v,u,h)
 g=S(t,6.888,7.226)
 with v.at(114.*g,-231.*g):blend(v,1.-g,flock,u,521,205,1.11,N,174)
 if t<7.681:
  with v.at(0.,541.*S(t,6.587,7.685)):
   houses(v,u)
   sill(v,u)
 v.path(tide(S(t,7.306,7.77),1),N)
 blend(v,S(t,7.388,7.744),lace,t)
 flock2(v,t,-318.*(1.-S(t,6.818,7.784)))
 marks(v,960,531,1758,926,C,16,.7*(1.-S(t,6.91,7.273)))
 if t>=7.052:
  expose(v,t)
  lettering(v,493.,451.,.921,t)
