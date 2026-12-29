"""A hand in evening light. Expose the painted edge, palm, distal plane and
thenar curve independently. Keep the skin under both the creases and the ink.
Exposure is evaluated against the posed fingers and the same projected disc as
the reel of the sleeves. No full-frame glow or stroke erosion.
"""
from pathlib import Path
from math import sqrt
from functools import lru_cache
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import CubicSpline
import hashlib
import handlight as pen
import whitesail as sail
from paper import S,sat,sk,shape,lerp,pm
from relay import tint
from indicate import xy
folder=Path(__file__).parent/'blender'
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
@lru_cache(1)
def sample():
 f=folder/'StillGold01-light.npz'
 assert sha(f)=='7a56936de608e79463addcb7da3ced26ac7746113dd1fd180edb09c8cb3efc90'
 with np.load(f)as a:
  assert a['reg'].item()<.001
  assert sha(folder/'PalmAir01-joints.npz')==a['guide'].item()
  p=gaussian_filter1d(a['power'].astype('d'),2.69,axis=0,mode='nearest')
  return CubicSpline(a['frames'],p)
# fingertip, light inside finger, flat band along the sun, forearm, palm
settings={
 'A':(.30,.29,.41,.44,.0),
 'B':(.72,.48,.77,.74,.4),
 'C':(.68,.73,.92,.85,.57),
 'D':(.365,.67,.42,.21,.18),
 'E':(.73,.18,.22,.0,.21),
 'F':(.45,.48,.72,.54,.25),
 'G':(.39,.61,.87,.69,.32),
 'H':(.55,.63,.84,.756,.403),
 'I':(.62,.65,.81,.681,.452),
 'J':(.44,.47,.72,.562,.288),
 'K':(.59,.542,.75,.651,.363),
 'L':(.505,.641,.81,.762,.342),
 'M':(.596,.639,.75,.687,.33)}
key='C'
def gradient(v,st,en,col,a):
 if a<=.0006:return
 p=sk.Paint(AntiAlias=True)
 p.setShader(sk.GradientShader.MakeLinear([xy(st),xy(en)],
  [tint(c,a*b)for t,c,b in col],[t for t,c,b in col]))
 v.c.drawPaint(p)
def flush(v,u,r,pal,k):
 if k<=.001:return
 stamp=sk.Paint(AntiAlias=True)
 stamp.setShader(sk.GradientShader.MakeRadial(xy(u),r,
     [tint(c,k*amount)for b,c,amount in pal],[b for b,c,amount in pal]))
 v.c.drawCircle(u.real,u.imag,r,stamp)
def shade(v,ink,w,opts,k,which=0):
 tip,digit,rim,arm,base=opts
 a=ink.a;side=a.s
 e=pen.camera(a.elbow);h=pen.camera(a.wrist);u=pen.direction(h-e)
 G=pen.camera(a.at(59.,.0,4.))
 arc=pen.camera(a.at(57.,-20.,10.))
 if arm:
  with v.at():
   # Seaward plane rises to the inside of the elbow and tapers at the heel.
   p=sk.Path(ink.full)
   p.offset(.38*side,9.9+3.*sat(w[0,-1,1]))
   v.clipshape(p,True)
   gradient(v,e-33.*u,h+u*75.,
     [(.0,0xfff0b698,.0),(.184,0xfff9bc75,.37),(.487,0xffffd280,.72),
      (.75,0xffffd779,.85),(.96,0xffffbd8d,.29),(1.,0xfff4987b,.0)],k*arm)
 if base:
  flush(v,arc,83.,[(0.,0xffffa170,.66),(.31,0xffffb16d,.54),(.69,0xfffdba76,.33),(1.,0xffff9e79,.0)],k*base)
 if key in ('H','I','J','K','L','M'):
  from afterglow228 import bounce
  bounce(v,ink,k,*dict(H=(.546,.0),I=(.71,.699),J=(.79,.245),K=(.65,.776),L=(.56,.0),M=(.71,.398))[key])
 for j in (which,):
  f=ink.d[j]
  passing=w[j]
  T=sat(.074+1.15*passing[-1,1])
  F=sat(.14+passing[1,1]*1.17)
  ax=f.axis[-1];r=float(f.r[-1])
  end=f.points[-1];root=f.points[0]
  # The tip lies nearer the lens. Avoid bleeding the warm plane of the
  # thumb onto the palm or into the gaps between neighbouring fingers.
  with v.at():
   v.clipshape(f.path)
   # The next proximal fill will supply its own exposure.
   if digit:
    gradient(v,root,end+ax*r,
     [(.0,0xfffd9767,.0),(.41,0xffffc391,.12),(.72,0xfff59c73,.44),
      (.91,0xfff59479,.52),(1.,0xffff9065,.62)],k*digit*F)
   if tip:
    flush(v,end+ax*2.1,r*2.85,
     [(.0,0xffff8859,.83),(.21,0xffff946a,.78),(.46,0xffffa16e,.63),
      (.78,0xffffb16d,.18),(1.,0xffffa785,.0)],k*tip*T)
   if rim and j<3:
    # Upper band follows the light-facing side of each moving pad.
    e0=f.side[-1]
    p=sk.Path(ink.full)
    p.offset(*xy((3.+2.6*T)*e0))
    v.clipshape(p,True)
    gradient(v,f.points[1],end+ax*r,
     [(.0,0xffffddb0,.0),(.31,0xffffefa4,.94),(.81,0xffffefb1,1.),(1.,0xffffbe7c,.65)],k*rim*T)
class Pad:
 def __init__(self,v,ink,w,opts,k):
  self.v=v;self.ink=ink;self.w=w;self.opts=opts;self.k=k
  self.d={id(a.path):j for j,a in enumerate(ink.d)}
 def __getattr__(self,k):return getattr(self.v,k)
 def path(self,p,c,sw=0.,a=1.):
  self.v.path(p,c,sw,a)
  if sw or c!=pen.SKIN or id(p) not in self.d:return
  with self.v.at():
   self.v.clipshape(p)
   shade(self.v,self.ink,self.w,self.opts,self.k,self.d[id(p)])
def install():
 cls=sail.Eased
 if getattr(cls,'_dawn228',False):return
 class Sun(cls):
  _dawn228=True
  def ink(self,v):
   n=self.a.g.t*60.
   if key and 12439.4<n<12853.:
    w=sample()(n)[int(self.a.s>0)]
    opts=settings[key]
    if key in ('H','I','J','K','L','M'):
     from afterglow228 import softlight
     opts=softlight(self,opts)
    k=S(n,12440.,12504.)
    with v.at():
     v.clipshape(self.full)
     shade(v,self,w,opts,k)
    v=Pad(v,self,w,opts,k)
   return super().ink(v)
 sail.Eased=Sun
