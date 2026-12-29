"""The little ferry in the morning. Virtual camera below the wave tangent.
Draw the real decks again through that camera and break their light into
short strips with the two traveling sets of capillary waves."""
from functools import lru_cache
from math import radians,sin,cos,atan,degrees,exp
from dataclasses import dataclass
import numpy as np
from paper import Paper,sk,S,C,P,L
from lampboat import Board
import weather
FIRST,LAST=1620.35,1768.83
@dataclass(frozen=True)
class Design:
 power:float
 span:float
 choppy:float
 rake:float
 window:float=.0
 angle:float=.0
FILM=Design(1.079,60.4,1.493,1.069,.962,-53.)
def select(t):
 if FIRST<t*60.<LAST:return FILM
def rise(f):
 return S(f,FIRST,1630.77)*(1.-S(f,1746.87,LAST))
def frame(x,m,u):
 a=.79*atan((m(x+53.)-m(x-53.))/106.)+radians(1.11)*sin(u*6.73)
 tangent=atan((m(x+3.)-m(x-3.))/6.)
 return a,tangent
class Virtual(Board):
 # Water in the camera coordinates of lampboat.Board. In the reflected
 # view the underside of the cabin replaces the roof. The angle of the
 # sea tangent and the roll of the deck are intentionally independent.
 def __init__(self,u,a,tan):
  super().__init__(190.891+.431*u,18.1-14.4*S(u,.3,2.94),7.12)
  delta=tan-a
  b=radians(self.roll)
  n=np.array((-sin(delta)*cos(b),cos(delta)*cos(b),-sin(b)))
  plane=-2.*cos(tan)/(.88*1.016)-cos(delta)/1.016
  self.A=(np.eye(3)-2.*np.outer(n,n))@np.array(self.A)
  self.shift=2.*plane*cos(b)*n
 def pt(self,x,y,z):
  X=self.A@(x,y,z)+self.shift
  return tuple(X[:2]*(self.D/(self.D-X[2])))
 def plane(self,z):
  m=self.A;d=self.D
  y=m[:,2]*z+self.shift
  return sk.Matrix.MakeAll(m[0,0],m[0,1],y[0],m[1,0],m[1,1],y[1],-m[2,0]/d,-m[2,1]/d,1.-y[2]/d)
 def box(self,v,x0,x1,y0,y1,d):
  sx=x1 if self.yaw>0 else x0
  self.skin(v,[(sx,y0,-d),(sx,y0,d),(sx,y1,d),(sx,y1,-d)],L,2.27)
  self.skin(v,[(x0,y1,-d),(x1,y1,-d),(x1,y1,d),(x0,y1,d)],L,2.37)
  self.skin(v,[(x0,y0,d),(x1,y0,d),(x1,y1,d),(x0,y1,d)],C,2.46)
@lru_cache(1)
def cell():
 return sk.Surface(576,360)
def underside(t,x,m,u):
 alpha,phi=frame(x,m,u)
 c=cell().getCanvas()
 c.clear(sk.ColorTRANSPARENT)
 c.save();c.scale(2.,2.);c.translate(144.,39.)
 view=Paper(c,t,2.)
 boat=Virtual(u,alpha,phi)
 with view.at(.0,2.,.88,degrees(alpha)):
  with view.at(.0,1.,1.016):
   boat.draw(view)
   light(view,boat,u,select(t))
 c.restore()
 return cell().makeImageSnapshot()
@lru_cache(1)
def satin():
 return sk.RuntimeEffect.MakeForShader(r"""
 uniform shader hull;
 uniform float time;
 uniform float2 anchor;
 uniform float gain;
 uniform float height;
 uniform float breakage;
 uniform float speed;
 float crest(float u) {
  return 52.*sin((u+163.*time)*.004613205-1.6)
       +11.96*sin((u-163.*time)*.007953802+1.6);
 }
 half4 main(float2 p) {
  float sea=crest(p.x)-crest(anchor.x);
  float2 s=p-anchor;
  float d=s.y-sea;
  if(d<=1.3||d>=height)return half4(0.);
  float f=d/height;
  float a=.346*d-.029*p.x-4.31*time+.331*sin(.031*p.x-.72*time);
  float b=.247*d+.053*p.x+2.77*time;
  float c=.497*d+.038*p.x-5.52*time;
  float ca=cos(a);float cb=cos(b);
  float sa=sin(a);float sb=sin(b);
  float beam=.86*sa+.461*sb+.117*cos(c);
  float xx=6.18*ca-3.825*cb+2.41*sin(.147*d-.024*p.x+5.324*time);
  float lift=smoothstep(.0,.58,f);
  float offset=-5.66*ca-1.615*cb-.22*sin(c);
  float2 q=float2(s.x+xx*speed*(.29+.71*lift),sea+d+offset*breakage*(.586+.414*lift));
  float2 uv=2.*(q+float2(144.,39.));
  float2 delta=float2(4.18+11.38*f,1.43);
  float4 flag=.261*hull.eval(uv)+.204*hull.eval(uv+delta)+.204*hull.eval(uv-delta)
                +.121*hull.eval(uv+1.91*delta)+.121*hull.eval(uv-1.91*delta)
                +.0445*hull.eval(uv+2.87*delta)+.0445*hull.eval(uv-2.87*delta);
  if(flag.a<.026)return half4(0.);
  float3 rgb=clamp(flag.rgb/flag.a,0.,1.);
  float fine=1.-smoothstep(.193,.903,f);
  float blur=smoothstep(.29,.713,f);
  float paper=mix(smoothstep(.348,.814,rgb.b+.165*rgb.g),.497,blur);
  float red=smoothstep(.197,.453,rgb.r-rgb.g);
  float3 ink=mix(float3(.055,.218,.511),float3(.883,.932,1.),paper);
  ink=mix(ink,float3(1.,.407,.312),red);
  float enamel=smoothstep(-.04,.335,beam);
  float cut=smoothstep(.307,.61,ca+.218*cb-.14*sa+.157);
  float lod=.057+.463*enamel+.233*cut;
  float k=gain*smoothstep(.132,.913,flag.a)*fine*lod*smoothstep(6.,12.7,d);
  return half4(float4(ink,1.)*min(.811,k));
 }""")
def light(v,b,u,p):
 if not p.window:return
 f=(u+26.602)*60.
 x=251.+150.*u
 m=lambda h:weather.sea_height(h,u,0.)
 a,phi=frame(x,m,u)
 # A virtual strip of sky on the slope of the cabin windows. It
 # sweeps across the glass with the slow roll as the boat lifts.
 center=9.7*degrees(phi)+4.7*(b.yaw-10.)+p.angle
 if abs(center)>143.:return
 for row,n,x,y,z in ((0,8,-58.5,-44.,18.),(1,4,-16.2,-66.,14.)):
  with v.at():
   v.c.concat(b.plane(z))
   for j in range(n):
    x0=x+(15.1 if not row else 15.5)*j
    slope=.39
    offset=center-(y+44.)*slope-x0
    strength=min(p.window*rise(f),1.)
    broad=exp(-.5*(offset/21.5)**2)
    if broad<.016:continue
    v.sq(x0,y,8.35,9.17,P,1.91,.226*broad*strength)
    with v.at(x0,y):
     v.clip(-4.23,-4.57,8.46,9.14,1.54)
     with v.at(offset,.0):
      v.c.skew(-slope,.0)
      v.sq(0.,0.,18.9,15.,P,0.,.765*broad*strength)
      v.sq(-4.6,0.,5.3,15.,C,0.,.942*broad*strength)
      v.sq(7.31,0.,1.48,15.,C,0.,.697*broad*strength)
def shine(v,x,m,u,p):
 t=u+26.602
 y=m(x)
 boat=underside(t,x,m,u)
 recipe=sk.RuntimeShaderBuilder(satin())
 tex=boat.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sk.SamplingOptions(sk.FilterMode.kLinear))
 recipe.setChild('hull',tex)
 for key,val in {'time':u,'gain':p.power*rise(t*60.),'height':p.span,'breakage':p.choppy,'speed':p.rake}.items():
  recipe.setUniform(key,float(val))
 recipe.setUniform('anchor',(float(x),float(y)))
 v.c.drawRect(sk.Rect.MakeLTRB(x-138.,y-52.,x+138.,y+60.+p.span),sk.Paint(Shader=recipe.makeShader()))
def install():
 if getattr(weather,'_facets276',False):return
 weather._facets276=True
 before=weather.surf
 def wash(v,x,m,u):
  p=select(u+26.602)
  if p and p.power:shine(v,x,m,u,p)
  before(v,x,m,u)
 weather.surf=wash
 original=weather.ferry
 def glint(v,u):
  original(v,u)
  p=select(u+26.602)
  if p and p.window:
   with v.at(.0,1.,1.016):
    light(v,Board(190.891+.431*u,18.1-14.4*S(u,.3,2.94),7.12),u,p)
 weather.ferry=glint
