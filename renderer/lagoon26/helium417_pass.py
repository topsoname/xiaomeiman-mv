"""#417. The front element passes into shade as the tiny beacon crosses the eye.
Work with the existing sight, four engraved lines, and concentric bands.
The lamp stays red. No filter ever touches the pad or white fur."""
from paper import sk,mix,op,N,C,J,L,R,S,lerp
import shutter, releaser, kitlook
from indicate import turn
from functools import wraps
def soft(x,a,b):
 t=min(1.,max(0.,(x-a)/(b-a)))
 return t*t*t*(10.+t*(-15.+6.*t))
def bow(t,a,b,c,d):return soft(t,a,b)*(1.-soft(t,c,d))
# enamel at the edges, engraving, ring line, near lens shade, exposure.
COOL=0xff203D64
class Trace:
 def __init__(self,v,n,d):
  self.v,self.n,self.d=v,n,d
 def __getattr__(self,k):return getattr(self.v,k)
 def sq(self,x,y,w,h,c,r=0.,a=1.,sw=0.):
  n=self.n;amount=self.d
  if x>130 and c==N:
   # Small enamel divider and the outside of the viewfinder.
   k=bow(n,36.82,43.41,51.29,57.7)
   # Blue skylight sweeps in off the upper corner first.
   plum=mix(L,0xff83aed9,.372)
   c=mix(c,plum,k*amount*(.839 if x<180 else .632))
  elif -264<=x<=-207 and w==6 and h==128:
   # The recessed flutes are in the shade of the near lip.
   k=bow(n,36.75,47.41,58.73,70.9)
   press=soft(x,-264.,-211.)
   a*=1.-amount*k*(.919+.079*press)
  self.v.sq(x,y,w,h,c,r,a,sw)
def tintcase(v,f,n,amount):
 if amount<.001:return
 # A cool interval behind the projecting front. Stay on the front fascia.
 with v.at():
  f.apply(v,.0)
  v.clip(-324.,-190.5,648.,381.,37.)
  b=sk.Paint()
  b.setShader(sk.GradientShader.MakeLinear([(-49.,-227.),(166.,83.)],
   [op(c,amount*w) for w,c in zip((0.,.17,.47,.89,1.),(L,J,0xff557BAB,0xff385681,COOL))],
   [0.,.174,.44,.773,1.]))
  v.c.drawPaint(b)
def tintlens(v,f,n,amount):
 if amount<.001:return
 # Each stop lies on the pupil's physical front glass.
 with v.at():
  f.apply(v,63.)
  b=sk.Paint(AntiAlias=True)
  b.setShader(sk.GradientShader.MakeLinear([(-63.,-202.),(133.,132.)],
   [op(c,amount*w)for w,c in zip((.44,.93,1.,.63,.299),(0xff587DA4,COOL,0xff314B73,0xff344F73,0xff7DA6D8))],
   [.0,.161,.388,.77,1.]))
  v.c.drawCircle(.0,16.,204.81,b)
class Reflect:
 # The small ivory ellipse is already clipped by the lid in kitlook.iris.
 # Use that ellipse in place; the warm highlight follows the existing star.
 def __init__(self,v,s,aperture,t):
  self.v,self.side,self.t=v,s,t
  self.base=3.22*aperture**.65
  self.count=0
 def __getattr__(self,k):return getattr(self.v,k)
 def oval(self,x,y,w,h,c,a=1.,sw=0.):
  v=self.v
  if abs(w-self.base)<.00005 and c==kitlook.GLOW:
   s=self.side
   n=self.t*60.-11100.
   import aureole as lamp
   target=lamp.CEN+lerp(lamp.R0,lamp.TRACK,S(self.t,185.753,185.978))*turn(lamp.THETA+lamp.orbit(self.t))
   m=v.c.getTotalMatrix()
   xy=m.mapXY(x+5.1*s,y-2.88)
   size=v.c.getBaseLayerSize().width()/1920.
   rel=target*size-complex(*xy)
   # View the source from the curved surface of the iris. Cancel the
   # mirroring of the eyelid but keep the light on the same side.
   p,_,_,u,*_=m.get9()
   axis=complex(p,u)*s
   rel/=axis
   rel/=max(1.,abs(rel))
   # The second white catchlight softly takes on the colour of
   # the bead, as the head rises out from behind one closed eyelid.
   # Keep the light until the pin takes over. Only the nearer iris
   # catches the whole shape. No stars are drawn on top of the face.
   delta=1.31 if s>0 else .0
   arrived=bow(n,47.62+delta,56.73+delta,65.21+delta,74.53)
   k=arrived*(1. if s<0 else .71)*.9
   travel=complex(1.791+1.625*rel.real,-.49+2.575*rel.imag)
   px=x+s*travel.real*k;py=y+travel.imag*k
   dr=bow(n,49.1,55.02,59.62,68.312) if s<0 else 0.
   v.oval(px,py,w*(1.+.103*k-.257*dr),h*(1.+.063*k-.312*dr),mix(c,0xffffbd53,k*.927),a,sw)
   if dr>.002:
    v.star(px,py,4.11*dr,0xffffd075,.948*dr,8.3*s)
   v.oval(px+.117*s,py-.243,1.49*k,1.61*k,0xfffffcf3,.872*k)
   self.count+=1
  else:v.oval(x,y,w,h,c,a,sw)
def install():
 if getattr(releaser,'_helium417',False):return
 lens,fascia,body,barrel,gate=releaser.lens,releaser.fascia,releaser.body,releaser.barrel,shutter.samples
 face=kitlook.face
 @wraps(face)
 def passer(v,*a,**k):
  n=v.t*60.-11100.
  if not 47.58<n<74.66:return face(v,*a,**k)
  old=k.get("liner",kitlook.iris)
  def light(v,s,slit,look,bliss):
   if slit<=.36:return old(v,s,slit,look,bliss)
   item=Reflect(v,s,min(slit,1.),v.t)
   old(item,s,slit,look,bliss)
   assert item.count==1,(n,s,slit,item.count)
  return face(v,*a,**{**k,"liner":light})
 kitlook.face=passer
 def shuttering(t):
  m,angle=gate(t)
  n=t*60.-11100.
  arc=.054*bow(n,36.45,43.6,68.16,74.58)*(.971-.687*bow(n,44.12,48.62,51.85,55.66)-.538*bow(n,57.37,60.8,63.31,65.18))
  if arc>.01:m=max(m,13)
  return m,angle+arc
 def silver(v,*a,**k):
  n=v.t*60.-11100.
  d=.753
  if 36.28<n<74.66:return fascia(Trace(v,n,d),*a,**k)
  return fascia(v,*a,**k)
 def enamel(v,f):
  body(v,f)
  n=v.t*60.-11100.
  tintcase(v,f,n,.162*bow(n,36.66,44.83,64.86,74.69))
 def chrome(v,f,*a,**kw):
  barrel(v,f,*a,**kw)
  n=v.t*60.-11100.
  tintlens(v,f,n,.165*bow(n,36.66,44.3,65.2,74.66))
 def stops(v,x,y,r,turn=0,aperture=.4,primary=N,light=C,accent=R,inner=None,core=1.,detail=1.):
  n=v.t*60.-11100.
  w=.443*bow(n,38.17,56.2,68.19,74.85)
  return lens(v,x,y,r,turn,aperture,primary,mix(light,N,w),accent,inner,core,detail)
 releaser.fascia,releaser.body,releaser.barrel,releaser.lens= silver,enamel,chrome,stops
 shutter.samples=shuttering
 releaser._helium417=True
