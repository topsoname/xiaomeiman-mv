"""An amber reflection travels through a coated lens, a pair of postcards and the shore."""
from paper import *
from indicate import xy
from math import atan2
MODE=int(os.environ.get('GLEAM_PASS','1'))

def tint(c,a):
 return (int(round(255*sat(a)))<<24)|(c&0xffffff)
def pool(v,x,y,w,h,c,a):
 if a<.001 or w<=.01 or h<=.01:return
 with v.at(x,y,w,0,h):
  p=sk.Paint(pm(WH))
  p.setShader(sk.GradientShader.MakeRadial((0.,0.),1.,[tint(c,a),tint(c,.684*a),tint(c,.183*a),tint(c,.0)],[.0,.245,.64,1.]))
  v.c.drawCircle(0.,0.,1.,p)
def ray(v,x,y,r,a,slant=-8.,thin=.88):
 if a<.001 or r<.03:return
 pool(v,x,y,1.71*r,r*1.42,P,.35*a)
 v.star(x,y,r*1.24,P,.97*a,slant,thin)
 v.star(x,y,r*.852,WH,a,slant,thin)
 v.dot(x,y,r*.179,WH,.99*a)

def optics(v,m):
 # The element is a projected plane in the articulated camera. Measure its two axes here.
 t=v.t
 if not (12.625<t<14.786):return
 z=m(635.,759.8)
 eu=m(678.41,759.8)-z
 ev=m(635.,803.21)-z
 token=S(t,12.638,13.715)*(1.-S(t,14.522,14.755))
 if token<.003:return
 e=S(t,13.007,14.241)
 ripple=event(t,13.549,.91)
 # The reflection settles just before the index finger presses. The exposed sun takes over.
 hot=event(t,13.887,.508)
 k=token
 with v.at(*xy(z),abs(eu)*.01,degrees(atan2(eu.imag,eu.real)),abs(ev)*.01):
  v.disc(0.,0.,98.85)
  g=sk.Paint(pm(WH))
  g.setShader(sk.GradientShader.MakeLinear([(-26.,-86.),(15.,95.)],
   [tint(0xff83bdef,.23*k),tint(0xff669aed,.049*k),tint(0xff69a4ff,.34*k),tint(0xff9acfff,.21*k),tint(U,.04*k)],
   [.0,.398,.582,.711,1.]))
  v.c.drawCircle(.0,.0,102.,g)
  ox=57.-49.*e
  ay=lerp(39.,10.,e)
  pool(v,ox,ay,78.,29.,0xffff9b52,.38*k)
  pool(v,ox,ay,44.,12.,0xffffbd61,.48*k)
  with v.at(.0,ay,1.,-13.+12.*e):
   p=shape((-112.,-9.),(-56.,.2,65.,2.8,118.,-10.),(58.,4.,-36.,5.,-112.,-9.),())
   v.path(p,0xfff3c792,0.,.44*k)
   for j,(x,y,w)in enumerate(((11.,6.,37.),(-24.,11.,11.),(4.,15.,24.),(-7.,23.,16.),(-25.,29.,9.))):
    a=cos(t*5.12+1.011*j)
    v.oval(ox+x+2.93*a,y+.95*a,w*(1.+.24*a),1.88+.69*a,P,(.43+.18*a)*k)
   x=ox+15.*(1.-e)
   v.oval(x,.0,28.+24.*hot,3.72,P,.89*k)
   ray(v,x,.0,6.65+16.8*hot,k*(.37+.63*hot),-7.,1.236)
  v.arc(.0,.0,89.,189.+34.*e,45.,0xffb0dffe,3.35,.37*k)
  v.arc(.0,.0,85.,271.+34.*e,19.,P,2.05,.62*ripple)

def wavelet(v,x,y,w,h,c,a):
 if a<=.003:return
 with v.at(x,y,w,0,h):
  v.curve([(-1.,-.07),(-.44,-.07,-.32,-.38,-.02,-.49),(.23,-.55,.46,-.19,.95,.05),
           (.53,.04,.14,.32,-.17,.31),(-.48,.32,-.68,.03,-1.,-.07),()],c,a=a)

@lru_cache(1)
def fragments():
 rng=rseed(203022)
 return [(rng.uniform(.02,.97),rng.uniform(-1.,1.),rng.uniform(0.,tau),rng.uniform(1.89,3.18),rng.uniform(.38,1.039),rng.random()) for i in range(58)]
def reflection(v,q,end=False):
 t=q.t
 if end:
  e=S(t,205.221,207.31)
  if e<=.0:return
  k=.736+.259*event(t,207.93,4.783)
 else:
  e=S(t,14.638,15.929)*(1.-S(t,18.674,20.394))
  k=.77
  if e<=.0:return
 h=q.h;u=q.u
 # Small specular streaks sit on the moving water plane. Depth increases toward the horizon.
 with v.at():
  v.clip(-3.,h,1926.,1170.-h)
  if end:
   pool(v,960.,h+17.,699.,104.,0xffffdb82,.194*e)
   for x in [634.,1286.]:pool(v,x,h+13.,249.,41.,0xffffedab,.224*e)
  else:
   pool(v,q.sx,h+9.,308.,59.,0xfffeaf65,.325*e)
   pool(v,q.sx,h+4.,116.,23.,0xffffdc85,.391*e)
  for i,(d,m,f,r,w,cc) in enumerate(fragments()):
   a=f+u*r
   depth=d**1.87
   y=(7.+depth*(297. if end else 403.))+(3.11+2.9*depth)*cos(.804*a)
   x=(960.+m*(527.+211.*d) if end else q.flare(y)+m*(69.+95.*d))+(9.+14.*d)*sin(.749*a)
   if end and abs(x-960.)<151.:continue
   z=(.5+.496*cos(a))**2
   width=(9.+25.*d)*w*(.73+.418*z)
   ht=2.85+3.61*d
   wavelet(v,x,h+y,width,ht,WH if cc<.58 else 0xffffd278,z*e*k*.844)
   if i%4==0:wavelet(v,x+.5*width,h+y+ht*1.327,width*.51,ht*.453,C,z*e*k*.664)
  if end:
   # Measured intervals rather than a particle layer. Let the last glints settle.
   for j,(at,dx,offset,sz)in enumerate([(206.891,-303.,58.,17.),(207.56,373.,114.,16.),(208.638,-439.,89.,23.),
      (209.432,294.,38.,13.),(210.417,505.,81.,22.),(211.341,-321.,123.,14.),(212.511,338.,56.,18.),(213.239,-488.,43.,13.)]):
    w=event(t,at-.648,1.33)
    x=960.+dx+8.43*sin(2.937*u+.63*j)
    y=h+offset+2.63*cos(2.65*u+j)
    if w>.01:
     wavelet(v,x,y,1.87*sz,6.2,C,.83*w)
     ray(v,x,y,sz*(.12+.88*w),.97*w,-7.+4.*w,1.18)
     v.dot(x+sz*.832,y-6.3,2.9*w,WH,w)

@lru_cache(1)
def light_shader():
 return sk.RuntimeEffect.MakeForShader(r"""
 uniform shader cel;
 uniform float reveal;
 uniform float phase;
 uniform float strength;
 half4 main(float2 p) {
   half4 c=cel.eval(p);
   if (c.a < 0.003) return c;
   float3 albedo=c.rgb/max(0.01,float(c.a));
   float2 q=(p-float2(960.,388.))*float2(0.00285,0.00298);
   float2 dir=normalize(float2(q.x,-.66+.31*q.y));
   // The line ink remains between the sun and the cel highlights. Thin loose strands
   // are too narrow for a lit band. Use both faces of the silhouette as a thickness test.
   float outer=1.-cel.eval(p+dir*1.48).a;
   float band=1.-cel.eval(p+dir*4.98).a;
   float support=cel.eval(p-dir*6.71).a;
   float falloff=1.-cel.eval(p+dir*8.11).a;
   float hair=(1.-smoothstep(354.,513.,p.y))* (1.-smoothstep(360.,442.,abs(p.x-960.)));
   float navy=1.-smoothstep(.184,.564,albedo.r);
   float sun=(1.-smoothstep(410.,536.,abs(p.x-960.)))* (1.-smoothstep(309.,708.,p.y));
   float tilt=.841+.159*cos(q.x*6.5+phase+.9*q.y);
   float layer=.862*max(0.,band-outer)+.138*max(0.,falloff-outer);
   float level=(.92*hair+.36*(1.-hair))*sun*tilt;
   float line=layer*(.203+.797*support);
   float3 amber=mix(float3(1.,.472,.248),float3(1.,.805,.408),.69*band+.23*outer);
   float a=level*(navy*(.57*line+.058*outer+.038*(1.-smoothstep(125.,286.,p.y))) + (1.-navy)*(.217*band+.108*falloff));
   albedo=mix(albedo,amber,clamp(a*reveal*strength,0.,.8));
   return half4(albedo*c.a,c.a);
 }
 """)
@lru_cache(1)
def offscreen(w):
 return sk.Surface(w,int(w*9/16))

def vellum(v,g,draw):
 t=v.t
 gain=S(t,205.104,207.812)
 if gain<.0005 or MODE<1:return draw(v,g)
 # Rasterize the posed, depth-sorted actor once to its own premultiplied layer. The sun
 # is behind this geometry. The aperture of the light is sampled against its true outline.
 w=round(1920*v.k);s=offscreen(w);c=s.getCanvas();c.clear(0x00000000)
 c.save()
 c.scale(v.k,v.k)
 draw(Paper(c,t,v.k),g)
 c.restore()
 cast=s.makeImageSnapshot()
 sh=cast.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sk.SamplingOptions(sk.FilterMode.kLinear),sk.Matrix.Scale(1./v.k,1./v.k))
 b=sk.RuntimeShaderBuilder(light_shader())
 b.setChild("cel",sh)
 b.setUniform("reveal",float(gain))
 b.setUniform("phase",float(.57*(t-206.)))
 b.setUniform("strength",float(1. if MODE==1 else .8))
 p=sk.Paint(pm(WH));p.setShader(b.makeShader())
 # Only the character is tinted, so exposure cannot change the lettering, birds or water.
 r=sk.Rect.MakeLTRB(408.,.0,1512.,720.)
 with v.at():
  v.c.clipRect(r,sk.ClipOp.kDifference,False)
  v.c.drawRect(sk.Rect.MakeWH(1920.,1080.),sk.Paint(Shader=sh))
 v.c.drawRect(r,p)

def install():
 import daybox, sunroad, homebay, embrace
 if getattr(daybox,'_installed',False):return
 daybox._installed=True
 ellipse=daybox.ellipse
 def layer(m,v,x,y,rx,ry,r,c,*args,**kwargs):
  ink=ellipse(m,v,x,y,rx,ry,r,c,*args,**kwargs)
  if x==635. and abs(rx-43.41)<.001:optics(v,m)
  return ink
 daybox.ellipse=layer
 originalsea=sunroad.sea
 def bay(v,q,e):
  originalsea(v,q,e)
  reflection(v,q)
 sunroad.sea=bay
 lastsea=homebay.water
 def sunset(v,q):
  lastsea(v,q)
  reflection(v,q,True)
 homebay.water=sunset
 originalact=embrace.figure
 def actor(v,g):
  return vellum(v,g,originalact)
 embrace.figure=actor
 import passage, refract
 passage.install()
 refract.install()
