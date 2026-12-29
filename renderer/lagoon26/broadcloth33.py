"""A reflected path on two staggered swells. Both the hem and the reflection
use the same Blender camera in world space. Edge lines are re-inked in
curves, and a few white strokes appear only on turning planes.
"""
from paper import *
import sateen33 as dye
import hn_heat as sea
import hn_linen as cotton
from clothesline import contour
from dataclasses import dataclass,replace
import hashlib
base=Path(__file__).resolve().parent
data=base/'blender'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(None)
def reel():
 path=data/'Mistral02-swell.npz'
 assert sha(path)=='8c893265a67926431ef08da10a1f15748caab0182164fa6d033649c3c02f215f'
 with np.load(path,allow_pickle=False)as q:
  assert q['base']==sha(data/'Mistral01-daily.npz')
  assert q['lens']==2070. and q['verification'][0]<.00025
  assert q['verification'][1]<.004
  return q['water'],q['cotton'],q['lamp']
def interpolation(bank,t):
 x=max(1.,min(t*60.-4474.,len(bank)-2.00004))
 j=floor(x);r=x-j
 if r<1.e-8:return bank[j].astype(float)
 a,b,c,d=bank[j-1:j+3].astype(float)
 return b+.5*r*(c-a+r*(2.*a-5.*b+4.*c-d+r*(3.*(b-c)+d-a)))
def proj(X):
 return np.stack([960.+2070.*X[...,0]/X[...,1],540.-2070.*X[...,2]/X[...,1]],axis=-1)
def taking(t):
 deck=interpolation(reel()[1],t)
 a=proj(deck)
 x,y,k=cotton.jib(t)
 z=(a[...,0]-x+1.j*(a[...,1]-y))*np.exp(-1j*radians(k))+1512.+415j
 offset=deck[...,1]/2070.
 obj=np.stack([960.+(z.real-960.)*offset,540.+(z.imag-540.)*offset,deck[...,1]-2070.],axis=-1)
 # The smooth jib is sampled at a higher cadence in the ink pass.
 # Remove the last fractional-pixel common rigid error at the eight clips.
 anchors=reel()[1][0,:,0][:,[2,10]].astype(float)
 xA=anchors[...,0]+960.
 yA=540.-anchors[...,2]
 lock=np.stack([xA,yA,anchors[...,1]-2070.],axis=-1)
 fix=lock-obj[:,0][:,[2,10]]
 f=(np.arange(obj.shape[2])-2.)/8.
 obj+=fix[:,0,None,None,:]+(fix[:,1]-fix[:,0])[:,None,None,:]*f[None,None,:,None]
 out=(obj[...,:2]-[960.,540.])*2070./(2070.+obj[...,2:3])+[960.,540.]
 return out,obj
def dot(u,v):return (u*v).sum(axis=-1)
def unit(v):return v/np.maximum(.00001,np.linalg.norm(v,axis=-1,keepdims=True))
def pair(rgb,a):return rgb*(1.-a[...,None])
def contact(n):return np.array([(n>>s)&255 for s in (16,8,0)],'f')
def combine(h,z,w):
 return h+(z-h)*w[...,None]
def study(q,lamp,i):
 # Geometric normal: far to near by left to right.
 n=unit(np.cross(np.gradient(q,axis=0),np.gradient(q,axis=1)))
 view=unit(-q);light=unit(lamp[:3]-q)
 bisect=unit(view+light)
 high=np.clip(dot(n,bisect),.0,1.)
 front=np.clip(dot(n,view),.0,1.)
 cone=float(lamp[3])/np.linalg.norm(lamp[:3]-q,axis=-1)
 x,y=proj(q).transpose(2,0,1)
 x0=proj(lamp)[0]
 # Keep the stylised pool underneath the bright source. Roll out light
 # over broad facets first; the narrow crest receives the last stroke.
 spread=163.+.063*lamp[3]
 pool=np.exp(-((x-x0)/spread)**2)
 heat=np.power(high,31./(1.+1.7*cone))
 shine=np.power(high,155./(1.+1.9*cone))
 root=np.linspace(.0,1.,len(q))[:,None]
 return np.stack([x,y],axis=-1),front,heat,shine,pool,root,n[...,0]
def mesh(v,n,color):
 # The cubic outline owns the top row, not the triangles. Expand one
 # strip into the bleed to avoid a single row of unpainted sky pixels.
 uv=n.copy()
 uv[0,:,1]-=4.
 h,w=n.shape[:2]
 rgb=np.uint32(np.rint(np.clip(color,.0,255.)))
 values=0xff000000+(rgb[...,0]<<16)+(rgb[...,1]<<8)+rgb[...,2]
 vert=sk.Vertices.MakeCopy(sk.Vertices.kTriangles_VertexMode,
     [tuple(a)for a in uv.reshape(-1,2)],None,values.ravel().tolist(),cotton.topology(h,w))
 v.c.drawVertices(vert,pm(WH))
def rim(n):
 d=n[0]
 p=contour([d[0],d]);p.lineTo(2195.,1601.);p.lineTo(-205.,1601.);p.close()
 return p
@dataclass(frozen=True)
class Maker:
 shade:float=1.
 bloom:float=.37
 sun:float=.35
 grit:float=.67
 line:float=.68
 short:float=.52
 ebb:float=.3
 soft:float=.6
 pearls:float=.0
 back:float=.0
 ink:int=8
 def new(self,**p):return replace(self,**p)
A=Maker()
tests=[None,A.new(line=.0,short=.0,grit=.0),A,A.new(line=.96,grit=.84,short=.76,sun=.5),
 A.new(bloom=.17,sun=.16,grit=.78,short=.61,line=.72,shade=.68),
 A.new(soft=.331,line=.45,grit=.673,short=.652,shade=.479,sun=.513),
 A.new(soft=.54,line=.813,grit=.822,short=.439,shade=.672,bloom=.26,sun=.362)]
selected=[None]
def use(d):
 selected[0]=d
 dye.use(dye.tests[d.ink]if d else None)
def paint(fr,glow,high,pool,r,facing,side,t,d):
 core=np.clip(1.39*r-.078*fr,.0,1.)
 z=(1.-r)**3
 if side==0:
  base=combine(contact(0xff689dee),contact(0xff3664c9),core)
  tint=contact(0xffbcdaf9)
 else:
  base=combine(contact(0xff264f91),contact(0xff102545),core)
  tint=contact(0xff6195d6)
 side_light=np.clip(.29*fr+.53*z+.24*facing+.139,.0,1.)
 silk=(.09+.152*side_light+.18*fr)*d.shade*(.65+.35*z)
 v=combine(base,tint,silk)
 v=combine(v,contact(0xffdbf4ff),np.clip(.57*glow+.63*high+.101*pool,0,1)*d.bloom*(1.-.53*side))
 warm=contact(mix(0xffffebc3,0xffffbd82,S(t,76.167,76.87)))
 edge=((glow*.223+.777)*pool)*d.sun*(.516+.457*z)
 return combine(v,warm,edge)
def foil(v,x,y,L,h,c,a,ang=0.):
 if L<.5 or h<.13 or a<.008:return
 with v.at(x,y,L/2.,ang,h):
  v.curve([(-1.,.0),(-.81,-.47,-.16,-.56,.658,-.383),
   (.903,-.328,1.,-.135,1.,-.019),(.86,.523,.412,.36,-.194,.45),
   (-.73,.491,-1.,.217,-1.,.0),()],c,0.,a)
def bits(v,p,side,lamp,a,u,t):
 n,fr,glow,high,pool,r,nx=p
 sx,sy=proj(lamp)
 x=n[:,:,0];y=n[:,:,1]
 def at(j,q,p):
  return float(np.interp(q,x[j],p[j]))
 # Three measured waterlines from the windward face of the roll.
 if a.line:
  rw=1 if side else 0
  tones=[(0,3.47,.53),(2,1.97,.31),(5,2.21,.149)]
  for j,sw,opacity in tones:
   col=(0xff76beed if j else 0xff89c2f6)if side else 0xffeefbff
   v.path(contour([n[j,0],n[j]]),col,sw,opacity*a.line)
 if a.grit:
  for i,j in enumerate(((2,4,6,8,10,13,16,18,20,23,26,29,31,35,37)if not side else(2,5,9,11,15,19,22,28,34))):
   theta=2.31*i+.743*side
   z=theta+u*(3.321+.182*(i%3))
   locus=sx+(33.+i*3.47)*sin(z*.66+theta*.18)+17.2*cos(z)
   h=at(j,locus,y)
   if h>1095.:continue
   shine=at(j,locus,high)
   force=at(j,locus,glow)
   q=.48+.25*force+.11*shine+.16*sin(z+.31*i)
   L=(13.+54.*q+8.*cos(theta))*(.886 if side else 1.)
   intensity=(.42+.56*q)*(.646 if side else 1.)
   tilt=2.*sin(.31*i+.27*u)
   col=mix(WH,0xffffe399,(.49+.203*sin(theta))*S(t,76.138,76.804))
   foil(v,locus,h,L,2.+q*4.7,col,a.grit*intensity,tilt)
   if i%3==0:foil(v,locus+L*.78,h+4.,L*.38,1.5+q*1.9,col,.691*a.grit*intensity,-tilt)
 if a.short:
  reach=9 if side else 16
  for j in range(reach):
   i=(3+11*j+4*side)%27
   point=47.+float((211*j+163*side)%1850)
   phase=2.03*j+u*2.48
   q=point+22.*sin(phase*.66)+16.*u
   py=at(i,q,y)
   if py>1090.:continue
   turn=at(i,q,fr)
   k=(.597+.403*sin(phase))*(.611+.77*turn)
   h=(.73 if side else 1.)*a.short*k
   foil(v,q,py,28.+k*41.,2.69+turn,0xffacd7fc if side else 0xfff4faff,h,.54*sin(phase))
def tide(v,t,a):
 if t>=77.16:return
 u=t-sea.noon.ORIGIN
 water,_,orb=reel()
 g=interpolation(water,t);light=interpolation(orb,t)
 for i in range(2):
  p=study(g[i],light,i)
  n=p[0]
  with v.at():
   v.clipshape(rim(n))
   tint=paint(*p[1:],i,t,a)
   mesh(v,n,tint)
   bits(v,p,i,light,a,u,t)
def begin(which):
 dye.begin(None)
 use(which)
 before=cotton.gust
 old=sea.harbour
 def ashot(t):
  if selected[0]and 74.6<t<77.24:return taking(t)
  return before(t)
 def water(v,t):
  d=selected[0]
  if not d or not 74.6<t<77.24:return old(v,t)
  return tide(v,t,d)
 cotton.gust=ashot
 sea.harbour=water
def install():begin(tests[4])
