"""Keep the last crescent of sky and pass the catchlight along the brass edge."""
import stitch_silver as mirror
from paper import *
import shutter
from indicate import xy
from math import acos

def sliver(v,p,back):
 w=p.depthNow
 # The determinant changes sign at cos(theta) = -d / focus.
 # Leave a margin below a tenth of a UHD pixel at the singular plane.
 c=cos(p.theta)*(-1 if back else 1)
 if c<=w/p.focus+.000047:return
 with v.at():
  v.c.concat(p.mat(w if back else -w,back))
  if not back:
   v.dot(0.,0.,p.r,N)
   v.dot(0.,0.,p.r-13.,C)
   v.dot(0.,0.,p.r-37.,L)
  else:v.dot(0.,0.,p.r,L)

def strip(p,w):
 # Only the exposed side wall may catch the moving light. The front and
 # back of the glass are composited separately, at their own depth.
 r=p.r;front=cos(p.theta)
 def edge(d,sign):
  a=acos(r*p.edge/(p.focus+d*front))*sign
  return [xy(p.local(complex(cos(k*a/67),sin(k*a/67))*r,d)) for k in range(-67,68)]
 out=sk.Path()
 out.addPoly(edge(-w,1.)+edge(w,-1.),True)
 return out

def gleam(v,p,amp):
 a=p.q
 weight=amp*S(a,.357,.449)*(1.-S(a,.534,.626))
 if weight<.001:return
 # The last reflection leaves the glass at lower right. The return image
 # develops first at upper left. Map the intervening light to the rolled rim.
 eta=lerp(1.092,-1.189,S(a,.331,.653))
 focus=p.local(p.r*complex(cos(eta),sin(eta)),0.)
 beam=complex(.065,1.)
 pen=sk.Paint(AntiAlias=True)
 samples=(-1.,-.837,-.69,-.527,-.417,-.27,-.141,-.069,0.,.069,.141,.27,.417,.527,.69,.837,1.)
 def draw(w,size,alpha,color):
  pen.setShader(sk.GradientShader.MakeLinear([xy(focus-size*beam),xy(focus+size*beam)],
     [op(color,weight*alpha*(.73*exp(-4.6*u*u)+.27*exp(-53.*u*u))*(1.-u*u)) for u in samples],
     [.5+.5*u for u in samples]))
  v.c.drawPath(strip(p,w*p.depthNow),pen)
 draw(.999,263.,.62,C)
 draw(.59,158.,.93,WH)

def polish(p,v,amt):
 a=p.q
 energy=amt*S(a,.067,.227)*(1.-S(a,.575,.779))
 if energy<=.001:return False
 # Printed navy at the lip and reflected cloth on the side are distinct.
 rho=p.r
 begin=p.local(rho*.652-1j*rho,-p.depthNow)
 end=p.local(rho*.652+1j*rho,p.depthNow)
 wall=sk.Paint(AntiAlias=True)
 def paint(left,right,shades):
  points=np.asarray([xy(p.local(z*rho,d*p.depthNow))for d in (left,right) for z in mirror.UNIT],np.float32)
  loop=sk.Path();loop.addPoly([tuple(map(float,i)) for i in mirror.cv2.convexHull(points)[:,0,:]],True)
  wall.setShader(sk.GradientShader.MakeLinear([xy(begin),xy(end)],shades,[0.,.21,.48,.63,.86,1.]))
  v.c.drawPath(loop,wall)
 f=S(a,.392,.617)
 lamp=mix(F,L,f)
 ink=[mix(N,c,e*energy)for c,e in zip((L,C,lamp,lamp,P,L),(.22,.35,.279,.374,.279,.182))]
 trim=[mix(P,c,e*energy)for c,e in zip((L,C,X,F,R,P),(.197,.322,.19,.24,.163,.28))]
 gilt=[mix(C,c,e*energy)for c,e in zip((C,WH,X,P,X,F),(.133,.66,.372,.37,.226,.27))]
 paint(-1.,1.,ink)
 paint(-.53,.51,trim)
 paint(-.25,.245,gilt)
 return True

def enamel(v,p,r,axes,amount):
 f=v.t*60.
 if f<=6990.35 or f>=7002.37 or not amount:return
 import sorrel as pin
 bank=axes[0]
 lobes=pin.profile(*axes,pin.STYLE)[0]
 # A sliver of the turning window lies along the crown of each petal.
 # Fade at the sides of the flower and at the lobe's occluding contour.
 with v.at(*xy(p),r,bank):
  for j,(d,_,ops,colour)in enumerate(lobes):
   tip=complex(*ops[2][-2:]);aim=tip*mirror.turn(bank)
   az=atan2(tip.imag,tip.real)
   peak=6996.57+1.91*aim.real+.43*aim.imag
   local=amount*S(f,peak-4.25,peak)*(1.-S(f,peak,peak+3.11))
   facet=sat(.51-.45*aim.imag-.21*aim.real)
   weight=local*facet
   if weight<.004:continue
   with v.at():
    v.clipshape(shape(*ops))
    for over in lobes[j+1:]:v.clipshape(shape(*over[2]),True)
    tilt=degrees(az)
    with v.at(.923*tip.real,.923*tip.imag,1.,tilt):
     k=lerp(-.161,.112,S(f,peak-3.,peak+2.44))
     with v.at(0.,k):
      brush=sk.Paint(AntiAlias=True)
      brush.setShader(sk.GradientShader.MakeRadial((-.114,0.),.376,
       [op(0xffffb944,weight*m) for m in (.196,.134,.026,.0)],[.0,.425,.789,1.]))
      v.c.drawCircle(-.114,.0,.377,brush)
      v.curve([(-.126,-.178),(-.018,-.135,.086,.026,-.057,.195),(-.006,.029,-.047,-.035,-.126,-.178),()],0xffffe1a7,a=.813*weight)

def handle():
 import barrette
 paint=barrette.pin
 def beam(v,c,r,axes,*a,**kw):
  paint(v,c,r,axes,*a,**kw)
  enamel(v,c,r,axes,.904)
 barrette.pin=beam

def front(v,p,amt):
 # The nearer half of the lip returns the colour coming from the window.
 q=p.q
 rim=amt*S(q,.067,.224)*(1.-S(q,.39,.488))
 if rim<.0007:return False
 n=p.t
 with v.at():
  m=v.c.getTotalMatrix()
  v.c.concat(p.mat(-p.depthNow))
  ink=sk.Paint(AntiAlias=True)
  stone=mix(F,L,S(q,.22,.413))
  ink.setShader(sk.GradientShader.MakeLinear([(-.95*p.r,.0),(p.r,.0)],
   [N,N,mix(N,L,rim*.095),mix(N,L,.251*rim),mix(N,stone,.368*rim)],[.0,.26,.497,.793,1.]))
  v.c.drawCircle(.0,.0,p.r,ink)
  v.dot(.0,.0,p.r-13.,C)
  v.dot(.0,.0,p.r-37.,L)
  v.disc(.0,.0,p.r-37.)
  v.c.setMatrix(m)
  if q<.487:
   with mirror.fade(v,1.),v.at(-95.*p.edge,0.):
    mirror.vanity.MODEL.show(v,n-mirror.vanity.ZERO,res(n,mirror.vanity.ZERO,mirror.spool.START))
  v.all(L,.237*S(q,.242,.398)+.763*S(q,.386,.479))
  mirror.glare(v,.0j,mirror.turn(16.),lerp(-795.,248.,S(q,.0,.496)),211.,.638)
 return True

def install():
 if getattr(mirror.Reflected,'_vermeil414',False):return
 prev=mirror.Reflected;prev_time=shutter.samples;old_glare=mirror.glare
 handle()
 def shutter_arc(t):
  m,angle=prev_time(t)
  n=t*60.
  if 6990.25<n<7021.85:
   a=S(n,6990.25,6999.7)*(1.-S(n,7011.3,7021.85))
   m=max(m,11 if a>=.791 else 9 if a>=.25 else 5)
   angle=lerp(angle,.422,a)
  return m,angle
 def glare(v,o,d,s,w,alpha):
  a=.471*S(v.t*60.,6992.,6998.)*(1.-S(v.t*60.,7003.,7006.3))
  return old_glare(v,o,d,s,w,alpha*(1.-a))
 class Edge(prev):
  _vermeil414=True
  def slab(self,v):
   if not polish(self,v,1.10):super().slab(v)
   gleam(v,self,.98)
  def mirror(self,v):
   if self.q>=.488:return sliver(v,self,False)
   if not front(v,self,1.351):super().mirror(v)
  def reverse(self,v):
   if self.q<=.512:return sliver(v,self,True)
   super().reverse(v)
 mirror.Reflected=Edge;mirror.glare=glare;shutter.samples=shutter_arc
