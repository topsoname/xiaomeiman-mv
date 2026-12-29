"""Fold the visible crest away before the returning ring meets it.
All the small arcs touch the water, including both sides of the tail."""
import luster32 as film
from luster32 import *
@dataclass(frozen=True)
class Ink(Paint):
 front:float=.51
 foot:float=2.15
 dip:float=.69
 stroke:float=1.
 rip:float=.75
 rim:float=.593
 opacity:float=.52
 side:float=.0
 dim:float=.65
formula=Ink(**vars(film.tests[5][1]))
tests=[(pilot,t)for t in [
 formula,
 formula.mod(cool=.442,bright=.823,front=.79,foot=2.52,dip=.92,stroke=1.09,rip=.87,dim=.47,opacity=.71,rim=.837,arc=.73,side=.155),
 formula.mod(cool=.426,bright=.912,front=.69,foot=2.02,dip=.756,stroke=1.16,rip=.92,dim=.49,opacity=.751,rim=.889,arc=.796,side=.26),
 formula.mod(cool=.49,bright=.87,front=.57,foot=2.87,dip=.61,stroke=1.27,rip=.852,dim=.46,opacity=.63,rim=.92,arc=.85,side=.24),
 formula.mod(cool=.31,bright=.79,front=.58,foot=2.39,dip=.77,stroke=1.32,rip=.713,dim=.58,opacity=.83,rim=.821,arc=.747,side=.14),
 formula.mod(cool=.333,bright=.87,front=.513,foot=2.01,dip=.78,stroke=1.24,rip=.89,dim=.62,opacity=.709,rim=.807,arc=.82,side=.325)]]
def strip(v,p,w,col,a,f=.539):
 if a<.001:return
 d=np.gradient(p,axis=0)
 tangent=np.column_stack((-d[:,1],d[:,0]))
 fall=np.maximum(0.,np.sin(np.linspace(.0,pi,len(d))))**f
 tangent*=((.5*w*fall)/np.maximum(.01,np.linalg.norm(d,axis=1)))[:,None]
 v.poly(np.vstack((p+tangent,(p-tangent)[::-1])),col,0,a,True)
class Crest(film.Pulse):
 def segment(self,v,r,k,a,b,w,col,alpha,sw=.0):
  phi=np.linspace(a,b,59)
  rad=r+np.sin(np.linspace(.0,pi,59))*sw
  p=self.surface(rad*np.cos(phi),rad*np.sin(phi))
  strip(v,p,w,col,alpha)
 def paint(self,v):
  l=self.L;e=self.envelope;b=self.b;k=self.speed
  x,y=self.surface(.0,.0)
  w=b.crest*b.stroke*(1.051-.255*k)
  # Damp the returning wake before the next star passes through it.
  ring=e*(1.-b.dim*S(self.age,.132,.221))
  rad=self.wet+.417*self.width
  if ring>.0005:
   # The thin underside is blue, with two gaps just below the front.
   for a,c,m in ((.237+.326*k,1.662+.38*k,.98),(2.184+.391*k,2.897,.67)):
    self.segment(v,rad+.522*self.width,k,a,c,b.rip*8.42,0xff3b73cc,ring*b.cool*m,.66)
  if l>.0001:
   pool(v,x,y,54.,27.,0xffffc25f,b.lens*l*.724)
   pool(v,x,y,26.,12.,C,b.lens*l*.916)
   u=np.linspace(-1.,1.,73)
   xs=1.735*self.sw*u
   bow=np.maximum(.0,1.-u*u)**b.front
   z0=(.08-.139*u)*self.sw
   z1=self.sw*(b.foot*bow-.17*u*bow)*(.679+.321*l)+z0
   upper=self.surface(xs,z0)
   lower=self.surface(xs,z1)
   mid=self.surface(xs,z0+(z1-z0)*(.412-.036*u))
   # A small triangular shadow that slims to nothing at either end.
   v.poly(np.vstack((upper,lower[::-1])),0xff4e8ed9,0,b.cool*l*b.dip,True)
   v.poly(np.vstack((upper,mid[::-1])),0xffeefaff,0,b.opacity*l,True)
   v.poly(np.vstack((upper[:48],lower[47::-1])),C,0,b.side*l,True)
   strip(v,upper[:49],5.85,C,b.foam*l)
   strip(v,upper[36:],4.55,0xffffe1a2,b.foam*l)
   strip(v,lower[19:67],3.22,0xfffffacb,b.rim*l*.764)
   u=np.linspace(-1.74,.278,52)
   self.highlight(v,u*self.sw,self.sw*(.26+.107*u),b.bright*l,4.33)
  if self.snap>.001:
   self.segment(v,1.492*self.sw,k,3.426,5.961,4.39,0xff6593dc,b.inner*self.snap*.673)
   self.segment(v,1.201*self.sw,k,.553,2.743,3.56,C,b.inner*self.snap*.934)
  if ring>.0001:
   for a,c,g,amount,f in [(.121+.245*k,1.543+.233*k,WH,1.,1.031),
          (1.912+.245*k,3.109-.161*k,C,.93,.947),
          (3.315,4.725-.406*k,C,.77,.859),
          (4.923+.21*k,6.094,0xffffdf88,.971,.943)]:
    self.segment(v,rad,k,a,c,w*f,g,ring*b.arc*amount)
   phi=np.linspace(1.904+.114*k,3.155-.175*k,43)
   radius=self.wet-.105*self.width
   self.highlight(v,radius*np.cos(phi),radius*np.sin(phi),b.silk*ring,3.57)
   xx,yy=self.surface((.725+.436*k)*self.wet,.571*self.wet)
   q=b.solar*ring*(1.-S(self.age,.12,.217))
   pool(v,xx,yy,20.,9.,0xffffd373,.511*q)
   self.segment(v,rad,k,.17+.15*k,1.183,w*1.35,0xffffebac,.957*q)
def start(style):
 wave.Pulse=Crest
 actors.lift=film.lift
 controller(style)
def install():start(tests[3])
