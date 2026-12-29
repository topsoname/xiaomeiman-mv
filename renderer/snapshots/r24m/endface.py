"""The smile and the breath of the hair. The V under the chin is on the
neck layer; the jaw, lashes, cheeks and ears turn about the upper spine."""
from kindwind import *
import stagebody as st
from stagebody import smooth
DARK=0xff152645
SKIN=0xfffff0df
INK=0xff162647
PIN=723.4+180.2j
def cel():return imagefile('stillwind')
def extract(v,img):
 # Stop the plate under the inked lower jaw, before the peach shadow
 # of the old pose. The new shadow follows the skull on the neck plane.
 v.clipshape(shape((535.,-5.),(1289.,-5.),(1289.,454.),(951.,454.),
   (945.1,405.9),(933.8,416.6,918.,430.,906.,432.5),
   (897.,435.,871.,424.65,846.8,415.95),
   (846.8,454.),(535.,454.),()))
 op=sk.Paint(AntiAlias=True)
 op.setColorFilter(sk.ColorFilters.Matrix([
    1.016,.0,.0,.0,-.002, .0,1.013,.0,0.,.003,
    .0,.0,1.018,.0,.0,.0,.0,.0,1.013,-.002]))
 v.c.drawImage(img,0.,0.,sampler('linear'),op)
@lru_cache(1)
def source():return st.matte(cel(),extract)
def per(x):return np.exp(-x*x)
def loc(x,y,c,d,a,b):return per((x-c)/a)*per((y-d)/b)
def plateau(x,a,b,c,d):return smooth(x,a,b)*smooth(x,d,c)
class Scalp:
 def __init__(self,x,y):
  # Separate planes of the head, from the ear to the tip of the nose.
  self.x=x;self.y=y
  X=x-898.;Y=y-270.
  hair=1.-plateau(x,685.,784.,970.,1056.)*plateau(y,111.,245.,442.,465.)
  z=27.+74.*per(np.hypot((X+13.)/178.,(Y-10.)/188.))
  z+=17.*loc(x,y,886.,312.,45.,39.)
  z-=43.1*plateau(y,294.,427.,501.,562.)*hair
  z-=18.6*plateau(y,-117.,-15.,89.,221.)
  self.face=inverse(X,y,z)
  self.yawright=smooth(x,985.,1210.)
  self.drift=xy0=np.maximum(x-993.,.0)
  self.dist=np.maximum(x-999.,.0)
  self.lower=smooth(y,203.,409.)
  self.far=smooth(x,745.,563.)*smooth(y,102.,372.)
  self.bob=smooth(x,961.,1134.)*smooth(y,297.,427.)
  self.side=plateau(x,1006.,1094.,1238.,1316.)*smooth(y,257.,45.)
  self.loose=loc(x,y,794.,378.,37.,44.)
  self.lefttip=smooth(y,316.,436.)*plateau(x,626.,701.,793.,837.)
  self.top=smooth(y,129.,5.)
  self.bangs=plateau(x,817.,853.,943.,975.)*plateau(y,148.,236.,303.,358.)
  self.mouth=plateau(x,835.,862.,928.,959.)*plateau(y,323.,343.,366.,401.)
  self.center=x-895.1
  self.eye=loc(x,y,806.,300.,56.,22.)+loc(x,y,944.,266.,55.,24.)
  self.cheek=loc(x,y,822.,323.,34.,30.)+loc(x,y,944.,302.,34.,24.)
  self.brow=loc(x,y,800.,248.,59.,29.)+loc(x,y,931.,208.,55.,28.)
  self.clip=loc(x,y,723.,178.,58.,69.)
 def place(self,g):
  p=self.face.copy()
  x=self.x;y=self.y
  t=g.t
  power=air(t)
  a,b,c,d,e,k=power[:6]-.36
  m,n,r,s=power[6:10]
  # Long strands sweep from the crown. Integrate the tangent, rather
  # than scaling a silhouette. The phase delay grows toward each tip.
  l=np.arange(0.,312.,3.)
  gust=np.interp(l,[.0,68.,146.,216.,312.],[b,c,d,e,e])
  phi=(t-204.173)*7.4-.0186*l
  torque=(-13.72*gust+2.7*np.sin(phi)-1.92*g.up)*smooth(l,.0,179.)
  mid=np.deg2rad(.5*(torque[:-1]+torque[1:]))
  path=3.*np.cumsum(np.r_[0.,np.exp(1.j*mid)])
  h=np.interp(self.dist,l,path)
  drift=h-self.dist
  p[...,0]+=drift.real
  p[...,1]+=drift.imag
  p[...,2]+=self.yawright*(18.3*d+9.4*np.sin(.0187*y+.023*x-5.61*t))
  w0=7.39*t-.024*x+.01*y
  w1=5.69*t-.0274*x+.016*y
  # The low curl, crown spring and fringe have shorter, independent arcs.
  p[...,0]+=(6.8*d+1.4*np.sin(w1))*self.far+(6.82*e+2.33*np.cos(w0))*self.bob
  p[...,1]+=self.far*(9.36*d+.33*r+2.41*np.cos(w0))-(9.47*e+4.27*np.cos(w0))*self.bob
  p[...,0]+=self.loose*(3.63*a+1.11*np.cos(w1))+self.lefttip*(7.4*d+1.9*np.sin(w1))
  p[...,1]-=self.lefttip*(3.69*c+2.15*np.sin(w0))+.98*self.loose*n
  p[...,0]+=self.side*(3.5*e+2.37*np.sin(w0))
  p[...,1]-=self.side*(11.47*d+3.16*np.cos(w1))
  p[...,0]+=self.top*(4.2*a+1.344*np.cos(w0))+self.bangs*(3.4*b+.34*n+1.02*np.sin(w1))
  p[...,1]-=self.top*(4.67*a+1.335*np.sin(w0))+self.bangs*(2.4*c+.87*np.sin(w0))
  # Keep both lip corners attached, lengthening the faint ink breaks
  # as her breath subsides. The cheeks lift the eyelash line separately.
  sm=SMILE(t)
  dt=sm-.57
  p[...,0]+=self.mouth*(self.center*.329*dt)
  p[...,1]+=self.mouth*(2.78*dt-.00679*dt*self.center**2-.17*dt*self.center)
  p[...,1]-=self.eye*(2.42*dt-.65*g.hold)+self.cheek*(4.86*dt+.64*g.breath)
  p[...,1]+=self.brow*(2.31*g.hold-3.21*g.up-.85*g.breath)
  p[...,2]+=self.cheek*(3.13*dt)
  return g.head(p)
@lru_cache(120)
def basis(z):return Scalp(z.real,z.imag)
def locate(g,z):return camera(basis(z).place(g))
class Head(Scalp):
 def __init__(self,step):
  self.coord,self.faces=st.active_grid((550,0,1281,455),step,np.asarray(source())[...,3])
  self.uv=[sk.Point(*p)for p in self.coord.tolist()]
  self.idx=self.faces.ravel().tolist()
  self.refarea=st.Material.area(self,self.coord)
  Scalp.__init__(self,*self.coord.T)
 def draw(self,v,g,tex=None):
  xy=camera(self.place(g))
  points=[sk.Point(z.real,z.imag)for z in xy]
  grid=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,points,self.uv,None,self.idx)
  paint=sk.Paint(AntiAlias=True)
  if tex is None:tex=source()
  paint.setShader(tex.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sampler('linear')))
  v.c.drawVertices(grid,paint,sk.BlendMode.kModulate)
@lru_cache(3)
def scalp(step=5.04):return Head(step)
def throat(g):
 r=g.rib
 p=lambda x,y,z=21.:camera(r(vec(x,y,z)))
 q=lambda x,y,z=18.:camera(g.head(vec(x,y,z)))
 def C(u,v,w):return *xy(u),*xy(v),*xy(w)
 return shape(xy(p(-102.,493.)),C(p(-40.,469.),q(-48.,476.),q(-52.,374.)),
     xy(q(46.,361.)),C(q(47.,462.),p(44.,466.),p(93.,490.)),
     xy(p(132.,539.)),xy(p(.0,619.)),xy(p(-141.,546.)),())
def underjaw(v,g):
 p=throat(g)
 v.path(p,SKIN)
 with v.at():
  v.clipshape(p)
  a=locate(g,846.+410.j)
  b=locate(g,903.+428.j)
  c=locate(g,953.+392.j)
  h=16.13-8.34*g.up+2.42*g.hold
  # Shadow and neck are separate from the hair. It shortens as the
  # face tips up into the sun, leaving a pale rim above the collar.
  v.curve([xy(a-39.-35.j),xy(c+33.-42.j),
   (*xy(c+6.+8.j),*xy(b+17.+h*1.j),*xy(b+h*1.j)),
   (*xy(b-13.+h*1.j),*xy(a-28.+2.j),*xy(a-39.-35.j))],0xfff6d5bd)
 v.path(p,INK,2.69)
def act(v,g):
 underjaw(v,g)
 scalp().draw(v,g)
