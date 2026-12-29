"""The bow has stopped descending. A small light makes her look up.
Carry the vermilion flower to its place above the girl's ear."""
from paper import *
from indicate import xy,turn,keys
from acting_body import LEAN
from breezy import breath
from sunlace import fade
import spool as bobbin
import haberdashery as h
from graphics import glints,drift
ZERO=123.913
DAWN=127.861
BEGIN=123.236
STAMP=124.412
def scene(t):
 p=res(t,ZERO,DAWN)
 return complex(1380.+96.*(1.-ease(p)),1143.),(1039.+86.*p)/1024.,-.8+1.28*ease(p)
def target(t):
 x,k,r=scene(t)
 return x+turn(r)*k*(745.78+232.71j-.48*1536.-1024.j+(-6.1+4.8j)*LEAN['touch'](t))
def lights(v,t):
 u=t-ZERO
 glints(v,940,537,1670,786,27,C,43,1.28)
 if u>2.17:drift(v,u-2.17,13,(C,R,F),1,-1,.83,True)
def tenderness(v,t):
 x,k,r=scene(t)
 v.art('touch',*xy(x),1024.*k,.48,1,r)
def sky(t):return mix(X,F,S(t-ZERO,.31,3.66))
def labels(v,t):
 u=t-ZERO
 v.sing('eyes',394,307,105,N,'m750',1.15,0,4,how='rise')
 v.sing('eyes',357,509,172,N,'m900',1.06,4,6,r=-5,how='bloom')
 v.sing('eyes',611,554,87,N,'m650',1,6,7,how='bloom')
 v.sing('eyes',423,738,164,N,'m900',1.1,7,9,how='rise')
 v.star(219,680,34*fly(u,2.33,.47),C,1,37*u)
def room(v,t):
 v.all(sky(t))
 v.dot(1261,559,479+65.*res(t,ZERO,DAWN),C)
 lights(v,t)
 tenderness(v,t)
 labels(v,t)

# Paired volutes and the two smaller lower lobes. The little highlight has
# the same centre as the red pin on the opposite view of the girl.
PETALS=shape((718.,207.),(706.,175.,726.,158.,747.,161.),
   (769.,164.,772.,182.,766.,203.),
   (786.,172.,825.,189.,817.,218.),
   (814.,231.,800.,239.,783.,241.),
   (805.,250.,815.,282.,792.,291.),
   (769.,302.,756.,283.,750.,268.),
   (743.,307.,699.,308.,695.,278.),
   (693.,265.,701.,255.,713.,248.),
   (684.,257.,661.,231.,675.,211.),
   (682.,198.,702.,193.,718.,207.),())
def glint(v,t):
 a=breath(t,122.579,122.893,123.291)
 if a>.0:
  v.star(*xy(h.FLOWER+turn(-37.)*56.),25.64*a,INKBLUE,1.,5.*a,1.16)
  v.star(*xy(h.FLOWER+turn(-37.)*56.),16.41*a,C)
INKBLUE=U
def rise(t):
 a=S(t,123.368,123.861)
 lift=breath(t,123.29,123.556,123.861)
 pos=lerp(h.FLOWER,target(t),a)+complex(8.6,-34.51)*lift
 return pos,lerp(.703,scene(t)[1],a),lerp(20.412,scene(t)[2],a)-6.7*lift
def print_pin(v,t):
 z,k,r=rise(t)
 with v.at(*xy(z),k,r):
  v.c.translate(-745.78,-232.71)
  v.path(PETALS,R)
  v.dot(745.78,232.71,17.03,C)
def pin(v,t):
 if t<=123.294:
  bobbin.flower(v,t)
  glint(v,t)
 else:
  q=S(t,123.294,123.427)
  if q<1.:
   z,k,r=rise(t)
   with fade(v,1.-S(q,.52,1.)):v.flower(*xy(z),72.55*k,R,C,r-3.412)
  with fade(v,S(q,.0,.63)):print_pin(v,t)
def blend(v,t,m):
 # Test whether the new figure should appear all at once, at the pin first,
 # or in a second moving reflection.
 if m==0:
  k=S(t,123.785,124.251)
  if k>.0:
   with fade(v,k):tenderness(v,t)
 else:
  f=S(t,123.664,124.313)
  if f<=.0:return
  z,k,rot=rise(t)
  _,base,r=scene(t)
  opacity=S(t,123.693,123.946)
  with fade(v,opacity):
   v.all(mix(C,sky(t),S(t,123.41,123.967)))
   v.dot(1261,559,479+65.*res(t,ZERO,DAWN),C)
   lights(v,t)
   with v.at(*xy(z),k/base,rot-r):
    v.c.translate(*xy(-target(t)))
    tenderness(v,t)
   p=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
   colors=[0xffffffff,0xefffffff,0x97ffffff,0x35ffffff,0x04ffffff,0x00ffffff]
   if m==1:
    high=209.+1149.*f
    w=416.+136.*(1.-f)
    low=max(.0,high-w)
    p.setShader(sk.GradientShader.MakeRadial(xy(z),high,colors,
      [lo+(1.-lo)*u for lo in [low/high]for u in [.0,.222,.476,.74,.949,1.]]))
   else:
    D=turn(133.)
    K=lerp(-253.,1167.,f)
    p.setShader(sk.GradientShader.MakeLinear([xy(z+D*(K-313.)),xy(z+D*(K+325.))],
      colors,[.0,.222,.476,.74,.949,1.]))
   v.c.drawPaint(p)
def change(v,m=1):
 t=v.t;u=t-h.ZERO
 k=S(t,123.344,123.957)
 q=1.-S(t,123.451,123.891)
 v.all(mix(C,sky(t),k))
 z=lerp(h.HOOP,1261.+559.j,k)
 r=lerp(h.RADIUS,479.+65.*res(t,ZERO,DAWN),k)
 if q>.0:
  with fade(v,q):
   bobbin.strand(v,t)
   h.hoop(v,u)
   h.display(v,u)
   clear=S(t,123.586,123.783)
   if clear>.0:
    paper=sk.Paint(BlendMode=sk.BlendMode.kDstOut)
    alpha=round(255.*clear)
    paper.setShader(sk.GradientShader.MakeRadial((1470.,416.),596.,
     [(a<<24)|0x00ffffff for a in (alpha,alpha,int(.84*alpha),0)],[.0,.37,.56,1.]))
    v.c.drawPaint(paper)
 w=1.-S(t,123.363,123.698)
 if w>.001:
  with fade(v,w):h.labels(v,u)
 f=S(t,123.537,123.985)
 if f>.0:
  v.dot(*xy(z),r,C,f)
  with fade(v,f):lights(v,t)
 blend(v,t,m)
 hold=1.-S(t,123.954,124.119)
 if hold>.0:
  with fade(v,hold):pin(v,t)
 labels(v,t)
