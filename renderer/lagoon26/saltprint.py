"""An exposure from the centre of the pin. The two eyes share a single
exposure band. The brightest paper develops before the two dark inks."""
from paper import *
from indicate import xy
from relay import pool,tint,ray
from softstop26 import e
import windward as bay,portrait_title as card,sunhands,daywind,dayeyes
actor=sunhands.act
texture=daywind.face
@lru_cache(1)
def printlight():
 return sk.RuntimeEffect.MakeForShader(r"""
 uniform shader art;
 uniform float2 pin;
 uniform float time;
 uniform float breeze;
 uniform float edge;
 uniform float strength;
 
 half4 main(float2 xy) {
  float4 v=art.eval(xy);
  if (v.a<.0005) return half4(0.);
  float3 c=v.rgb/v.a;
  float2 d=xy-pin;
  float radius=length(d*float2(.989,1.055));
  float front=length(d*float2(.917,1.117));
  float light=smoothstep(.261,.893,c.g*.691+c.b*.309);
  float red=smoothstep(.27,.671,c.r-c.g);
  float dark=1.-smoothstep(.116,.596,c.r);
  float paper=1.;
  if(time<7.665) {
   // Let a single warm flower stand alone, until the face is ready.
   float isolated=max((1.-smoothstep(43.,64.,radius))*red,(1.-smoothstep(8.,13.,radius))*light);
   float begin=smoothstep(87.,388.,radius);
   float outside=clamp((front-345.)/658.,0.,1.);
   float start=7.141+.024*begin+.286*outside-.081*isolated;
   float speed=.156+.017*begin-.017*outside;
   float tracer=(time-start)/speed;
   
   paper=smoothstep(.016,.956,tracer+.065*light);
   float3 ember=mix(float3(.468,.229,.268),float3(1.,.932,.804),light);
   float3 stock=mix(ember,float3(1.,.674,.286),.42*red);
   float liner=1.-smoothstep(.298,1.248,tracer);
   c=mix(c,stock,liner*.592);
   float flare=1.-smoothstep(.0,.572,abs(tracer-.315));
   c+=float3(.139,.11,.087)*flare;
  }
  if (paper<.0001) return half4(0.);
  // Two soft, moving cuts of transmitted light on the cel edge. Interior
  // lines are preserved: only the real silhouette has a second air sample.
  float2 guide=float2(1501.+74.*breeze,293.-31.*breeze);
  float2 delta=guide-xy;
  float2 dir=normalize(delta+float2(.07,.0));
  float a=art.eval(xy+dir*1.93).a;
  float b=art.eval(xy+dir*4.89).a;
  float behind=art.eval(xy-dir*4.08).a;
  float amount=(.49*(1.-a)+.51*(1.-b))*(.34+.66*behind)*v.a;
  float side=clamp(.32+.68*(xy.x-pin.x+138.)/577.,.27,1.);
  float rim=clamp(edge*amount*side*(.38+dark*.5),0.,.518);
  float3 hue=mix(float3(1.,.417,.169),float3(1.,.844,.507),.337+.54*a);
  c=mix(c,hue,rim);
  float drift=(xy.y-pin.y+95.+breeze*85.)-.291*(xy.x-pin.x);
  float glint=1.-smoothstep(4.,86.,abs(drift));
  c+=float3(.031,.029,.036)*(strength*dark*glint);
  return half4(min(float3(1.),c)*(v.a*paper),v.a*paper);
 }""")
@lru_cache(1)
def flowers(t):
 origin=texture(t)
 if not (7.054<t<13.95):return origin
 # The original, five-petal clip stays on its original three-dimensional
 # surface. Catchlights are attached here, before the locks are bent.
 s=sk.Surface(1254,896);c=s.getCanvas();c.clear(sk.ColorTRANSPARENT)
 c.drawImage(origin,0.,0.)
 v=Paper(c,t,1.)
 a=S(t,7.06,7.22)*(1.-S(t,13.428,13.93))
 k=e(t,7.147,7.53,7.979)+.44*e(t,9.025,9.328,10.24)+.325*e(t,11.496,12.486,13.307)
 with v.at(384.,234.):
  for j,(x,y,r) in enumerate(((3.,-39.,-85.),(38.,-7.3,-8.),(21.,31.,53.),(-26.,31.,131.),(-37.,-9.,194.))):
   with v.at(x,y,1.,r+90.):
    q=(.57+.42*cos(radians(72.*j+15.)))
    v.curve([(-15.,-2.),(-13.,-13.,1.,-22.,13.,-9.),(-2.,-17.,-9.,-9.,-15.,-2.),()],0xffffb56c,0.,q*a*(.71+.24*k))
    v.curve([(-2.,10.),(3.,9.,9.,6.,14.,2.),(12.,14.,1.,17.,.0,22.),()],0xffe63527,0.,q*a*.487)
  v.dot(.0,.0,11.8,0xfffbd69d,a*.791,1.91)
  pool(v,4.,-4.,14.,14.,0xffffcd65,.7*k)
  v.dot(1.7,-2.,4.8,WH,a*(.68+.22*k))
 return s.makeImageSnapshot().makeRasterImage()
@lru_cache(2)
def studio(w,h):return sk.Surface(w,h)
def act(v,q,*args,**kw):
 t=v.t
 if not(7.035<t<13.989) or abs(t-q.t)>.01:return actor(v,q,*args,**kw)
 width=round(1920*v.k);height=round(1080*v.k)
 cv=v.c
 m=cv.getTotalMatrix()
 # Match the exact transform used for the character in the main edit.
 # Bounding the temporary surface keeps the outer sky out of the pass.
 a=m.mapXY(*xy(daywind.trace(q,daywind.PIN)))
 pos=(float(a.x())/v.k,float(a.y())/v.k)
 blank=studio(width,height);dst=blank.getCanvas()
 dst.clear(0);dst.save();dst.setMatrix(m)
 actor(Paper(dst,t,v.k),q,*args,**kw)
 dst.restore()
 art=blank.makeImageSnapshot()
 img=art.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sk.SamplingOptions(sk.FilterMode.kLinear),sk.Matrix.Scale(1./v.k,1./v.k))
 recipe=sk.RuntimeShaderBuilder(printlight())
 recipe.setChild('art',img)
 recipe.setUniform('pin',pos)
 recipe.setUniform('time',float(t))
 wind=daywind.breeze(t)[4]
 recipe.setUniform('breeze',float(wind))
 edge=S(t,7.095,7.426)*(1.-S(t,12.629,13.659))
 recipe.setUniform('edge',float(edge*.844))
 recipe.setUniform('strength',float(edge*.862))
 with v.at():
  cv.resetMatrix()
  cv.scale(v.k,v.k)
  if t<7.7:
   g=e(t,7.035,7.147,7.474)
   x,y,r=bay.loc(t)
   with v.at():
    v.disc(x,y,r)
    glow=e(t,7.056,7.237,7.483)
    q=lerp(76.,637.,S(t,7.056,7.309))
    pool(v,pos[0]+158.*glow,pos[1]+94.*glow,q,.931*q,0xffffda90,.816*glow)
    pool(v,*pos,111.,96.,0xfffeffcc,g*.67)
  cv.drawRect(sk.Rect.MakeLTRB(0. if t>12.59 else 692.,.0,1920.,1080.),sk.Paint(Shader=recipe.makeShader()))
  if t<7.559:
   g=e(t,7.054,7.138,7.273)
   ray(v,*pos,19.9*g,g,-11.,1.01)
def reveal(v,t):
 if t>7.035:bay.pose(v,t)
def install():
 if getattr(sunhands,'_salt',False):return
 sunhands._salt=True
 daywind.face=flowers
 sunhands.act=act
 bay.expose=reveal
