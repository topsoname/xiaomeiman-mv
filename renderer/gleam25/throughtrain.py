"""From an open shutter back to the bay in the train window. Use the same
vessel on three scales. Its wake and the sunlit water move independently."""
from paper import *
import windward as morning,coastline as seat,eyelid as eyes
from relay import pool,ray,tint,wavelet
import lightskipper as ship
from nightquay import wall
import os
SWATCH=int(os.environ.get('INLET','2'))
LEVEL=(.0,.614,1.,1.351)[SWATCH]
SUN=0xffffbd76
RIM=0xffffdb8c
SHELL=0xffffecd2
BAY=0xff284f94
HORIZON=seat.HORIZON
def dawn(t):return S(t,4.008,4.381)*(1.-S(t,6.775,7.277))
def ride(t):return S(t,45.994,46.516)*(1.-S(t,49.354,49.823))
def active(t):return 3.8<t<7.8 or 42.107<t<52.613
def sky(v,x,y,r,h,k,window):
 if k<.002:return
 k*=LEVEL
 with v.at():
  v.disc(x,y,r-.26,True)
  wall(v,-1344.,-167.,3313.,h+2.,[tint(0xff599eef,.70*k),tint(0xffa4dfff,.226*k),
    tint(0xffffead8,.779*k),tint(0xffffc489,.869*k)],[.0,.457,.884,1.])
  pool(v,x,y,2.39*r,1.775*r,0xffffda95,.6*k)
  pool(v,x,y,1.41*r,1.34*r,SUN,.431*k)
  v.dot(x,y,r+8.,C,.534*k)
  v.dot(x,y,r+16.,C,.199*k)
  pool(v,x,h,230.,56.,C,.435*k)
  # Distant vapor hangs just above the islands. The broadest ribbon
  # is on the lee side. Keep the angular silhouette of the headland.
  f=sin(v.t*1.513)
  for d,w,dx,h0 in ((-65.,171.,-365.,2.6),(-41.,216.,160.,4.2),(-48.,97.,393.,2.9)):
   x0=x+dx+f*9.31
   v.bar(x0,h+d,w,.0,C,h0,.466*k)
def water(v,x,h,k,u,window):
 if k<.002:return
 k*=LEVEL
 fall=.906 if window else 1.
 height=499. if window else 461.
 with v.at():
  v.clip(-1160.,h+.56,4111.,728.)
  wall(v,-1133.,h,3158.,h+637.,[tint(0xff93d8fe,.53*k),tint(0xff689bee,.213*k),
    tint(0xff24447d,.713*k),tint(0xff203977,.78*k)],[0.,.194,.758,1.])
  pool(v,x,h+3.,227.,height*.879,0xffffb15a,.23*k)
  pool(v,x,h+4.,117.,155.,RIM,.374*k)
  pool(v,x,h+7.,152.,20.,SHELL,.53*k)
  pool(v,x,h+7.,77.,6.4,C,.687*k)
  for j in range(33):
   f=(j+.29)/33.;a=2.74*u+2.332*j
   xp=x+(31.+87.*f)*sin(j*5.316)+5.*cos(a)
   w=25.+16.*sin(a+.31)+12.*f
   dx=h+5.+f**1.467*343.*fall+1.31*cos(a)
   alpha=.55+.45*sin(a)
   wavelet(v,xp,dx,w,2.72+3.41*f,RIM if j%3 else C,k*.89*alpha*fall*(1.-S(f,.73,1.)))
  for j in (0,1):
   y=h+2.15+5.96*j
   wavelet(v,x+24.*cos(3.02*u+1.17*j),y,164.-62.*j,2.96+1.57*j,C,k*.88)
def lamp(v,q,x,y):
 t=v.t
 k=(dawn(t) if t<9. else ride(t))*LEVEL
 if k<.004:return
 u=q.u
 # A shutter-like flare at the lighthouse, a quieter reflection below.
 a=event(u,.136,.74)+event(u,2.248,.74)
 pool(v,x,y-188.,51.,51.,SUN,k*(.181+.397*a))
 ray(v,x,y-188.,20.*a+.47,k,5.)
 for i in range(11):
  f=(i+.13)/11.
  b=u*3.119+2.743*i
  xp=x+sin(5.916*i+1.586)*(6.+26.*f)+3.96*cos(b)
  y0=y+29.+113.*f**1.452+1.94*sin(b)
  freq=.626+.36*sin(4.33*u+3.144*i)
  col=C if i%4==0 else R if i in (5,6) else N
  wavelet(v,xp,y0,22.+17.*freq,3.47+1.774*f,col,.693*k*freq*(1.-.51*f))
  if i>6 and a>.0:
   wavelet(v,xp+6.,y0+3.,12.+10.*freq,3.37,RIM,.86*k*a)
# The cat is called while the entire quay is still in local coordinates.
# Light along the upper contour points towards the same moving sun as the ferry.
@lru_cache(1)
def catlight():
 return sk.RuntimeEffect.MakeForShader(r"""
 uniform shader cel;
 uniform float source;
 uniform float high;
 uniform float strength;
 half4 main(float2 xy) {
  half4 c=cel.eval(xy);
  if (c.a<.002) return c;
  float3 ink=c.rgb/max(float(c.a),.001);
  float2 delta=float2(source-xy.x,high-xy.y);
  float2 dir=normalize(float2(delta.x*.87,delta.y));
  float outer=cel.eval(xy+dir*1.24).a;
  float side=cel.eval(xy+dir*3.83).a;
  float spill=cel.eval(xy+dir*7.9).a;
  float body=cel.eval(xy-dir*5.1).a;
  float top=(1.-smoothstep(828.,923.,xy.y));
  float fit=1.-smoothstep(68.,573.,abs(delta.x));
  float band=(.79*max(0.,outer-side)+.21*max(0.,outer-spill));
  float bright=band*(.18+.82*body)*(.36+.64*fit)*(.43+.57*top);
  bright+=top*fit*.035;
  float3 sun=mix(float3(1.,.444,.147),float3(1.,.856,.538),.657*fit+.332*outer);
  float k=1.-smoothstep(.181,.84,ink.r);
  float3 tint=mix(float3(1.,.678,.315),sun,k);
  float a=clamp(strength*(.48+.19*k)*bright,.0,.756);
  return half4(mix(ink,tint,a)*c.a,c.a);
 }""")
@lru_cache(2)
def scratch(width):
 return sk.Surface(width,round(width*9/16))
def backlit(call,v,x,y,*args,**kw):
 t=v.t;d=dawn(t)*S(t,4.11,4.935)*LEVEL
 if d<.0001:return call(v,x,y,*args,**kw)
 sun,high,_=morning.loc(t)
 s=scratch(round(W*v.k))
 c=s.getCanvas()
 c.clear(0)
 c.save()
 c.scale(v.k,v.k)
 actor=call(Paper(c,t,v.k),x,y,*args,**kw)
 c.restore()
 cast=s.makeImageSnapshot()
 sh=cast.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sk.SamplingOptions(sk.FilterMode.kLinear),sk.Matrix.Scale(1./v.k,1./v.k))
 fx=sk.RuntimeShaderBuilder(catlight())
 fx.setChild('cel',sh)
 fx.setUniform('source',float(sun))
 fx.setUniform('high',float(high))
 fx.setUniform('strength',float(d))
 # Project the same paws onto the sill. Paint the foreground shadow only
 # as far as the outer lip. A separate soft contact is already in the drawing.
 with v.at():
  v.clip(-1.,939.,1922.,16.9)
  v.c.translate(x,939.)
  v.c.skew(-.000419*(sun-x)/.073,.0)
  v.c.scale(1.,-.073)
  v.c.translate(-x,-939.)
  q=sk.Paint(Alpha=255)
  q.setColorFilter(sk.ColorFilters.Blend(tint(0xff355680,.214*d),sk.BlendMode.kSrcIn))
  v.c.saveLayer(None,q)
  call(v,x,y,*args,**kw)
  v.end()
 paint=sk.Paint(Shader=fx.makeShader())
 v.c.drawRect(sk.Rect.MakeLTRB(x-363.,508.,x+317.,952.),paint)
 return actor
def install():
 if getattr(seat,'_march',False):return
 seat._march=True
 first=morning.disc;second=morning.lights
 call=morning.walkingcat
 morning.walkingcat=lambda v,x,y,*args,**kw:backlit(call,v,x,y,*args,**kw)
 clouds=seat.clouds_along_bay;tide=seat.water;tower=seat.rock
 prior=seat.ferry
 def roundel(v,x,y,r,t):
  sky(v,x,y,r,470.,dawn(t),False)
  first(v,x,y,r,t)
 def early(v,u,x,h):
  water(v,x,h,dawn(v.t),u,False)
  second(v,u,x,h)
 def gleam(v,q):
  if 45.85<v.t<50.:sky(v,*q.disc,HORIZON,ride(v.t),True)
  clouds(v,q)
 def high(v,q):
  tide(v,q)
  if 45.85<v.t<50.:water(v,q.disc[0],HORIZON,ride(v.t),q.u,True)
 def rock(v,q):
  tower(v,q)
  if active(v.t):lamp(v,q,*q.pier)
 def launch(v,q):
  if not active(v.t):return prior(v,q)
  # q.u is shared by the carriage, the reflected carriage, and the limbus.
  # Clock the engine within the pre-illumination range of the night model.
  wind=.122+.381*q.u
  with v.at(*q.ferry,1.106):ship.draw(v,wind,True)
 morning.disc=roundel
 morning.lights=early
 seat.ferry=launch
 eyes.ferry=launch
 seat.rock=rock
 seat.clouds_along_bay=gleam
 seat.water=high
