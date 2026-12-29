"""The last sunlight on the pier. Use the same boards in both views.
The card and the print's sky stay intact. The cast never extends onto paper.
"""
from paper import *
import hashlib,numpy as np,wharf,floatlight
from relay import pool
from mooring38 import gradient
from pathlib import Path
from functools import lru_cache
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Wood:
 blue:float=.88
 rim:float=.768
 tail:float=.949
 pearl:float=.72
 water:float=.675
 light:float=.816
 def set(self,**kw):return replace(self,**kw)
enamel=Wood()
sig='bbb89252b8f4370be0762be5a627c8bec08703ef1a5ba79e3175d10535cd9006'
@lru_cache(None)
def stored():
 p=Path(__file__).parent/'blender'/'MeasuredGlass38-obstruction.npz'
 assert hashlib.sha256(p.read_bytes()).hexdigest()==sig
 with np.load(p) as o:
  assert o['stride']==1 and o['field'].shape==(991,96,240,2)
  return o['record'],o['field']
def choose(t):
 data,shade=stored()
 f=sat((t*60.-3311.75)/247.5)*990.
 i=min(int(f),989);q=f-i
 return data[i]+q*(data[i+1]-data[i]),shade[i]*(1.-q)+shade[i+1]*q
def shadow(v,p,f,d,a):
 if d.tail<.0001:return
 # One clipping edge for the stringer and its shadow. Step up to the much
 # smaller occlusion near the palm as the end turns above the last board.
 top=p(0.,955.,-239.)[1]
 bottom=p(0.,1054.,84.)[1]
 with v.at():
  v.clip(542.,top,480.,bottom-top)
  strength=np.square(f.astype('f')*(1./255.))*(1./1.025)
  val=np.clip((strength[:,:,0]*.67+strength[:,:,1]*.33)*a*d.tail*1.24,0.,1.)
  pix=np.empty((96,240,4),'uint8')
  pix[:,:,:3]=(6,21,61)
  pix[:,:,3]=np.rint(val*255.)
  image=sk.Image.frombytes(pix.tobytes(),(240,96),sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kUnpremul_AlphaType)
  v.c.drawImageRect(image,rect4(542.,890.,480.,192.),sampler('linear'))
class Landing:
 def __init__(self,s,v,lo,hi,d):
  self.s=s;self.v=v;self.lo=lo;self.hi=hi;self.d=d
  self.p=s.uv
  self.u=v.t-55.034
  self.row,self.shade=choose(v.t)
  self.sun=self.row[4:7]
  self.light=S(-self.sun[1],.003,.052)
  self.a=S(v.t,55.268,55.427)*(1.-S(v.t,59.173,59.301))
 def post(self,x,back):
  p=self.p;v=self.v;s=self.s;d=self.d
  z=-125. if back else 88.
  s.block(v,x,x+81.,1004.,711.,z,z-92.,N,0xff295091,D)
  start,end=1106.,1715.
  X=x if x>s.camera[0] else x+81.
  side=1. if X==x else -1.
  face=[p(x,start,z),p(x+81.,start,z),p(x+81.,end,z),p(x,end,z)]
  edge=[p(X,start,z),p(X,start,z-92.),p(X,end,z-92.),p(X,end,z)]
  a=self.a*(.729 if back else 1.)
  with v.at():
   v.clipshape(polygon(face))
   gradient(v,face,face[0],face[-1],[0xff0d1b3c,0xff203b6b,0xff193058,0xff213860],[0.,.27,.69,1.],a*d.blue)
   v.line(*p(X+side*9.,start,z),*p(X+side*9.,end,z),0xff527696,3.11,a*d.blue*.631)
   v.line(*p(X+side*73.,start,z),*p(X+side*73.,end,z),0xff0c1934,6.87,a*d.blue*.543)
   for j,u,l in ((21.,1136.,178.),(36.,1344.,174.),(60.,1194.,111.)):
    v.line(*p(X+side*j,u,z),*p(X+side*j,u+l,z),0xff597eae,2.9,a*d.rim*.436)
  gradient(v,edge,edge[0],edge[3],[0xff0f1d40,0xff3464a2,0xff2e5793,0xff1b3667],[0.,.23,.51,1.],a*d.blue)
  # One long reflected plane, with a soft change as water ripples to the left.
  with v.at():
   v.clipshape(polygon(edge))
   u=1261.+73.*sin(2.02*self.u+X*.002)
   pool(v,*p(X,u,z-27.),57.,183.,0xff74b5f0,a*d.water*.397)
   v.line(*p(X,start,z-2.4),*p(X,end,z-2.4),0xff8dbbe1,3.26,a*d.rim*.757)
 def board(self):
  p=self.p;d=self.d;v=self.v;s=self.s;a=self.a
  lo,hi=self.lo,self.hi
  def batten(x0,x1,y,h,z,c,inner):
   s.block(v,x0,x1,y,h,z,c,N,N,D)
   q=[p(x0,y,z),p(x1,y,z),p(x1,y+h,z),p(x0,y+h,z)]
   gradient(v,q,q[0],q[3],[0xff0e1c39,0xff244274 if inner else 0xff1a335e,0xff1a305a,0xff101f42],[0.,.54,.866,1.],d.blue*a)
   v.line(*p(x0,y+h-5.,z),*p(x1,y+h-5.,z),0xff375484,3.64,a*d.rim*.732)
   if inner:
    near=x0 if x0>s.camera[0] else x1
    v.line(*p(near,y,z),*p(near,y+h,z),0xff416697,5.6,a*d.rim*.542)
  batten(lo+57.,hi-57.,990.,64.,84.,1.,False)
  for x in (lo+103.,hi-203.):
   batten(x-22.,x+102.,991.,115.,115.,-227.,True)
   for j in (-1.,1.):
    X=x+40.+23.*j
    u,y=p(X,1027.,117.)
    v.dot(u+1.,y+2.,9.21,0xff0b1a39,d.pearl*a)
    v.dot(u,y,7.,mix(L,0xff6486b1,a*d.pearl))
    v.arc(u,y,5.98,209.,105.,0xffc9e7ff,2.2,d.pearl*a)
    v.dot(u-2.1,y-3.6,2.4,0xffffe7c4,a*d.pearl*(.49+.38*self.light))
  s.block(v,lo,hi,955.,44.,136.,-239.,N,J,D)
  q=[p(lo,955.,136.),p(hi,955.,136.),p(hi,999.,136.),p(lo,999.,136.)]
  gradient(v,q,q[0],q[3],[0xff4673a1,0xff2a4775,0xff213b67,0xff1a2a4d],[.0,.171,.732,1.],a*d.blue)
  v.line(*p(lo,997.,136.),*p(hi,997.,136.),0xff0f1c38,3.47,a*d.blue)
  for z in (-121.,-13.,94.):
   v.line(*p(lo,955.,z),*p(hi,955.,z),0xff295091,3.2)
  v.line(*q[0],*q[1],C,3.8)
  floatlight.wood(s,v,lo,hi)
  # Golden light only touches the top plane. Gentle Fresnel at its seaward edge.
  deck=[p(lo,955.,-239.),p(hi,955.,-239.),q[1],q[0]]
  with v.at():
   v.clipshape(polygon(deck))
   gradient(v,deck,deck[0],deck[-1],[0xffc7eeff,0xff729fde,0xff4375a5,0xff5d96d3],[.0,.14,.81,1.],.351*a*d.blue)
   xx=float(self.row[1]+self.sun[0]*(self.row[3]+112.))
   pool(v,*p(xx,955.,-134.),536.,114.,0xffffefca,(.415+.383*self.light)*d.light*a)
   v.line(*deck[0],*deck[1],0xfffff4cf,4.9,a*d.light*.721)
   for z in (-121.,-13.,94.):
    v.line(*p(lo,955.,z-5.),*p(hi,955.,z-5.),0xff4d81b1,4.31,d.rim*a*.639)
    v.line(*p(lo,955.,z+5.),*p(hi,955.,z+5.),0xffe9f9ff,4.52,d.rim*a*.876)
   pool(v,*p(369.,955.,32.),543.,52.,0xff152955,.671*a*d.blue)
   pool(v,*p(737.,955.,33.),227.,64.,0xff193365,.708*a*d.blue)
  shadow(v,p,self.shade,d,a)
 def draw(self):
  for x in (self.lo+103.,self.hi-203.):
   self.post(x,True)
   self.post(x,False)
  self.board()
def install():
 if getattr(wharf.Seat.bench,'_cedar',False):return
 base=wharf.Seat.bench
 def bench(s,v,lo=-558,hi=1428):
  if s.night or not 55.284<v.t<59.315 or not enamel or (lo,hi)!=(-558,1428):
   return base(s,v,lo,hi)
  assert abs(s.camera[2]-choose_cam(v.t)[3])<.003
  Landing(s,v,lo,hi,enamel).draw()
 def choose_cam(t):
  data,_=stored();f=(t*60.-3311.75)*4.
  i=int(f);f=f-i
  return (1.-f)*data[i]+f*data[i+1]
 bench._cedar=True
 wharf.Seat.bench=bench
