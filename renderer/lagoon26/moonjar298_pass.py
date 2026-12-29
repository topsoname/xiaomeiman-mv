"""Projected image of a distant quay through an open, partly filled jar.
Work in the original object's local coordinates. The profile and fill
solve are the same as the cut and the observer follows the original rig.
"""
from concurrent.futures import ThreadPoolExecutor
from functools import wraps
import numpy as np
import moderngl as gl
from gl_context import new_context
from paper import sk, polygon, rect4, S
import starwell as jar
from seawater import radius
from functools import lru_cache
from math import sin,cos,radians

VS="""#version 330
void main(){
 vec2 a=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
 gl_Position=vec4(2.*a-1.,0.,1.);
}
"""
PATH="""#version 330
uniform vec4 view;
uniform vec4 rect;
uniform vec3 water;
uniform sampler2D profile;
out vec4 outColor;
// w | components of object space in the frame of the shore
vec3 world(vec3 p){
 return vec3(p.x*view.x-p.y*view.y,p.x*view.y+p.y*view.x,p.z);
}
vec3 object(vec3 a){
 float v=a.y*view.z-a.z*view.w;
 return vec3(a.x*view.x+v*view.y,-a.x*view.y+v*view.x,a.y*view.w+a.z*view.z);
}
vec2 wall(float y){
 return textureLod(profile,vec2((y+112.)/420.,.5),0.).rg;
}
float cylinder(vec3 p,vec3 d,float r,float choose){
 float a=max(.06,d.x*d.x+d.z*d.z);
 float b=-dot(p.xz,d.xz);
 float c=dot(p.xz,p.xz)-r*r;
 return (b+choose*sqrt(max(.0,b*b-a*c)))/a;
}
float reach(inout vec3 p,inout vec3 d,float thick,float side,float eta,out vec3 normal){
 // side -1 front wall +1 back. Solve for the shared ray parameter.
 float t=cylinder(p,d,242.-thick,side);
 for(int j=0;j<4;j++){
  float y=p.y+t*d.y;
  float r=max(12.,wall(y).x-thick);
  t=cylinder(p,d,r,side);
 }
 p+=d*t;
 vec2 shape=wall(p.y);
 float R=shape.x-thick;
 float gap=abs(length(p.xz)-R);
 normal=normalize(vec3(p.x,-R*shape.y,p.z))*(-side);
 float k=max(0.,-dot(d,normal));
 vec3 ray=refract(d,normal,eta);
 // Critical and grazing angles lose the direct image. Let highlights
 // from the drawn outer surface take over at both of these limits.
 float transmission=smoothstep(.27,.55,k)*smoothstep(-84.,-43.,p.y)*
   (1.-smoothstep(219.,269.,p.y))*(1.-smoothstep(.07,.82,gap));
 if(length(ray)<.1){return 0.;}
 float c=max(0.,-dot(ray,normal));
 d=ray;
 return transmission*smoothstep(.24,.43,c);
}
vec4 through(vec2 xy,float Z){
 vec3 p=object(vec3(xy,0.));
 vec3 d=object(vec3(0.,0.,-1.));
 vec3 n;
 float g=1.518;
 float w=1.333;
 float a=reach(p,d,0.,-1.,1./g,n);
 if(a<.001)return vec4(0.);
 a*=reach(p,d,10.,-1.,g/w,n);
 if(a<.001)return vec4(0.);
 vec3 b=world(p);
 float front=dot(b.xy,water.xy)-water.z;
 a*=reach(p,d,10.,1.,w/g,n);
 if(a<.001)return vec4(0.);
 vec3 back=world(p);
 float rear=dot(back.xy,water.xy)-water.z;
 a*=smoothstep(1.5,27.,min(front,rear));
 a*=reach(p,d,0.,1.,g,n);
 if(a<.001)return vec4(0.);
 vec3 o=world(p);
 vec3 r=world(d);
 if(r.z>-.1)return vec4(0.);
 vec2 pt=o.xy+(-Z-o.z)*r.xy/r.z;
 return vec4(pt,a,smoothstep(.1,.27,-r.z));
}
"""


SCENE="""
uniform vec2 exposure;
const vec3 pearl=vec3(1.,.978,.863);
const vec3 honey=vec3(1.,.889,.629);
const vec3 haze=vec3(.843,.928,1.);
const vec3 rim=vec3(.465,.681,.935);

void tint(inout vec4 card,vec3 color,float a){
 card=mix(card,vec4(color,1.),a);
}

// The coast is the same two planes as the long shot, with no buildings.
// Height measured in the reference frame of the distant waterline.
void headlands(inout vec4 card,vec2 p,float soft){
 float h=p.y;
 float floorLight=smoothstep(-6.-soft,10.+soft,h);
 float fade=exp(-pow(abs(h*.0181818),1.97));
 vec3 sky=mix(vec3(.096,.190,.464),rim,.31+.47*fade);
 vec3 surf=mix(vec3(.255,.460,.820),vec3(.142,.298,.625),.12+.83*smoothstep(3.,115.,h));
 float a=(.34+.55*fade)*mix(.92,1.,floorLight);
 tint(card,mix(sky,surf,floorLight),a*.93);
 float mesa=clamp((abs(p.x-43.)-75.)/122.,0.,1.);
 float hill=-49.*pow(mesa,1.26)*(.77+.18*sin(p.x*.027)+.12*sin(p.x*.086));
 float fjord=smoothstep(hill-soft-6.,hill+soft+6.,p.y)*(1.-smoothstep(-3.,6.+soft,h));
 float cape=clamp((abs(p.x+11.)-109.)/119.,0.,1.);
 float ridge=-25.*pow(cape,1.12)*(.68+.29*sin(-p.x*.033+.76));
 float front=smoothstep(ridge-soft-2.,ridge+soft+2.,p.y)*(1.-smoothstep(-1.,6.+soft,h));
 tint(card,vec3(.142,.298,.625),fjord*.33*mesa);
 tint(card,vec3(.042,.115,.319),front*.39*cape);
 tint(card,haze,.72*exp(-abs(h)*.248)*(.17+.73*mesa));
}

vec3 moon(inout vec4 card,vec2 p,float soft,float n){
 // Rotate the terminator of the incoming round moon toward the new
 // one waiting behind the shutters. Handedness flips at the water.
 float s=smoothstep(7869.,7904.,n);
 float theta=radians(7.+13.*s);
 vec3 hue=mix(pearl,honey,.095+.47*s);
 float r=28.46;
 vec2 d=vec2(-p.x,p.y+32.5)/r;
 vec2 j=mat2(cos(theta),-sin(theta),sin(theta),cos(theta))*d;
 float w=soft/r;
 float h=length(d);
 float disk=1.-smoothstep(1.-w,1.+w,h);
 float chord=cos(3.14159265*(1.-.626*s))*sqrt(max(0.,1.-j.y*j.y));
 float light=mix(1.,smoothstep(chord-w*.92,chord+w*.92,j.x),smoothstep(0.,.091,s));
 float glow=exp(-dot(d,d)/8.46)*(1.-smoothstep(-.35,1.55,p.y/r));
 tint(card,hue,glow*(.44-.15*s));
 float phi=atan(d.y,-d.x);
 float halo=exp(-pow(abs((h-1.275)/.063),2.));
 float stroke=smoothstep(.15,.82,.52+.48*cos(2.*phi+1.86+.44*smoothstep(7866.,7885.,n)));
 tint(card,pearl,halo*.31*(1.-s*.48)*stroke);
 tint(card,mix(rim,hue,light),disk*(.12+.88*light));
 return hue;
}

// Glints are the tapered foam curves used in the harbor long shot.
float ripple(vec2 d, float scale, float height, float soft, float shift){
 float u=(d.x/scale)+.19;
 float x=abs(u);
 float t=max(0.,1.-x);
 float mouth=t*t*(2.57-1.57*t);
 float slope=.118*sin(shift)+.085;
 float mid=(u*slope-.08*t+.052*sin(4.2*u+shift))*height;
 float cut=abs(d.y-mid)-.447*height*mouth;
 float outer=max(cut,(x-1.)*height);
 return (1.-smoothstep(-soft*.67,soft,outer))*smoothstep(0.,.28,t);
}

void gleam(inout vec4 card,vec2 p,vec3 moonColor,float soft,float t){
 if(p.y<-5.||p.y>119.||abs(p.x)>155.)return;
 float warp=cos(5.21*t-2.3);
 float center=p.x+1.9*warp;
 float foam=.0;float shine=.0;
 for(int i=0;i<11;i++){
  float j=float(i);
  float theta=2.83*t+11.39*j;
  float d=5.1+7.05*j+.216*j*j+.917*sin(theta+1.13);
  float par=sin(5.75*t+1.57*j);
   float y=p.y-d;
  if(abs(y)>11.)continue;
  float cx=(6.02+.48*j)*sin(5.04*t-2.59*j)+(7.81+j)*sin(j*4.69)+par*4.92;
  float scale=32.+6.15*sin(theta+.99)+4.21*cos(5.94*t-2.4*j)-j*.86;
  float amount=.725+.188*sin(3.57*t+j*1.11);
  float b=mod(j,2.);
  float alpha=ripple(vec2(center-cx,y),scale,5.17-(1.-b)*.984,soft*.78,theta);
  float glimmer=ripple(vec2(center+cx*1.62-30.*(1.-2.*b)+.47*j,y+5.6),
                scale*.72,3.83,soft,theta-.57);
  float val=1.03*amount*alpha+glimmer*(.367+.167*par);
  foam+=val;
  shine+=val*(.5+.5*cos(theta));
 }
 float band=exp(-abs(center)*.033);
 float a=exp(-max(.0,p.y)*.0134)*smoothstep(-3.,5.,p.y)*(1.-smoothstep(54.,113.,p.y));
 float amp=.871+.09*warp;
 vec3 tintLight=mix(mix(vec3(1.,.878,.569),moonColor,.15),pearl,clamp(.76-.59*shine,.0,1.));
 tint(card,tintLight,a*min(.99,.36*band+foam*(.825+amp*.43)));
}

void main(){
 vec2 xy=rect.xy+gl_FragCoord.xy*rect.zw;
 vec4 atlas=through(xy,898.);
 if(atlas.z<=0.){outColor=vec4(0.);return;}
 float n=7860.+exposure.x;
 float arc=smoothstep(7855.,7927.,n);
 // The view pans as the vessel starts to lean. Keep the far horizon
 // steadier than the nearby rim. At release the light brushes the star.
 vec2 center=vec2(-24.,258.26)+vec2(25.85,-3.39)*arc-vec2(127.1,-15.07)*view.y;
 center.x-=7.*smoothstep(7893.,7906.,n)*(1.-smoothstep(7908.,7921.,n));
 float angle=-1.293*asin(view.y);
 vec2 p=mat2(cos(angle),sin(angle),-sin(angle),cos(angle))*(atlas.xy-center);
 p.y-=32.5;
 float soft=1.84*(1.+.31*pow(min(2.,abs(p.x/170.)),2.));
 vec4 card=vec4(0.);
 headlands(card,p,soft);
 vec3 light=moon(card,p,soft,n);
 gleam(card,p,light,soft,exposure.x/60.);
 outColor=card*.983*atlas.z*atlas.w*exposure.y;
}
"""

class Lantern:
 def __init__(self):
  self.ctx=c=new_context()
  self.pr=p=c.program(vertex_shader=VS,fragment_shader=PATH+SCENE)
  self.va=c.vertex_array(p,[])
  y=np.linspace(-112,308,1680,endpoint=False)+.125
  r=radius(y)
  # Derivative over two thick ink edges
  gradient=(radius(y+2.14)-radius(y-2.14))/4.28
  img=np.float32(np.column_stack([r,gradient]))
  self.cask=c.texture((len(y),1),2,img.tobytes(),dtype='f4')
  self.cask.repeat_x=False;self.cask.repeat_y=False
  self.cask.filter=gl.LINEAR,gl.LINEAR
  p['profile'].value=0
  self.fbo=None;self.scale=None
 def render(self,m,size,rect,time):
  c,p=self.ctx,self.pr
  if self.scale!=size:
   if self.fbo is not None:self.fbo.release();self.buffer.release()
   self.buffer=c.renderbuffer(size,4,dtype='f1')
   self.fbo=c.framebuffer([self.buffer])
   self.scale=size
  self.fbo.use();c.viewport=(0,0,*size)
  self.cask.use(0)
  p['rect'].value=rect
  p['view'].value=(m.ca,m.sa,m.cb,m.sb)
  p['water'].value=(-sin(radians(m.lean)),cos(radians(m.lean)),m.h)
  p['exposure'].value=time
  self.va.render(mode=gl.TRIANGLES,vertices=3)
  block=self.fbo.read(components=4,dtype='f1')
  return np.frombuffer(block,np.uint8).reshape(size[1],size[0],4)


@lru_cache(1)
def projectionist():
 # Keep the character animator's drawing context current on its own
 # thread. OpenGL on Windows binds a single context to each thread.
 return ThreadPoolExecutor(max_workers=1,thread_name_prefix='moonjar298')

@lru_cache(1)
def optic():
 return Lantern()

def _project(m,k,offset,strength):
 unit=1./k
 return optic().render(m,(656*k,418*k),(-272.,-50.,unit,unit),(offset,strength))

def paint(v,m):
 n=v.t*60.
 strength=S(n,7851.2,7871.)*(1.-S(n,7921.,7950.))
 if strength<.0001:return
 k=2 if v.k>1.07 else 1
 image=projectionist().submit(_project,m,k,n-7860.,strength).result()
 glass=sk.Image.fromarray(image,sk.ColorType.kRGBA_8888_ColorType,
     sk.AlphaType.kPremul_AlphaType,copy=False)
 with v.at():
  v.clipshape(polygon(m.silhouette(jar.INNER+1.6)))
  v.c.drawImageRect(glass,rect4(-272.,-50.,656.,418.),sk.SamplingOptions(sk.FilterMode.kLinear))

def install():
 if getattr(jar,'_moonjar298',False):return
 liquid=jar.fluid
 @wraps(liquid)
 def well(v,m,t,impact=0.,night=False):
  section=liquid(v,m,t,impact,night)
  if night and section is not None:paint(v,m)
  return section
 jar.fluid=well
 jar._moonjar298=True
