"""The passenger before the close-up. Both images of the glass follow
the calibrated, moving carriage, with the hand and temple at different
distances. The sea remains in focus behind the face. The nearest posts
soften briefly when a real sun glint hands off to the reflected iris.
"""
from paper import *
from indicate import xy
import numpy as np,hashlib
from functools import lru_cache
from dataclasses import dataclass
from math import exp,sin,cos,radians
import baypose as bp,baylight as b,stagebody as body
import rollingglass as rr,coastline as sea
from relay import pool,ray,wavelet

home=Path(__file__).parent
folder=home/'blender'
BEGIN=2834.6
END=2954.52
@dataclass(frozen=True)
class Sheet:
 x:float=1499.
 y:float=799.
 size:float=.617
 gap:float=.513
 gain:float=.578
 light:float=.416
 soften:float=.44
 sun:float=.436
 t0:float=48.41
 focus:float=2.74
 shade:float=.259
 window:float=.107
 sizepin:float=.65
 candle:float=.59
 lightstep:float=.838

A=Sheet()
def curve(v,p0,p1,spots,cl=N,mode=None):
 p=sk.Paint(AntiAlias=True)
 p.setShader(sk.GradientShader.MakeLinear([sk.Point(*xy(t))for t in (p0,p1)],
   [op(cl,k) for u,k in spots],[u for u,k in spots]))
 if mode:p.setBlendMode(mode)
 v.c.drawPaint(p)

@lru_cache(1)
def guide():
 path=folder/'Coach261.npz'
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='6b66bbc06e10ac9cb4965262d1051631a108c16672615742b1379458828abbf3'
 with np.load(path)as data:
  return {x:np.array(data[x],copy=True)for x in data}
def initial(A):
 C=guide()
 d=C['camera'][60,2]
 fac=1.+A.gap/d
 center=np.array([(A.x-960.)*fac/584.,(472.-A.y)*fac/584.,A.gap])
 D=np.array([0.,0.,-d])
 return center,D,fac*A.size/584.
class Rail:
 def __init__(self,f,A):
  C=guide()
  t=f-C['frame'][0];i=int(t);dt=t-i
  assert 1<=i<=len(C['frame'])-3
  def moment(n):
   a,b,c,d=C[n][i-1:i+3]
   return b+.5*dt*((c-a)+dt*(2*a-5*b+4*c-d+dt*(3*b-3*c+d-a)))
  self.t=f
  self.scale=A
  self.mom=moment
  self.dir=moment('sun')
  self.cp=moment('camera')
  self.rot=moment('rotation')@C['rotation'][60].T
  self.center,self.virtual,self.u=initial(A)
  self.origin=self.coord(np.array([269.,958.,242.]))
  self.g=bp.Pose(18.845+.917*(f/60.-A.t0),amplitude=.176)
 def coord(self,p):
  # Off-axis inverse projection into the pose camera, with its axis
  # shifted to the seat. Maintain pressure about the planted elbow.
  screen=(p-[body.AX,body.AY,0.])*[self.u,-self.u,0.]
  t=1.-p[...,2:3]/body.FOCAL
  return self.virtual+(self.center-self.virtual)*t+screen
 def wave(self,p):
  w=self.coord(p)
  return (w-self.origin)@self.rot.T+self.origin
 def tex(self,x,y):return self.wave(bp.landmark(x,y).place(self.g))
 def view(self,p,n='near'):
  H=self.mom(n)
  uv=p@H[:,:3].T+H[:,3]
  return uv[...,:2]/uv[...,2:3]
 def knot(self,x,y):return complex(*self.view(self.tex(x,y)))
 def beamdist(self,p):
  w=self.dir
  h=p+(-.084-p[...,2:3])/w[2]*w
  return h[...,0]-.216*h[...,1]-self.mom('beam')-self.scale.window
 def painted(self,p):
  d=self.beamdist(p)
  side=np.exp(-(d/.161)**2)
  bar=np.exp(-(d/.047)**2)
  A=self.scale
  main=1.-A.shade*(1.-side*.721-bar*.277)
  def plate(x):return np.uint32(np.rint(255.*np.clip(x,.0,1.)))
  return ((np.uint32(255)<<24)|(plate(main+.025*side)<<16)|
       (plate(.828*main+.123+.028*side)<<8)|plate(.738*main+.274-.18*side)).tolist()

def ink(v,g,cel,points,colors,coat):
 material=bp.profile(g.t)
 tex=material.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sampler('linear'))
 brush=sk.Paint(pm(C));brush.setShader(tex)
 pts=[sk.Point(x,y)for x,y in points.tolist()]
 mesh=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,pts,cel.uv,colors,cel.idx)
 if coat<1.:
  brush.setAlphaf(float(coat))
 v.c.drawVertices(mesh,brush,sk.BlendMode.kModulate)

def cues(A,f):
 k=S(f,2834.6,2882.5)*(1.-S(f,2917.,2954.52))
 focus=S(f,2854.5,2890.2)*(1.-S(f,2911.7,2944.66))
 return k,focus

def ripple(v,q,rig,A,target):
 # Locate the last real sparkle (x0+66,550) relative to the glass,
 # not the printed coordinates of the sea.
 f=rig.t
 if f<2854. or f>2908.:return
 pl=rr.layers(f/60.,q,1.)
 x,y,z,cx,cy,w=rr.aperture(pl,q,1.)
 H=rr.transform(pl["glass"]);rev=sk.Matrix();assert H.invert(rev)
 reach=66.+9.*sin(q.u*3.1+1.164)
 a=radians(q.cant)
 sea=complex(x,y)+z*complex(reach,550.-q.disc[1])*complex(cos(a),sin(a))
 orig=complex(*rev.mapXY(*xy(sea)))+960.+472.j
 u=S(f,2860.6,2892.75)
 pos=lerp(orig,target,u)+1j*sin(pi*u)*7.81
 strength=event(f,2859.4,36.9)**.58

 pool(v,*xy(pos),63.,12.,0xffffca83,.441*strength*A.lightstep)
 wavelet(v,*xy(pos),18.+26.*strength,3.27,C,strength*A.lightstep)
 ray(v,*xy(pos),12.1*strength,A.lightstep*strength,2.,.92)
def highlight(v,q,rig,A,k):
 t=rig.g.t
 sx,sy,rw,rh,angle=b.MODELS['lean',0].spots[0]
 x=sx+b.GAZE[0](t)*.81
 y=sy+b.GAZE[1](t)*.86
 pos=rig.tex(x,y)
 blink=S(rig.g.close,.457,.045)
 a=A.candle*k*exp(-(float(rig.beamdist(pos))/.092)**2)*blink
 p=complex(*rig.view(pos))
 ripple(v,q,rig,A,p)
 if a>.001:
  pool(v,*xy(p),27.,20.,0xffffdf9b,a*.355)
  ray(v,*xy(p),14.6*(a/A.candle)**.524,a,9.,.844)
 flower=rig.tex(711.46,231.61)
 d=float(rig.beamdist(flower))
 p=complex(*rig.view(flower))
 h=exp(-(d/.102)**2)
 if h>.001:
  pool(v,*xy(p),51.,42.,0xffff9f74,A.sizepin*h*.42*k)
  pool(v,*xy(p),19.,17.,0xfffff3c9,A.sizepin*h*.734*k)
  v.dot(*xy(p),6.21,0xfffff3cd,h*k*A.sizepin)
def ride(v,q,A,f):
 k,fx=cues(A,f)
 if k<.0001:return
 rig=Rail(f,A)
 eye=rig.knot(502.,312.)
 side=A.light*k
 center=eye+39.+64.j
 axis=875.+237.j
 curve(v,center-.852*axis,center+.517*axis,[(0.,.0),(.208,.018*side),
         (.438,.204*side),(.631,side*.819),(.901,side),(1.,side)],0xff15294a)
 layer=sk.Paint(AntiAlias=True)
 layer.setAlphaf(float(k*A.gain))
 blur=A.soften+1.8*(1.-fx)
 layer.setImageFilter(sk.ImageFilters.Blur(blur,blur))
 v.c.saveLayer(None,layer)
 cel=bp.lady(8.5)
 world=rig.wave(cel.place(rig.g))
 col=rig.painted(world)
 ink(v,rig.g,cel,rig.view(world),col,1.)
 ink(v,rig.g,cel,rig.view(world,'far'),col,.14)
 curve(v,eye-374.j,eye+409.j,[(0.,.0),(.24,.511),(.35,.896),(.459,1.),
       (.551,.955),(.707,A.sun),(.88,.12),(1.,.0)],WH,sk.BlendMode.kDstIn)
 v.end()
 highlight(v,q,rig,A,k)

def install():
 old=sea.varnish
 posts=sea.moorings
 def varnish(v,q,*args,**kw):
  f=v.t*60.
  if BEGIN<f<END:ride(v,q,A,f)
  return old(v,q,*args,**kw)
 def focus(v,q,*args,**kw):
  f=v.t*60.
  if BEGIN<f<END:
   blur=A.focus*cues(A,f)[1]
   if blur>.12:
    layer=sk.Paint(AntiAlias=True)
    layer.setImageFilter(sk.ImageFilters.Blur(blur,blur,sk.TileMode.kClamp))
    v.c.saveLayer(None,layer)
    posts(v,q,*args,**kw)
    v.end()
    return
  return posts(v,q,*args,**kw)
 sea.varnish=varnish
 sea.moorings=focus
