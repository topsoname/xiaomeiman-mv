"""The opposite window. The aperture, hand straps and horizon have
exactly the same path as before. Three softly reflected uprights on
the near door go past us before the dark blue interior takes over."""
from paper import *
import rail,rollingglass as glass,coastline as train
import moonbow26 as glow, conch30_enamel as enamel
from relay import tint,pool
from softstop26 import e
from functools import lru_cache
from pathlib import Path
import numpy as np,hashlib
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(1)
def lightbox():
 root=Path(__file__).resolve().parent
 work=root/'blender'
 cache=work/'CrossLights01-sweep.npz'
 assert sha(cache)=='1ec475913e28b14c2886e14785ad36816210d51e8d0a1e347d4f38e7766a76db'
 with np.load(cache,allow_pickle=False)as d:
  assert sha(work/'Horizons04-projected.json')==d['old'].item()
  assert np.max(d['error'])<.003
  return d['film'],int(d['axis'][0])
def planes(t):
 film,first=lightbox()
 x=t*480.-first
 i=int(x)
 assert 0<=i<len(film)-1,(t,x)
 return film[i]+(x-i)*(film[i+1]-film[i])
def lamp(v,s,pl):
 # Eliminate the second little picture frame. Carry a single painted
 # contact shadow and the enamel luster to the inside lip.
 a=.761*S(s,.011,.117)*(1.-S(s,.297,.552))
 if a<=.0:return
 x,y,w,h,r=enamel.size(s)
 z=S(s,.102,.441)
 with v.at():
  v.c.concat(glass.transform(pl['rubber']))
  v.sq(x,y,w+48.,h+48.,N,r+24.,a*.766,74.)
 with v.at():
  v.c.concat(glass.transform(pl['bead']))
  v.sq(x,y,w+86.,h+86.,C,r+43.,a*.815,12.)
def cooler(v,s,pl):
 m=S(s,.084,.328)*(1.-S(s,.461,.726))*.438
 if m<=.001:return
 x,y=pl['register']
 rad=glass.width(pl['glass'])*.51
 k=S(s,.248,.693)
 colors=[mix(a,b,k)for a,b in zip((0xfffff0ce,0xffa9d8fa,0xff4468ad,0xff345a91),
                  (0xff80baf8,0xff305483,0xff14284c,N))]
 paint=sk.Paint(AntiAlias=True)
 paint.setShader(sk.GradientShader.MakeRadial((x,y),1081.+rad*.852,
   [tint(c,m)for c in colors],[.0,.27,.693,1.]))
 v.c.drawPaint(paint)

def cross(v,s):
 a=.197*S(s,.177,.364)*(1.-S(s,.403,.628))
 if a<=1.e-5:return
 for quad,light in zip(planes(v.t),(.89,.723,.551)):
  with v.at():
   v.c.concat(glass.transform(quad,128.,512.))
   p=sk.Paint(AntiAlias=True)
   p.setShader(sk.GradientShader.MakeLinear([(.0,-512.),(.0,512.)],
       [tint(C,a*light*z)for z in (.0,.82,1.,.33,.0)],[.0,.185,.652,.926,1.]))
   v.c.drawRect(rect4(-128.,-512.,256.,1024.),p)

def install():
 old=glass.before
 if getattr(old,'_sunstrip34',False):return
 def through(v,s,start,span):
  if not .011<s<.726:return old(v,s,start,span)
  pl=glass.layers(v.t,train.ride(v.t-46.624),s)
  if s<.35:rail.express(v,span-.345+train.catchup(s),span,reflected=False)
  glow.mist(v,s)
  cooler(v,s,pl)
  lamp(v,s,pl)
  cross(v,s)
  if .026<s<.563:
   a=e(s,.026,.183,.563)*(1.+.047*e(s,.038,.184,.421))
   d=S(s,.061,.483)
   x=1560.-d*147.;y=216.+d*86.
   pool(v,x,y,162.+558.*d,165.+564.*d,0xfffeeab8,.923*a)
   pool(v,1561.-d*62.,y,62.+477.*d,94.+528.*d,0xfffef5e1,.732*a)
 through._sunstrip34=True
 glass.before=through
