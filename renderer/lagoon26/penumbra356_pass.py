"""Soft reflected cel colours under the weather over the bay."""
import numpy as np
from functools import lru_cache,wraps
from copy import copy
from paper import sk,S
import wx_solar as day
from pathlib import Path
import hashlib
rect=sk.Rect.MakeLTRB(-264.,-182.,264.,86.)
@lru_cache(1)
def bake():
 # The plates are absolute light, with no sky, contour, or lyric raster.
 # The render remains the original Bézier paths at delivery resolution.
 path=Path(__file__).resolve().parent/'blender'/'CloudCoast356.npz'
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='313418a291346fefca3ca322f097ea7f17759f8634e43d0dd4b1529a5d5db278'
 with np.load(path,allow_pickle=False)as q:
  return q['f'],q['w'],q['light'],q['h']
def ease(x,a,b):
 f=np.clip((x-a)/(b-a),.0,1.)
 return f*f*(3.-2.*f)
def lerp(a,b,w):return a+(b-a)*w
def triplet(c):return np.array([(c>>i)&255 for i in (16,8,0)],'f')
@lru_cache(8)
def illum(f):
 t,w,l,h=bake()
 if f>=t[-1]:return np.zeros_like(l[-1],'f'),w[-1]
 i=max(0,int(np.searchsorted(t,f)-1))
 u=(f-t[i])/(t[i+1]-t[i])
 a=(l[i].astype('f')*(1./2558.))**3
 b=(l[i+1].astype('f')*(1./2558.))**3
 return lerp(a,b,np.float32(u)),lerp(w[i],w[i+1],np.float32(u))
def pigment(i,c,expose,f,cue):
 t,w,_,h=bake()
 K,gamma,sat,gain,temp=.921,.826,.924,2.124,.432
 base=triplet(c)
 on=S(f,1800.16,1833.)*(1.-.06*S(f,1949.,1964.))
 shade=(.189+.811*(1.-float(np.clip(cue[0],0.,1.))**.78))*on
 over=shade*K
 T=triplet((0xafcff8,0xb3d2f8,0x76a3dc)[i])
 # The coast-facing side stays in cool fill as the sun disappears.
 elev=ease(h,4.,27.)
 amt=(.378+.389*elev**.91)*over*(1. if i!=1 else .69)
 wall=lerp(base,T,amt[:,:,None])
 lo=triplet((0x88afea,0x91afe8,0x6996d2)[i])
 fixed=lerp(wall,lo,np.float32(over*(.238,.233,.119)[i]))
 # Two extinction thresholds; no new outline is painted in the sky.
 direct=1.+.962*float(cue[0])**.58
 response=np.maximum(.0,expose*(gain*direct)*[1.,.822,.80][i])**gamma
 ambient=ease(response,.028,.81)
 edge=ease(response,.158,.26)
 pearl=ease(response,.51,.67)
 sky=np.clip((temp*ambient+(.66-temp*.57)*edge)*sat*on,.0,1.)
 shine=np.clip((.89*pearl)*sat*on,.0,1.)
 if i==2:
  sky*=.435
  shine*=.58
 L=lerp(fixed,triplet((0xffda90,0xffedc3,0xfbd693)[i]),sky[:,:,None])
 L=lerp(L,triplet(0xfff8dc),shine[:,:,None])
 rgb=np.empty((*h.shape,4),'uint8')
 rgb[:,:,0:3]=np.uint8(np.rint(np.clip(L,.0,255.)))
 rgb[:,:,3]=255
 return rgb
def study(v,c,frame,j):
 if j not in (0,3,5):return False
 i=(0,3,5).index(j)
 e,k=illum(frame)
 colors=pigment(i,c,e[i],frame,k)
 im=sk.Image.fromarray(colors,colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kOpaque_AlphaType,copy=True)
 with v.at():
  v.clipshape(day.LITTLE)
  v.c.drawImageRect(im,rect,sk.SamplingOptions(sk.CubicResampler.Mitchell()))
 return True
def install():
 coast=day.coastclouds
 if getattr(coast,'_penumbra356',False):return
 @wraps(coast)
 def bank(v,t):
  f=t*60.
  if f<=1800.16 or f>=1968.3:return coast(v,t)
  q=copy(v);orig=v.path
  j=0
  def patch(p,c,*a,**kw):
   nonlocal j
   if p==day.LITTLE:
    index=j;j+=1
    if study(v,c,f,index):return
   return orig(p,c,*a,**kw)
  q.path=patch
  return coast(q,t)
 bank._penumbra356=True
 day.coastclouds=bank
