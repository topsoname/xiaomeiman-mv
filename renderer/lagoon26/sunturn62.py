"""Cel light on the short sleeves. Use the actual shoulder normals, forearm
occlusion and visible sun. The original ink and the opening stay in front."""
import linenwind44 as linen
from pathlib import Path
from paper import sat,S,lerp,shape,sk
from handlight import xy
import numpy as np,hashlib
from functools import lru_cache
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from scipy.interpolate import CubicSpline
root=Path(__file__).resolve().parent
d=root/'blender'
enabled=True

def sha(x):return hashlib.sha256(Path(x).read_bytes()).hexdigest()
@lru_cache(1)
def read():
 p=d/'HoneyCottonA-lustre.npz'
 assert sha(p)=='f81b5d9209ef0a6a1d63b7670ed0b997554e60b8f885eec5c26cb4030e76c5c5'
 with np.load(p,allow_pickle=False)as data:
  assert sha(d/'RiceCotton01-cap.npz')==data['surface'].item()
  assert sha(d/'LastFerry01-lens.npz')==data['lens'].item()
  assert data['error'][1]<.002
  g=gaussian_filter(data['G'].astype(float),sigma=(1.17,0,.68,.41,0),mode='nearest')
  n=data['frames']
  return CubicSpline(n,g,axis=0)
def edge(dist):
 d=np.clip(.5+dist/.357,.0,1.)
 b=d*d*(3.-2.*d)
 return gaussian_filter1d(b[:,1:-1].sum(axis=1)+.5*(b[:,0]+b[:,-1]),1.12,mode='nearest')
def roll(uv,a):
 a=np.zeros(15)+a
 b=np.minimum(a.astype(int),13);i=np.arange(15)
 return uv[i,b]+(uv[i,b+1]-uv[i,b])*(a-b)
def lift(p,w):
 return np.concatenate(([p[0]+(p[0]-p[1])*w],p,[p[-1]+(p[-1]-p[-2])*w]))
def brush(z,p,start=True):
 a=lift(p,1.)
 if start:z.moveTo(*xy(p[0]))
 else:z.lineTo(*xy(p[0]))
 for j in range(1,len(p)):
  c=a[j]+(a[j+1]-a[j-1])/6.
  e=a[j+1]-(a[j+2]-a[j])/6.
  z.cubicTo(*xy(c),*xy(e),*xy(a[j+1]))
def bande(v,a,b,c,h):
 if h<.0008:return
 q=sk.Path()
 brush(q,lift(a,.75))
 brush(q,lift(b,.75)[::-1],False)
 q.close()
 v.path(q,c,0,h)
def mat(sl):
 u=sl.a.g.t*60.;i=int(sl.a.s>0)
 g=read()(u)[i]
 uv=linen.gesture()[0](u)[i]
 X,Y,Z,L,T,V,N=np.moveaxis(g,2,0)
 # Latitude of the last illuminated fold and the lowest, blue return.
 # As the sleeve opens, the round hot spot thins out along the hem.
 warm=edge(.749*Z+.242*V+.627*L-.087*N+.058*T-.746)
 lower=14.-edge(-.764*Z+.146*(1.-V)+.084*N-.482)
 shadow=14.-edge(-.563*Z+.207*T+.235*(1.-V)-.224)
 return uv,g,warm,lower,shadow
def tint(v,sl):
 f=sl.a.g.t*60.
 if f<12349.005 or not enabled:return
 gain=S(f,12349.,12421.)
 uv,g,warm,low,shade=mat(sl)
 j=np.linspace(0.,1.,15)
 # Cuff stays a little less luminous where the fabric is doubled back.
 hem=np.clip((j-.675)/.171,.0,1.)
 hem=hem*hem*(3.-2.*hem)
 return butter(v,sl,uv,g,warm,low,shade,gain,j,hem)
def wash(v,p,gain):
 if enabled and gain>0.:v.path(p,0xfffbffff,0,.437*gain)
def butter(v,sl,uv,g,warm,low,shade,gain,j,hem):
 s=sl.a.s
 wash(v,sl.skin,gain)
 top=uv[:,0]-1.81*(uv[:,1]-uv[:,0])
 foot=uv[:,-1]+2.9*(uv[:,-1]-uv[:,-2])
 pale,sky,tone,fire,sa=.96,.476,0xffedba99,0xffffdf9d,0xffadbbe5
 # The upper light turns over the shoulder and tapers at the seam.
 rise=np.sin(np.pi*j)
 edge=np.maximum(.0,warm*(.78+.28*rise)*(1.-.34*hem))
 bend=np.clip(np.abs((j-(.671 if s<0 else .525))/.343),.0,1.)
 flare=(1.-bend**1.4)*.782
 eye=np.maximum(.0,edge*(.785-.247*rise)-.165*flare)
 drape=(g[5:10,2:6,5].mean()-.69)*2.7
 edge=np.clip(edge+.319*rise,.3,3.2)
 eye=np.maximum(0.,eye+.2*drape-.083)
 flare=flare*(.89+.53*(.5+drape))
 veil=roll(uv,edge+flare)
 line=roll(uv,eye)
 bande(v,top,veil,0xfffffff6,pale*gain)
 bande(v,top,line,fire,.75*gain)
 # One diagonal cast edge rests on the drawn compression fold.
 # Start from the root of the fold. Never paint a vertical patch onto
 # the torso. A thinner second shape lasts just inside the blue opening.
 p,q,r,w=linen.pattern(sl)[0][1]
 body=sl.join
 tip=sl.bottom
 kink=sl.u
 n=sl.n
 h=roll(uv,low+(.74-.42*rise))
 E=roll(uv,shade+(2.14-1.15*rise)) 
 c=shape(xy(body),xy(r),linen.A(lerp(r,q,.67),lerp(q,p,.388),p),
  linen.A(lerp(p,h[7],.53)-.12*(p-r),E[7]+.02*(p-r),h[9]-n*1.62),
  linen.A(h[11]-n*3.,h[13]-n*1.78,h[-1]+kink*21.),
  xy(tip+kink*21.-n*21.),xy(tip-n*21.),xy(foot[7]),xy(foot[2]),())
 v.path(c,tone,0,sky*gain)
 # Sunlight travels inside the flared cuff. The change in exposed
 # cloth shifts as the arm opens, never dividing the sleeve into stripes.
 contact=(1.-g[8:13,5:10,5]).mean()
 aa=.187
 push=(1.-contact)*8.3-2.13
 flag=1. if s>0 else -1.
 heel=h[11]+kink*4.-n*(3.+push+1.39*flag)
 cut=body+(h[5]-body)*.261-kink*.07-n*.54
 c2=shape(xy(cut),
  linen.A(lerp(body,h[5],.9)-n*(8.78+push),h[7]+n*(.78-1.61*flag),heel),
  linen.A(heel+kink*17.-n*1.1,h[13]+kink*9.-n*6.,h[14]-n*5.+kink*21.),
  xy(tip+kink*27.-n*30.),xy(foot[6]),xy(foot[2]),())
 v.path(c2,sa,0,gain*aa*(.618+contact*.71))
 # The seam is offset from the anatomical axis and tapers at the cap.
 a0=sl.top-kink*(lerp(51.,45.33,sl.r)-9.)+14.*n
 a1=sl.bottom-kink*(lerp(51.,45.33,sl.r)+1.)-9.*n
 m0=a0-kink*(sl.radius2*1.35+2.4)
 m1=a1-kink*(sl.radius2*1.51+7.4)
 cuff=shape(xy(a0),linen.A(m0,m1,a1),xy(sl.bottom+kink*38.-n*11.),xy(sl.top+kink*42.+n*30.),())
 with v.at():
  v.clipshape(cuff)
  v.path(sl.skin,0xfffffff8,0,.254*gain)
  a=uv[13,6]
  shade=shape(xy(a1),linen.A(m1,m0,a0),xy(sl.top+s*8.),xy(a),xy(tip),())
  v.path(shade,0xfff6e3c5,0,gain*.141)
class Light:
 def __init__(self,v,sl):self.v=v;self.sl=sl
 def __getattr__(self,k):return getattr(self.v,k)
 def path(self,p,c,sw=0.,a=1.):
  v=self.v
  v.path(p,c,sw,a)
  if p is self.sl.skin and not sw and c==linen.CLOTH:
   with v.at():
    v.clipshape(p)
    tint(v,self.sl)
def install():
 old=linen.draw
 if getattr(old,'_milk62',False):return
 assert old.__module__=='linenwind44'
 def sunlit(v,sl):
  return old(Light(v,sl)if sl.a.g.t>205.815 else v,sl)
 outer=linen.shirt
 class Blouse:
  def __init__(self,v,f):self.v=v;self.f=f
  def __getattr__(self,k):return getattr(self.v,k)
  def path(self,p,c,sw=0.,a=1.):
   self.v.path(p,c,sw,a)
   if not sw and c==linen.CLOTH:wash(self.v,p,S(self.f.g.t*60.,12349.,12421.))
 def shirt(v,f):return outer(Blouse(v,f),f)
 linen.shirt=shirt
 sunlit._milk62=True
 linen.draw=sunlit
