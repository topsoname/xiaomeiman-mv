"""Print in colour over a registered Blender pass. No gloss on the type.
Four projected extremities give the original analytical four-cusp curve.
A few adjacent marks on each wake are lit by the one overhead source."""
import sugarglass32 as s
from sugarglass32 import *
from dolphin32 import sea
@dataclass(frozen=True)
class Paint(Prism):
 cool:float=.0
 bright:float=.0
 silk:float=.0
 solar:float=.0
 brace:float=.0
 star2:float=.0
 tail:float=.0
 warm:float=.0
pilot,treatment=s.tests[4]
basal=Paint(**vars(treatment))
tests=[(pilot,bs)for bs in [
 basal,
 basal.mod(foam=.605,arc=.80,cool=.32,bright=.65,silk=.45,solar=.60,brace=.44,star2=.098,tail=.27,warm=.3),
 basal.mod(foam=.462,arc=.87,cool=.54,bright=.85,silk=.74,solar=.79,brace=.82,star2=.172,tail=.52,warm=.74),
 basal.mod(foam=.632,arc=.67,cool=.248,bright=.77,silk=.59,solar=.54,brace=.58,star2=.19,tail=.45,warm=.56),
 basal.mod(foam=.562,arc=.69,cool=.5,bright=.86,silk=.88,solar=.31,brace=.22,star2=.123,tail=.48,warm=.79),
 basal.mod(foam=.624,arc=.54,cool=.31,bright=.913,silk=.71,solar=.46,brace=.53,star2=.212,tail=.724,warm=.37),
 basal.mod(foam=.59,arc=.49,cool=.394,bright=.91,silk=.399,solar=.70,brace=.623,star2=.17,tail=.41,warm=.64)]]
def edge(v,tips,ink,a,stretch=1.):
 if a<=.00001:return
 origin=tips.mean(0)
 vectors=(tips-origin)*stretch
 points=[tuple(origin+vectors[0])]
 for i in range(4):
  A=vectors[i];B=vectors[(i+1)%4]
  points.append((*tuple(origin+.24*A+.12*B),*tuple(origin+.12*A+.24*B),*tuple(origin+B)))
 points.append(())
 v.curve(points,ink,0,a)
def lift(v,m,j,i,p):
 t=v.t
 b=wave.selected[0][1]
 start,end,*_=anchors(j,p)
 # Restore the old analytical tangents at the joins. Their positions
 # have to be exact even inside the subframe samples of the shutter.
 if min(t-start,end-t)<.018:return s.lift(v,m,j,i,p)
 tips=sea(t).tips[j-3]
 x,y=tips.mean(0)
 r,thin,theta,alpha,col,dot,z=form(t,j,p)
 k=glint.rise(v)
 f=S(t,start,end)
 X,ys,Z=local(m,t,x)
 span=Z*m.sb
 depth=ys-y
 inside=S(t,start,start+.03)*(1.-S(t,end-.024,end))
 engage=inside*S(depth,-span-r*.61,-span*.419)*(1.-S(depth,span*.19,span+r*.421))
 polish=S(t,start+.018,start+.031)*(1.-S(t,end-.031,end-.018))
 shore=polish*S(t,on_water(j,p)-.095,on_water(j,p)-.024)*(1.-S(t,on_water(j,p)+.018,end))*inside
 tide=b.tail*shore*(1.-engage)
 ink=mix(col,0xfffb7837,b.amber*(engage+.421*tide))
 ink=mix(ink,0xffea6129,polish*b.warm*engage*(.48 if j==4 else .185))
 alpha=lerp(alpha,1.,engage+tide)
 size=1.+(b.star2 if j==4 else .0)*shore
 with v.at():
  v.clipshape(polygon(m.silhouette(jar.INNER)))
  glint.suspended(v,m,x,y,jar.LAYOUT[i][2],(1.-f)*alpha,i,k)
  if p.flare*z>.00001:pool(v,x,y,r*1.81,r*1.74,glint.WARM,p.flare*z)
  if engage*b.glint>.0001:v.star(x,y,r*1.17,C,b.glint*engage,theta,thin)
  if b.brace*engage*polish>.001:
   edge(v,tips,0xfffff7db,engage*polish*b.brace,stretch=size+3.35/r)
  edge(v,tips,ink,alpha,stretch=size)
  v.dot(x,y,dot*(1.+b.core*engage)*size,C,alpha)
class Pulse(s.Pulse):
 def __init__(self,m,t,j,p,b):
  super().__init__(m,t,j,p,b)
  self.chart=sea(t)
 def data(self,x,z):return self.chart(np.asarray(x)+self.cx,z)
 def surface(self,x,z):return self.data(x,z)[...,:2]
 def highlight(self,v,x,z,h,w):
  if h<.001:return
  data=self.data(x,z)
  # A compact reflected strip in the sloping flanks of the release,
  # compressing to a bright line towards the camera.
  c=np.maximum(.0,data[:,2:]@np.array([-.559,.73,.392]))
  q=np.maximum(.0,(c-.678)/.322)
  k=np.sin(np.linspace(.0,pi,len(c)))**.59
  thickness=(.18+.82*q*q)*w*k
  d=np.gradient(data[:,:2],axis=0)
  norm=np.column_stack((-d[:,1],d[:,0]))
  norm*=((thickness/np.maximum(.001,np.linalg.norm(norm,axis=1))))[:,None]
  a=data[:,:2]
  v.poly(np.vstack((a+norm,(a-norm)[::-1])),WH,0,h*(.36+.64*q.max()),True)
 def paint(self,v):
  b=self.b;l=self.L;e=self.envelope;k=self.speed
  if b.cool:
   if l>.001:
    u=np.linspace(-1.54,1.54,63)
    rim=self.surface(u*self.sw,(.855-.11*u)*self.sw)
    skirt=self.surface(u*self.sw,self.sw*(2.65-.31*u*u))
    v.poly(np.vstack((rim,skirt[::-1])),0xff5089dc,0,l*b.cool*.851,True)
   if e>.001:
    r=self.wet+.33*self.width
    a=np.linspace(.301+.143*k,2.913-.21*k,84)
    inner=self.surface(r*np.cos(a),r*np.sin(a))
    m=r+self.width*.91*np.sin(np.linspace(.0,pi,len(a)))**.65
    outer=self.surface(m*np.cos(a),m*np.sin(a))
    v.poly(np.vstack((outer,inner[::-1])),0xff4675c0,0,e*b.cool,True)
  super().paint(v)
  if l>.001 and b.bright:
   u=np.linspace(-1.8,.295,42)
   self.highlight(v,u*self.sw,self.sw*(.362+.123*u),b.bright*l,3.97)
  if e>.001 and b.silk:
   a=np.linspace(1.758+.12*k,3.266-.223*k,48)
   r=self.wet-.178*self.width
   self.highlight(v,r*np.cos(a),r*np.sin(a),b.silk*e,3.93)
  if b.solar and e>.001:
   x,y=self.surface((.72+.48*k)*self.wet,.56*self.wet)
   q=b.solar*e*(1.-S(self.age,.116,.22))
   pool(v,x,y,22.,8.32,0xffffce5f,.519*q)
   v.oval(x,y,12.37,4.17,0xffffefa4,.93*q)
def start(style):
 wave.Pulse=Pulse
 actors.lift=lift
 controller(style)
def install():start(tests[2])
