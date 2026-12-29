"""A single folded hull opens underneath two rising decks. All surfaces use the
two live projections. Local coordinates belong to the moving paper model.
"""
import numpy as np
from copy import copy
from math import sin,cos
from indicate import turn,xy
from paper import C,R,N,L,P,S,mix
import skiff as old
import lampboat
import port217_pass as link
def pts(arr):
 return np.stack((arr.real,arr.imag),axis=-1)
def seq(v,a,c,sw=.0,alpha=1.,closed=True):
 if alpha<=1./625.:return
 v.poly(pts(a),c,sw,alpha,closed)
def screen(f):
 t=f/60.-163.01+.702
 r=2.48*cos(4.72*t+.163)-.814*sin(1.782*t)
 b=lampboat.Board(192.291+t,21.-17.4*S(t,0.,3.4),7.21+.775*cos(3.1*t))
 return b,turn(r)
def base(a,b,q):
 return a+(b-a)*q
def arc(path):
 # Horizontal reversal in the shot changes the winding of the two rings.
 l=path.real.argmin();r=path.real.argmax();count=len(path)
 k=np.arange(l,r+1+(count if r<l else 0))%count
 h=np.arange(l,r-1-(count if r>l else 0),-1)%count
 return path[k],path[h]
def abscissa(z):
 return (z.real-z.real[0])/(z.real[-1]-z.real[0])
def hull(h,n,centre,k,rail):
 b,r=screen(n)
 _,scale=link._view(n,.0j)
 # Every registered spar point is already in both camera spaces.
 ferrule=complex(*b.pt(24.,-123.,0.))
 pin=(rail-centre)/k+complex(h.x,h.horizon)
 def q(shape):
  z=np.array([complex(*b.pt(*w)) for w in shape])
  return pin-(.343*scale/k)*((z-ferrule)*r).conjugate()
 top,back=arc(q(lampboat.ring(1.,-32.,97.,23.,.77,-4.)))
 bottom=arc(q(lampboat.ring(-3.,4.,74.,16.,.81,-.5)))[0]
 red1=arc(q(lampboat.ring(.75,-23.,92.,21.8,.81,-3.)))[0]
 red2=arc(q(lampboat.ring(.36,-17.,88.,20.,.83,-2.3)))[0]
 blend=arc(q(lampboat.ring(-2.,-.46,77.,17.,.80,-.5)))[0]
 return top,back,bottom,red1,red2,blend,scale/k*.343
def bend(A,F,B,z,l):
 q=abscissa(z)
 k=(F.real-A.real)/(B.real-A.real)
 u=np.sort(np.r_[q,k])
 src=np.interp(u,[0.,k,1.],[A,F,B])
 return base(src,np.interp(u,q,z),l),u
def band(a,u):
 q=abscissa(a)
 return np.r_[np.interp(u,q,a),a[q>u]]
class Keel(old.Skiff):
 def inside(self,v):
  self.left=A=(-450.,-89.,.0)
  self.F=F=(-91.,-27.,-154.)
  self.H=H=(-91.,-27.,154.)
  self.right=B=(445.,-89.,.0)
  self.lo=(-211.,93.,-87.)
  self.hi=(211.,93.,-87.)
  z,b,d,_,_,_,_=self.plates
  k=self.amount
  a,t,e,h=(self.at(*u)for u in (A,F,B,H))
  self.front,self.t=bend(a,t,e,z,k)
  self.rear,_=bend(a,h,e,b,k)
  self.foot=base(base(self.at(*self.lo),self.at(*self.hi),abscissa(d)),d,k)
  self.mid=np.argmin(abs(self.t-(t.real-a.real)/(e.real-a.real)))
  level=S(k,.24,1.)
  seq(v,np.r_[self.rear,self.front[::-1]],mix(N,C,level))
  seq(v,self.rear,mix(old.MN,C,level))
  seq(v,self.rear,L,3.2*self.z,1.-level,False)
 def outside(self,v):
  front,t,foot=self.front,self.t,self.foot
  top,back,bottom,rt,rb,low,width=self.plates
  m=self.mid;k=self.amount
  body=np.r_[front,foot[::-1]]
  seq(v,body,C)
  seq(v,np.r_[front[:m+1],foot[::-1]],mix(L,C,S(k,.33,1.)))
  Q=t[m]+(1.-t[m])*.34
  h=np.r_[np.interp(Q,t,front),front[t>Q],foot[-1]]
  seq(v,h,old.X,alpha=1.-S(k,.0,.9))
  seq(v,front,C,3.*self.z,1.,False)
  u=self.at(*self.F);b=self.at(*self.right)
  d=np.interp([t[m],Q,Q+.49*(1.-Q)],t,front)
  seq(v,d,0xffd09163,2.91*self.z,.78*(1.-S(k,.0,.7)),False)
  seq(v,foot,L,4.35*self.z,1.-S(k,.14,1.),False)
  # The two printed dashes run together in the straightened vermilion stripe.
  q=S(k,.04,1.)
  lead=.769*(1.-q)
  def trim(line,z):
   line=band(line,lead)
   src=base(base(self.at(*self.F),self.at(*self.right),.67),self.at(*self.hi),.103)
   return base(src+.13*(line-line[0]) + 1j*z*3.1*self.z,line,q)
  aa=trim(rt,-1.)
  bb=trim(rb,+1.)
  g=S(k,.035,.58)
  if g<1.:
   q0=base(np.array(self.F),np.array(self.right),.34)
   tag=base(q0,np.array(self.right),.51)
   dx=.895*tag+.105*np.array(self.hi)
   self.polygon(v,[dx,dx+[21.,-3.,6.]],R,5.85*self.z,1.-g)
   self.polygon(v,[dx+[33.,-5.,10.],dx+[42.,-6.,12.]],R,5.85*self.z,1.-g)
  with v.at():
   v.clipshape(old.polygon(pts(body)))
   seq(v,np.r_[aa,bb[::-1]],R,alpha=g*(.76+.24*q))
  seq(v,body,N,2.53*width,S(k,.34,.988))
  seq(v,np.r_[low,bottom[::-1]],N,alpha=S(k,.91,1.))
  # The ears retreat behind this moving edge, not yesterday's crease.
  # Keel.outside is the last thing before deckhand.under in this cut.
  if k>.01:
   # Never clip down through an ear. The new gunwale approaches the old line from below.
   flange=np.r_[front+(-1.12+57.*(1.-S(k,.01,.209)))*1j*self.z,front[-1]-1930.j,front[0]-1930.j]
   v.clipshape(old.polygon(pts(flange)))

# Actor
native_sail=link._sail
native_cabin=lampboat.Board.cabin
native_rise=link._rise
def assemble(f):
 a,b,c,d,j,k,inset,width=9781.21,9788.89,9784.8,9792.27,9785.51,9793.74,7.5,2.01
 low=25.2*(1.-S(f,a,b))
 top=low+22.3*(1.-S(f,c,d))
 chimney=low+39.3*(1.-S(f,j,k))
 return low,top,chimney,inset,width
def row(b,v,lift,y1,z,row,n,x,y):
 with v.at():
  v.c.concat(b.plane(z))
  if row:
   # Keep the rising window jambs behind the lower deck's roof.
   v.clip(-128.,-168.,256.,111.6+y1)
  for j in range(n):
   g=S(b.t,192.543+.061*(n-j)-.026*row,192.682+.061*(n-j)-.026*row)
   xx=x+(15.1 if not row else 15.5)*j
   v.sq(xx,y+lift,10.6,11.6,N,2.4)
   if g>.002:
    v.sq(xx,y+lift,8.3,8.95,mix(N,P,g),1.59)
  x0,x1=(-71.4,61.)if not row else(-35.4,49.)
  v.sq((x0+x1)*.5,y+lift-11.6,x1-x0,3.8,N,1.7)
def house(b,v):
 f=v.t*60.
 if f<9774.95 or f>=9794.08:return native_cabin(b,v)
 lo,up,stack,_,_=assemble(f)
 with v.at():
  v.clip(-160.,-178.,320.,158.)
  if up>.001:
   v.line(*b.pt(24.,-84.+up+5.*S(up,.0,3.),0.),*b.pt(24.,-86.,0.),C,5.85)
   v.line(*b.pt(24.,-79.+up,0.),*b.pt(24.,-79.,0.),N,3.05)
  b.box(v,-69.,58.,-56.+lo,-31.+lo,18.)
  # Keep the cabin floor and funnel rim on the moving roof of the salon.
  # The order and polygons are those of Board.cabin at full height.
  chute=copy(b)
  def lift(x,y,z):
   head=min(-55.+lo,-94.5+stack+(y+94.5))
   return b.pt(x,head,z)
  chute.pt=lift
  chute.stack(v)
  b.box(v,-31.,44.,min(-56.+lo,-78.+up),-56.+lo,14.)
  row(b,v,lo,-31.,18.,0,8,-58.5,-44.)
  row(b,v,up,lo,14.,1,4,-16.2,-66.)
def water(v,amount,skiff,ferry,bounds,pts,fac,y):
 # Same fold at the hull. Outside the gunwale the returning ship
 # draws its own wake, a little later as the foam moves astern.
 f=60.*v.t
 x=pts[0][0]-.091*fac+5.74*fac
 if f<=9778.25 or f>=9789. or amount<=.0001 or amount>=.9999:
  return native_rise(v,amount,skiff,ferry,bounds,pts)
 start,span,travel,extent,blur=9778.67,7.84,1.98,28.64,6.74
 sk=old.sk
 b=sk.BlendMode
 grad=sk.GradientShader.MakeLinear
 def line(a,z,colors,ts):
  return grad([(x+fac*a,y),(x+fac*(a+.8*(z-a)),y+.4*fac*(z-a))],colors,ts)
 Gate=grad(pts,[0xffffffff,0x00ffffff])
 body=line(extent,extent+blur,[0x00ffffff,0xffffffff],[.0,1.])
 # Small overlap so fine spray has no jump on any shutter sample.
 def val(h):return int(round(255.*S(f,start+h*travel,start+span+h*travel)))<<24|0xffffff
 jet=line(extent,78.,[val(h/5.)for h in range(6)],[h/5. for h in range(6)])
 blend=sk.Shaders.Blend
 swap=blend(b.kPlus,blend(b.kDstOut,Gate,body),blend(b.kDstIn,jet,body))
 q=S(f,9778.25,9779.4)*(1.-S(f,9788.47,9789.))
 field=sk.Shaders.Lerp(q,Gate,swap)if q<1. else swap
 with v.at():
  v.clip(*bounds)
  v.c.saveLayer(None,None)
  skiff()
  v.c.drawPaint(sk.Paint(Shader=field,BlendMode=b.kDstOut))
  v.c.saveLayer(None,sk.Paint(BlendMode=b.kPlus))
  ferry()
  v.c.drawPaint(sk.Paint(Shader=field,BlendMode=b.kDstIn))
  v.end();v.end()
def moving(v,amount,skiff,ferry,bounds,pts):
 n=60.*v.t
 if not (9778.<n<9795.):return native_rise(v,amount,skiff,ferry,bounds,pts)
 a,b=pts
 x=(a[0]+b[0])*.5;y=(a[1]+b[1])*.5;d=(a[1]-b[1])*.5
 meter=d*.343/6.87
 fac=d/6.87
 p=y-(40.-111.*amount)*fac
 lo,up,stack,add,width=assemble(n)
 tip=max(56.-lo,78.-up,94.5-stack)
 c=S(n,9780.5,9785.)*(1.-S(n,9791.,9794.95))
 y=base(y,p-(tip+add)*meter,c)
 d=base(d,fac*width,S(n,9780.,9784.)*(1.-S(n,9790.,9795.)))
 return water(v,amount,skiff,ferry,bounds,[(x+.091*d,y+d),(x-.091*d,y-d)],fac,p)

def paint(v,a,n):
 cloth=link.cloth
 # At this time the sheet is a single tied triangle. Carry the printed
 # flower in its tangent frame as the two loops slide down the spar.
 p=cloth.polyline(a,3,cloth.keys(3),27)
 v.poly(p,C)
 if abs(a.jac(.78,.03,3))<.001:return
 with v.at():
  v.clipshape(old.polygon(p))
  cloth.selvage(v,cloth.Patch(a,3))
  x,y,r,tilt,b=cloth.dye(a)
  e=.001
  center=.92-.06*b;side=.623-.135*b
  u=(a.map(center+e,side)-a.map(center-e,side))/(2.*cloth.W*e)
  w=(a.map(center,side+e)-a.map(center,side-e))/(cloth.H*e)
  ex=complex(*u)/a.scale
  ey=complex(*w)/a.scale
  ratio=ey*ex.conjugate()/max(.001,abs(ex))
  q=S(n,9776.67,9782.8)
  size=base(1.,min(1.04,abs(ex)),q)
  height=base(1.,max(.028,min(1.,abs(ratio.imag))),q)
  if b>.01:
   x0,y0=a.map(.92,.623)
   v.curve([(x0,y0),(x0-9*b*size,y0-25*b*height,x,y)],cloth.J,4.2*a.scale*max(.18,height),b)
   v.dot(x0,y0,5.*a.scale*b*max(.18,height),P,b)
  with v.at(x,y,r/34.,tilt):
   v.c.concat(old.sk.Matrix.MakeAll(size,q*ratio.real,0.,0.,height,0.,0.,0.,1.))
   v.dot(-55.,2.,4.6,R)
   v.flower(0.,0.,34.,R,C,14.+26*b)
class Rigger(link._Jib):
 def __init__(self,v,fold,series,slip):
  super().__init__(v,fold,series)
  n,k,z,tilt=series
  b,r=screen(n)
  level=link._view(n,0j)[1]
  mul=-.343*level/(k*z*turn(tilt))
  top=complex(*b.pt(24.,-123.,0.))
  def peg(y):
   return 16.-576.j+mul*((complex(*b.pt(24.,y,0.))-top)*r).conjugate()
  self.peg=peg
  self.m=abs(mul)
  self.blend=S(n,9779.4,9784.89)
  self.slip=slip
  self.serial=0
 def line(self,*args,**kw):
  self.serial+=1
  if self.serial>2:return self.v.line(*args,**kw)
  if self.blend<=.0:return self.v.line(*args,**kw)
  if self.serial==2:return
  m,q,at=self.m,self.blend,self.peg
  a=base(16.+34.j,at(-20.),q);b=base(16.-576.j,at(-121.),q)
  w=base(16.,5.85*m,q)
  self.v.line(*xy(a),*xy(b),N,w,1.-q)
  self.v.line(*xy(base(11.-69.j,a,q)),*xy(base(11.-562.j,b,q)),C,base(5.,5.85*m,q))
  if q>.0001:self.v.line(*xy(a),*xy(b),N,3.05*m*max(.075,q),S(q,0.,.071))
 def poly(self,row,*args,**kw):
  super().poly(row,*args,**kw)
  if self.slip>0.:
   self.v.c.translate(22.,-88.)
   self.v.c.scale(1.-.13*self.slip,1.-.885*self.slip)
   self.v.c.translate(-22.,88.)
def draw(v,boat,origin,k,pole,fold,n):
 args=(v,boat,origin,k,pole,fold,n)
 if n<=9775.47 or n>=9796.:return native_sail(*args)
 if n>=9776.61:return fold_hull(*args)
 # The paper edge is still stationary. Hand AA over before its curve
 # moves, so there is no translucent copy of a moving hull.
 w=S(n,9775.47,9776.61)
 if w<.000001:return native_sail(*args)
 if w>.999999:return fold_hull(*args)
 v.c.saveLayer(None,None)
 v.c.saveLayerAlpha(None,round(255.*(1.-w)))
 native_sail(*args)
 v.end()
 pen=old.sk.Paint(BlendMode=old.sk.BlendMode.kPlus)
 pen.setAlpha(round(255.*w))
 v.c.saveLayer(None,pen)
 fold_hull(*args)
 v.end()
 v.end()
def fold_hull(v,boat,origin,k,pole,fold,n):
 a,b=9776.61,9784.39
 h=Keel.__new__(Keel);h.__dict__.update(vars(boat))
 h.amount=S(n,a,b);h.plates=hull(h,n,origin,k,pole)
 x,y,z,tilt,u=h.boat
 mast=(pole.real-origin.real)/k-(z*turn(tilt)*(16.-576.j)).real
 h.boat=h.x+mast,y,z,tilt,u
 link._lower(h,n)
 a0,b0=9778.64,9785.22
 slip=S(n,a0,b0)
 turnx=base(1.06*S(fold,.01,1.),1.537,slip)
 turny=.19*S(fold)*(1.-slip)
 def loops(v):
  drop=cos(turnx)
  with v.at(h.boat[0],y,z,tilt):
   for peg in (-466.,-204.):
    row=-103.+(peg+103.)*drop
    v.line(-27.,row,16.,row,N,4.)
    v.line(12.,row,22.,row,R,7.)
    v.dot(-26.,row,5.65,P)
 h.ferrule=loops
 native=h.mast
 h.mast=lambda cv:native(Rigger(cv,S(fold,.02,1.),(n,k,z,tilt),slip))
 cloth=link.cloth
 with v.at(*xy(origin),k):
  v.c.translate(-h.x,-h.horizon)
  link.shore.brine.vessel(v,h)
  a=cloth.Sheet(h.u,h.boat)
  if fold>0.:
   a.ribbon=a.ribbon.real+1j*a.ribbon.imag*(1.-S(fold,.1,1.))
   hinge=np.array([0.,.5*cloth.H,0.])
   rot=cloth.spin(0,turnx)@cloth.spin(1,turny)
   a.pivot+=a.scale*(a.view@(hinge-rot@hinge))
   a.view=a.view@rot
  paint(v,a,n)
def install():
 link._sail=draw
 link._rise=moving
 lampboat.Board.cabin=house
