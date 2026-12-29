"""From the carriage to a reflection. The camera moves back out of
the iris while the ship and the sun retain their course on the water."""
from graphics import *
import coastline as bay
import eyelid as eye
from wings import passage
@contextlib.contextmanager
def density(v,a):
 if a>=1.:
  yield v
  return
 v.c.saveLayerAlpha(None,max(0,round(255*a)))
 try:yield v
 finally:v.c.restore()
def go(p,a,b,lead=.387,trail=.421):
 return bay.drift((p-a)/(b-a),lead,trail)
class Seam:
 def __init__(self,guide,side,A,B,k=.0,ratio=.177,tw=.0):
  # Window in design pixels, local coordinates for the final lash brush.
  self.guide=guide;self.side=side;self.progress=k
  self.start=A
  self.goal=B
  self.ratio=ratio
  self.tw=tw
 def points(self,t):
  h=np.asarray(t)
  c=self.guide.k
  a=1.-h
  u=c[0]*a[...,None]**3+c[1]*(3*h*a*a)[...,None]+c[2]*(3*h*h*a)[...,None]+c[3]*h[...,None]**3
  v=np.stack((3*a*a,6*a*h,3*h*h),axis=-1)@np.diff(c,axis=0)
  x1,y1,k=self.goal
  pt=u*k+[x1,y1]
  diff=v*k
  x0,y0,w,b,r=self.start
  z=self.ratio
  d0=(b-r)+r*pi*.5
  vel=d0/z
  m=np.minimum(h,1-h)
  s=m*vel
  q=np.clip((s-b+r)/r,.0,.5*pi)
  X=np.where(m<z,w-r*(1.-np.cos(q)),(1.-2.*m)*(w-r)/(1.-2*z))
  X=np.where(h<.5,-X,X)
  Y=np.minimum(s,b-r)+r*np.sin(q)
  U=np.where(m<z,vel*np.sin(q),2*(w-r)/(1-2*z))
  V=np.where(h<.5,1.,-1.)*np.where(m<z,vel*np.cos(q),0.)
  p=np.stack([x0+X,y0+self.side*Y],-1)
  d=np.stack([U,self.side*V],-1)
  g=self.progress
  f=g+self.tw*g*(1.-g)*(2*h-1.)
  fd=2.*self.tw*g*(1.-g)
  E=p+(pt-p)*np.asarray(f)[...,None]
  D=d+(diff-d)*np.asarray(f)[...,None]+(pt-p)*fd
  D/=np.linalg.norm(D,axis=-1,keepdims=True)
  return E,D,D[...,::-1]*np.array([1.,-1.])

class Local:
 def __init__(self,path,h):
  self.path=path
  self.h=h
 def points(self,t):
  p,d,n=self.path.points(t)
  return (p-[638.,540.])/self.h,d,n

def light(t):
 # The compartment sheds its navy through the sky and sea inks.
 phase=go(t,.139,.877,.337,.391)
 for a,b,p,q in [(0.,.375,N,U),(.375,.721,U,J),(.721,.871,J,L),(.871,1.,L,C)]:
  if phase<=b:
   return mix(mix(N,C,phase),mix(p,q,(phase-a)/(b-a)),.795)
 return C

class Lens:
 def __init__(self,s,t,delta):
  self.t=t+49.914
  self.u=t
  self.s=s
  self.h=h=1.16+.15*res(t,0.,delta)
  self.closed,self.gaze,self.press=eye.resolve(t,False)
  self.q=q=bay.ride(t+3.29)
  self.up,self.down=eye.eyelids(self.closed,self.press)
  self.pose=m=go(s,.052,.84,.368,.491)
  self.trip=p=go(s,.091,.915,.286,.41)
  self.glass=1.-S(s,.046,.361)
  self.corners=S(s,.43,.76)
  self.lash=S(s,.227,.721)
  self.feel=S(s,.571,.875)
  self.water=S(s,.257,.749)
  self.sky=S(s,.303,.796)
  self.bright=S(s,.482,.759)
  self.hl=1.-S(s,.298,.571)
  self.rocks=1.-S(s,.214,.515)
  self.pier=1.-S(s,.166,.481)
  self.home=1.-S(s,.181,.414)
  self.letter=1.-S(self.t,49.495,49.665)
  # The radius of the cornea shrinks while its center follows the
  # two forming corners. Leave the wider white on her outside.
  i=go(s,.138,.915,.264,.467)
  rad=lerp(lerp(902.,207.5*h,i),902.*(207.5*h/902.)**i,.55)
  self.rad=rad*(1.+.038*event(s,.211,.603))
  self.place,xx,yy=eye.geometry(t,self.gaze)
  gx=638.+self.gaze*h;gy=540-23.*h
  mx=lerp(960.+q.drift,638.-10.*h,m)+.15*m*(1.-m)*780.*q.z
  mx+=(self.gaze+10.)*h*S(m)-6.83*event(s,.122,.72)
  direct=lerp(960.+q.drift,gx,p)
  self.cx=lerp(direct,mx,.79)
  self.cy=lerp(472.+q.bounce,gy,lerp(p,m,.79))
  # Share pan and tide. The deck, the waterline and the reflection
  # keep the same order all the way from the window to her iris.
  lead=.341*(self.cx-direct)
  self.sunx=lerp(q.disc[0],gx+self.place*h,p)+lead
  self.suny=lerp(q.disc[1],gy+53.*h,p)
  self.r=lerp(155.,61.2*h,p)
  self.sx=lerp(q.ferry[0],gx+xx*h,p)+lead
  self.sy=lerp(q.ferry[1],gy+yy*h,p)
  self.ship=lerp(1.,h*.34,p)
  self.horizon=lerp(513.,gy+90.*h,p)
  self.level=(self.sy-self.horizon)/(q.ferry[1]-513.)
  self.combo=lerp(1.,h*.41,p)
 def contours(self):
  q=self.q
  W=780.*q.z;H=371.*q.z
  r=lerp(85.*q.z,H*.974,S(self.s,.071,.616))
  frac=(H-r+r*pi*.5)/(2*(W+H-2*r+r*pi*.5))
  A=960.+q.drift,472.+q.bounce,W,H,r
  B=638.,540.,self.h
  a=Seam(self.up,-1,A,B,self.pose,frac,-.15)
  b=Seam(self.down,1,A,B,self.pose,frac,-.15)
  return a,b
 def image(self,v):
  x,y,r=self.cx,self.cy,self.rad
  v.dot(x,y,r,N)
  s=self.s
  with v.at():
   v.disc(x,y,r-2.5*self.h)
   self.land(v)
  v.dot(x,y,r,N,1.,lerp(5.1,11.*self.h,S(s,.42,.889)))
 def land(self,v):
  q=self.q;h=self.h;s=self.s;p=self.trip
  x,y,r=self.sunx,self.suny,self.r
  w=self.horizon
  day=self.sky
  ink=self.water
  z=self.rad/207.5
  cx,cy=self.cx,self.cy
  v.all(mix(L,U,day))
  v.dot(cx-6*z,cy+122*z,177*z,L)
  v.dot(cx,cy-16*z,123.5*z,mix(L,N,day))
  with v.at(960.+q.drift*(1.-p),472.+q.bounce*(1.-p),1.,q.cant*(1.-p)):
   v.c.translate(-960,-472)
   v.dot(x,y,r,R)
   if self.hl>.001:
    with density(v,self.hl):
     with v.at(x,y,self.combo):
      v.c.translate(-q.disc[0],-q.disc[1])
      bay.clouds_along_bay(v,q)
   if self.rocks>.001:
    with density(v,self.rocks):
     with v.at(x,w,self.combo):
      v.c.translate(-q.disc[0],-513)
      bay.island(v,q)
   v.box(-151.,w,2343.,1317.,mix(U,N,ink))
   if ink<.999:
    with density(v,1.-ink):
     with v.at(x,w,self.combo,0,self.level):
      v.c.translate(-q.disc[0],-513)
      bay.water(v,q)
   if ink>.001:
    v.line(-80,w,2004,w,L,lerp(2.,h*2.4,p),.8*ink)
    with density(v,ink):
     with v.at(x-self.place*h,w-90.*h,h):
      eye.ripples(v,self.u,self.place,L,C)
   if self.pier>.001:
    with density(v,self.pier):
     with v.at(x,w,self.combo):
      v.c.translate(-q.disc[0],-513.)
      bay.rock(v,q)
   eye.boatlight(v,self.u,self.sx,self.sy,self.ship,False)
   with v.at(1490.+316.*S(s,.075,.728),310.,lerp(1.,.625,p)):
    v.c.translate(-1490.,-310.)
    passage(v,q.u,911,337,1.04,N,163)
   if self.home>.001:
    with density(v,self.home):
     with v.at(0.,72.*S(s,.167,.429)):
      bay.moorings(v,q)
  if self.bright>.001:
   with v.at(cx,cy,z):
    eye.gleam(v,self.u,self.place,C)
    eye.shine(v,self.u,self.closed,C,False,self.bright,1.-S(self.t,49.904,50.157))
 def sides(self,v):
  q=self.q;s=self.s
  if s>=.246:return
  for d in (-1.,1.):
   x=960.+q.drift+d*(1670.*q.z+178.*S(s,.052,.242))
   y=472.+q.bounce
   z=q.z
   with v.at():
    v.clip(x-780*z,y-371*z,1560*z,742*z,85*z)
    with v.at(960.+q.drift,y,1.,q.cant):
     v.c.translate(-960,-472)
     bay.pane(v,q)
    with v.at(960.+q.drift,y,z):
     v.c.translate(-960,-472)
     bay.varnish(v,q)
   v.sq(x,y,1595.*z,777*z,C,102*z,1,3*z)
 def film(self,v):
  # Keep the original round rectangles while the stroke is transferred
  # to an analytic eyelid. The two outlines differ by subpixel coverage.
  hand=S(self.s,0.,.052)
  if hand<1.:
   bay.berth(v,self.q)
   if hand>0.:
    with density(v,hand):self.draw(v)
   return
  self.draw(v)
 def draw(self,v):
  q=self.q;s=self.s;h=self.h
  stops=[light(s+.086*(1.-2.*j/7.))for j in range(8)]
  if len(set(stops))==1:v.all(stops[0])
  else:
   painter=sk.Paint()
   ramp=sk.GradientShader.MakeLinear([sk.Point(1090.,0.),sk.Point(830.,1079.)],stops)
   painter.setShader(ramp)
   v.c.drawPaint(painter)
  if s>=.967:
   eye.lash(v,638.,540.,h,self.u)
   return
  a,b=self.contours()
  t=np.linspace(0.,1.,349)
  p,_,n=a.points(t);z,_,m=b.points(t[::-1])
  path=np.vstack([p,z])
  haze=1.-S(s,.036,.139)
  ink=S(s,.143,.377)*(1.-S(s,.48,.753))
  v.poly(path,N,lerp(7.,12.,sin(pi*s)),ink,True)
  self.sides(v)
  with v.at():
   v.clipshape(polygon(path))
   v.all(mix(C,0xFFFFFCF4,self.corners))
   self.image(v)
   if self.glass>.001:
    with density(v,self.glass):
     with v.at(960+q.drift,472+q.bounce,q.z):
      v.c.translate(-960,-472)
      bay.varnish(v,q)
  if haze>.001:
   normal=np.vstack([n,-m])
   v.poly(path+17.5*normal*q.z,C,3*q.z,haze,True)
  # The strap covers the enamel until the last of its white line has gone.
  grip=1.-S(s,.139,.361)
  if grip>.001:
   with density(v,grip):
    with v.at(960+q.drift,472+q.bounce,q.z):
     v.c.translate(-960,-472)
     bay.grips(v,q)
  if self.letter>.001:
   v.sing('view',960,966,101,[C,C,C,C,C,F,F],'m700',1.304,how='rise',lead=.167,amplitude=.437,a=self.letter)
  if self.lash>.001:
   with v.at(638.,540.,h):
    eye.lowerlid(v,Local(b,h),self.closed,N,self.lash)
    eye.upperlid(v,Local(a,h),self.closed,N,self.lash)
  if self.feel>.001:
   with v.at(638.,540.,h):
    eye.expression(v,self.closed,self.press,self.feel)
