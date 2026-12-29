"""Three registered animation plates, optically printed through the same lens.

The top sleeve and moving fingers have twice the drawing resolution. Use the
original sampling plane for her hair and face, and the projected model's
own plane for her shoes and the underside of her skirt.
"""
from paper import *
from celstage import full,gl
import glideleg as g
import handstar as hs

FOOT=(606.,388.,1118.,882.,1.5)
HEAD=(0.,0.,1536.,1024.,1.)
ARM=(-36.,48.,464.,412.,2.25)
LO=(-16.,-16.)
HI=(1702.,1226.)
FS=r"""#version 330
uniform sampler2D foot;
uniform sampler2D head;
uniform sampler2D arm;
uniform mat3 local;
uniform vec2 start;
uniform vec2 source;
uniform vec2 feet;
uniform vec2 wind;
uniform float strength;
uniform float contact;
uniform vec2 flood;
uniform vec3 fingertip;
uniform int tiles;
out vec4 ink;
const vec3 pale=vec3(186.,216.,244.)/255.;
const vec3 gold=vec3(255.,220.,136.)/255.;
const vec3 refl=vec3(130.,182.,236.)/255.;
const vec2 disk[8]=vec2[](
 vec2(1.,0.),vec2(.7071,.7071),vec2(0.,1.),vec2(-.7071,.7071),
 vec2(-1.,0.),vec2(-.7071,-.7071),vec2(0.,-1.),vec2(.7071,-.7071));
vec4 basis(float s){
 float a=s*s,b=a*s;
 return vec4(a-.5*s-.5*b,1.-2.5*a+1.5*b,.5*s+2.*a-1.5*b,.5*(b-a));
}
vec4 samplePlate(sampler2D im,vec2 p){
 vec2 rc=vec2(textureSize(im,0));
 if(min(min(p.x,p.y),min(rc.x-p.x,rc.y-p.y))< -1.)return vec4(0.);
 vec2 u=p-.5;
 vec2 k=floor(u);
 vec2 d=fract(u);
 vec4 X=basis(d.x),Y=basis(d.y);
 vec4 color=vec4(0.);
 for(int j=0;j<4;++j){
  vec4 q=vec4(0.);
  for(int i=0;i<4;++i){
   vec2 a=(k+vec2(i,j)-.5)/rc;
   q+=X[i]*textureLod(im,a,0.);
  }
  color+=q*Y[j];
 }
 color.a=clamp(color.a,0.,1.);
 color.rgb=clamp(color.rgb,vec3(0.),color.aaa);
 return color;
}
vec4 over(vec4 a,vec4 b){return a+(1.-a.a)*b;}
float coverage(vec2 p){
 float a=textureLod(head,p/vec2(1536.,1024.),0.).a;
 if(p.x<423. && p.y<460.)a=max(a,textureLod(arm,(p-wind)/vec2(464.,412.),0.).a);
 else if(p.x>606. && p.y>388.)a=max(a,textureLod(foot,(p-feet)/vec2(1118.,882.),0.).a);
 return a;
}
vec4 sampleFilm(vec2 q0){
 vec2 p=(local*vec3(start+q0,1.)).xy;
 vec4 A=samplePlate(head,p);
 if(p.x>606. && p.y>388. && A.a<.997)A=over(A,samplePlate(foot,1.5*(p-feet)));
 if(p.x<428. && p.y<460.)A=over(samplePlate(arm,2.25*(p-wind)),A);
 if(strength<0.)return A;
 float footfall=smoothstep(1080.,1330.,p.x);
 float k=distance(p,source);
 float side=(1.-smoothstep(0.,990.,k))*(1.-footfall);
 float edgeLight=side*(.19+contact*.81);
 vec3 bounce=mix(pale,refl,.74*footfall);
 vec2 n=(source-p)/max(k,1.);
 float tip=1.-smoothstep(76.,210.,p.x);
 vec2 v=mix(normalize(vec2(-.74,-1.)),n,.62*side);
 vec3 bright=mix(bounce,gold,edgeLight);
 if(A.a<.998 && strength>.001){
  float size=mix(3.78,2.72,footfall);
  float farther=coverage(p-v*size);
  float rim=farther*(1.-.61*tip);
  if(footfall>0.){
   // The soles travel beyond the sun. Keep a sky-side half-tone there.
   float thick=0.;
   for(int i=0;i<8;i++){
    vec2 q=disk[i];
    float light=.47+.53*max(0.,dot(q,vec2(-.61,-.7924)));
    thick=max(thick,coverage(p-q*3.07)*light);
   }
   rim=max(rim,footfall*thick);
  }
  float a=rim*strength*(1.-tip*smoothstep(.28,.98,contact));
  A+=vec4(bright,1.)*(1.-A.a)*a;
 }
 // In the instant of touch the ink, too, reflects the star. Estimate
 // the navy component in the pre-multiplied edge. Do not thicken the
 // finger or paint across the negative space between adjoining fingers.
 if(fingertip.z>0. && A.a>.0001){
  vec2 gap=p-fingertip.xy;
  float h=fingertip.z*(1.-smoothstep(7.,24.,length(gap)));
  h*=mix(.38,1.,smoothstep(-5.,1.,dot(gap,n)));
  vec3 dark=vec3(22.,39.,73.)/255.;
  float weight=clamp((254.*A.a-255.*A.r)/232.,0.,A.a);
  A.rgb=min(A.aaa,A.rgb+(gold-dark)*weight*h);
 }
 if(flood.y>0.)A*=1.-smoothstep(flood.x-flood.y,flood.x,k);
 if(flood.y<0.){
  float w=clamp(1.-k/(-flood.y),0.,1.);
  float q=flood.x;
  A*=clamp(q+3.62*q*(1.-q)*(w-.46),0.,1.);
 }
 return A;
}
void main(){
 if(tiles<=1){ink=sampleFilm(gl_FragCoord.xy);return;}
 vec4 k=vec4(0.);
 for (int j=0;j<tiles;++j)for(int i=0;i<tiles;++i){
  vec2 d=(vec2(i,j)+.5)/float(tiles)-.5;
  k+=sampleFilm(gl_FragCoord.xy+d);
 }
 ink=k/float(tiles*tiles);
}"""
class Layer:
 def __init__(self,cx,shape):
  x,y,w,h,q=shape
  size=round(w*q),round(h*q)
  self.tex=cx.texture(size,4)
  self.tex.repeat_x=self.tex.repeat_y=False
  self.tex.filter=gl.LINEAR,gl.LINEAR
  self.a=np.empty((size[1],size[0],4),np.uint8)
  info=sk.ImageInfo.Make(*size,sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
  self.surface=sk.Surface.MakeRasterDirect(info,self.a,self.a.strides[0])
  self.c=self.surface.getCanvas()
  self.c.scale(q,q);self.c.translate(-x,-y)
  self.scale=q
 def begin(self,t):
  self.c.clear(0)
  return Paper(self.c,t,self.scale)
 def bind(self,j):
  self.tex.write(self.a)
  self.tex.use(j)
class Lamp:
 def __init__(self):
  self.cx=cx=g.studio().cx
  self.layers=[Layer(cx,q) for q in (FOOT,HEAD,ARM)]
  self.p=p=cx.program(vertex_shader=full,fragment_shader=FS)
  self.vao=cx.vertex_array(p,[])
  for j,k in enumerate(['foot','head','arm']):p[k].value=j
  p['feet'].value=FOOT[:2]
  p['wind'].value=ARM[:2]
  self.dst=self.tmp=None
  self.t=None
 def animate(self,t):
  b,h,a=self.layers
  v=b.begin(t);g.lower(v);g.paint(v,g.legs(t))
  v=h.begin(t)
  with v.at():
   v.clipshape(g.cutoff(),True)
   v.clipshape(hs.armhole(v.t),True)
   v.art('swim',0.,0.,1024.,0,0,quality='linear')
  v=a.begin(t)
  stroke=hs.Stroke(t)
  hs.trace(v,stroke)
  power=S(t,147.36,147.398)*S(t,147.579,147.482)
  self.p['fingertip'].value=(*stroke.fingertip(),power)
  for j,l in enumerate(self.layers):l.bind(j)
  self.t=t
 def draw(self,v,source,contact=0.,power=1.,flood=(0.,0.)):
  cv=v.c
  M=np.array(cv.getTotalMatrix().get9()).reshape((3,3))
  a,b,c,d=cv.getDeviceClipBounds()
  u,w=M[:2]@np.array([[x,y,1.] for x in (LO[0],HI[0]) for y in (LO[1],HI[1])]).T
  x=max(floor(min(u)),a);y=max(floor(min(w)),b)
  width=min(ceil(max(u)),c)-x
  height=min(ceil(max(w)),d)-y
  if width<=0 or height<=0:return
  if v.t!=self.t:self.animate(v.t)
  p=self.p;cx=self.cx
  # Act on the animated textures. Drawing a reflection or a preview crop
  # of the same instant changes only the camera and light.
  if self.dst is None or self.dst.width<width or self.dst.height<height:
   if self.dst is not None:self.dst.release();self.tmp.release()
   self.tmp=cx.texture((ceil(width/256)*256,ceil(height/256)*256),4)
   self.dst=cx.framebuffer([self.tmp])
  self.dst.use()
  for j,l in enumerate(self.layers):l.tex.use(j)
  p['local'].write(np.ascontiguousarray(np.linalg.inv(M).T,dtype='f4'))
  p['start'].value=(float(x),float(y))
  p['source'].value=source
  p['contact'].value=float(contact)
  p['flood'].value=flood
  p['strength'].value=float(power)
  p['tiles'].value=min(5,max(1,ceil(.78/max(.02,hypot(M[0,0],M[1,0])))))
  region=(0,0,width,height)
  cx.viewport=region
  cx.disable(gl.DEPTH_TEST|gl.BLEND)
  self.vao.render(gl.TRIANGLES,vertices=3)
  data=self.dst.read(viewport=region,components=4)
  img=sk.Image.frombytes(data,(width,height),sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
  cv.save()
  cv.resetMatrix()
  cv.drawImage(img,x,y)
  cv.restore()
@lru_cache(1)
def lamp():return Lamp()
