"""The red pin seats in her hair before the light fills the frame.
Preserve the engraved shutter, the six lights and the sung onsets.
"""
from paper import *
import heliograph as h,shutter
import aureole as shell
from relay import pool,tint
from indicate import xy,keys
from functools import lru_cache
ARRIVE=187.900
TRAVEL=187.639
ARC=15.-65.j
FIRST=187.751
END=188.302
XKEY=((FIRST,0.,0.),(187.835,154.,2450.),(187.9,317.,2222.),
      (187.953,440.,2122.),(188.,529.,1690.),(188.051,620.,1955.),(188.083,690.,2500.),
      (188.118,795.,3460.),(188.166,980.,4135.),(188.216,1194.,4300.),(188.253,1343.,3097.),(END,1439.,0.))
LIGHT=.176
SPILL=.209
SHIFT=.0
EYE=.0
old=h.through
capture=shutter.samples
base=h.brooch
@lru_cache(96)
def pin(t):
 if not h.START<t<h.LOCK:return base(t)
 c,r,a=h.blossom(t)
 # Favour the travel before the photograph appears; the last quarter settles.
 xx=keys(t,((h.START,c.real,0.),(187.676,581.,-1531.),(187.767,429.,-1683.),
     (187.823,341.,-1417.),(187.868,288.,-708.),(ARRIVE,h.CENTRE.real,0.)))
 yy=keys(t,((h.START,c.imag,0.),(187.679,487.,-1082.),(187.764,394.,-1018.),
     (187.827,345.,-494.),(187.888,328.16,0.),(ARRIVE,h.CENTRE.imag,0.)))
 u=(xx-c.real)/(h.CENTRE.real-c.real)
 return complex(xx,yy),lerp(r,64.46,u),lerp(a,353.31,u)

@lru_cache(96)
def gate(t):
 z,p,_=pin(t)
 r=keys(t,XKEY)
 # Ride the moving rim until the pin can sit on the hair.
 arm=h.CEN-z
 reach=abs(arm)
 if r<1.e-4 or reach<1.e-3:return z,r
 aim=arm/reach
 ahead=20.*S(r,24.,182.)+4.*S(r,253.,355.)
 ink=max(.0,136.-abs(reach-r+ahead))
 span=max(.0,min(reach,r-ahead)-.25*ink*ink/136.)
 return z+span*aim,r

def passlight(v,z,r,t):
 a=S(t,FIRST,187.954)*S(t,END,188.155)
 b=S(t,187.831,188.153)*S(t,END,188.194)
 # The paper edge catches amber before the surrounding ink warms.
 if a<=0. or r<1.:return
 width=71.+.194*r
 paint=sk.Paint(pm(WH))
 colors=[tint(P,0.),tint(0xffffd987,SPILL*a),tint(0xff79b5ff,SPILL*.75*a),
         tint(0xff67aff9,0.)]
 st=r/(width+r)
 paint.setShader(sk.GradientShader.MakeRadial(xy(z),r+width,colors,
   [max(0.,st-.015),st,st+.36*(1.-st),1.]))
 v.c.drawCircle(*xy(z),r+width,paint)

def reveal(v,t):
 if t<=h.START or t>=END:return old(v,t)
 c,r=gate(t)
 v.all(mix(N,0xff86baf7,LIGHT*S(t,187.814,188.178)))
 # Retire only the rings being met by the new gold lip. No second click.
 if r<490.:
  a=1.-S(r,129.,442.)
  if a>0.:
   if a<1.:v.c.saveLayerAlpha(None,round(255*a))
   with v.at(h.CX,h.CY):h.housing(v,t,306.)
   h.beacon(v,t)
   if a<1.:v.c.restore()
 if t<188.01:
  h.titles(v,t,1.-S(t,187.903,188.009))
 if r>0.:
  passlight(v,c,r,t)
  with v.at():
   v.disc(*xy(c),r)
   h.paper(v,t)
  v.dot(*xy(c),r,P,S(t,FIRST,FIRST+.069)*S(t,188.199,188.029),9.3)
 h.arc_light(v,t)
 roundel(v,t)

def exposure(t):
 m,w=capture(t)
 if h.START<t<END:
  f=S(t,187.72,187.835)*S(t,END,188.211)
  return max(m,13 if f>.2 else 5),lerp(w,.412,f)
 return m,w
def install():
 if getattr(h,'_gilt27',False):return
 h._gilt27=True
 h.START=187.609
 h.brooch=pin
 h.open_up=gate
 h.through=reveal
 shutter.samples=exposure
import carmine26 as enamel
from pathlib import Path
import hashlib,json
doc=(Path(__file__).parent/'blender'/'LocketSilver01-light.json').read_bytes()
assert hashlib.sha256(doc).hexdigest()=='0fb39696542406d62609cdbdcb44fd4891acee3f2cf16c56afd62dfe2fe01863'
initial=np.asarray([x for x in json.loads(doc).values()])
assert abs(initial[-1]-enamel.axes[0]).max()<1e-5
# Lock to the original five cubic paths in the actual drawing, not the
# broader cap used by the Blender normal study.
def roundel(v,t):
 strength=S(t,187.759,187.869)*S(t,188.087,188.001)
 if strength<.001:return
 c,r,a=pin(t)
 q=S(t,187.816,187.957)
 p=tuple(xy(lerp(z,w,q)) for z,w in zip(h.GRAPHIC,h.INKED))
 lamps=enamel.at(t,initial,11256) if t*60.<11276 else enamel.data(t)
 tips=[]
 for pos in range(3,30,6):
  x,y=p[pos]
  tips.extend([73.*hypot(x,y),degrees(atan2(y,x))])
 diameter=146.*lerp(.224,.212,q)
 with v.at(*xy(c),r/73.,a):
  strip=[p[0]]+[(*p[j+1],*p[j+2],*p[(j+3)%30])for j in range(0,30,3)]+[()]
  with v.at(.0,.0,73.):
   v.clipshape(shape(*strip))
   v.c.scale(1./73.,1./73.)
   enamel.facet(v,t,lamps,tips,(diameter,diameter),strength*.883)
