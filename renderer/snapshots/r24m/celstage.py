"""A little cut-paper theatre for the 2.15 s turn.
Geometry and contours are rendered directly from the animated joints. The NDC
camera is the same one that holds the 2D cels. Every garment and limb writes
its own depth. The second shader inks object seams and selected silhouettes.
"""
from pivot import *
import moderngl as gl
from gl_context import new_context
vx=r"""#version 330
in vec3 p;
in vec3 ink;
in vec2 group;
in vec3 uv;
out vec3 dye;
out vec2 tag;
out vec3 label;
out float z;
uniform vec4 view;
uniform vec3 camera;
void main(){
 float w;
 vec2 q;
 if(camera.z==0.0){
  w=1.0-p.z/3540.;
  vec2 base=vec2(500.,698.);
  q=(p.xy-base)+(base-view.xy)*w;
 }else{
  w=1.0-p.z/camera.z;
  q=(p.xy-camera.xy)+(camera.xy-view.xy)*w;
 }
 gl_Position=vec4(q*2./view.zw-vec2(w),-p.z/1650.,w);
 dye=ink;
 z=p.z;
 tag=group;
 label=uv;
}"""
fs=r"""#version 330
in vec3 dye;
in vec2 tag;
in vec3 label;
in float z;
layout(location=0) out vec4 pigment;
layout(location=1) out vec4 shape;
uniform sampler2D portrait;
const vec3 indigo=vec3(21.,37.,69.)/255.;
const vec3 ribbon=vec3(253.,81.,53.)/255.;
const vec3 ivory=vec3(255.,245.,229.)/255.;
const vec3 depth=vec3(11.,22.,49.)/255.;
float band(float a,float b,float x){
 float w=max(0.0001,.57*fwidth(x));
 return smoothstep(a-w,a+w,x)-smoothstep(b-w,b+w,x);
}
void main(){
 vec3 col=dye;
 float pen=tag.y;
 int kind=int(label.z+.5);
 if(kind==1){
  float a=label.x;
  float r=label.y;
  float t=fract(a);
  float seam=min(t,1.-t);
  float slip=mix(.0,.034,smoothstep(.45,1.,r))*(.32-t);
  float y=r+slip;
  float striped=band(.872,.904,y)+band(.925,.952,y);
  float fold=band(.944,1.,t);
  float taper=(.008+.060*pow(r,1.56))*(1.-smoothstep(.92,.948,r));
  float glint=1.-smoothstep(taper-.006,taper+.006,seam);
  float shaft=sin(2.974*floor(a)+.26)*.42+.54;
  float bright=glint*mix(.01,1.,smoothstep(.04,.38,shaft+.52*cos(r*5.7+floor(a))));
  col=mix(indigo,depth,.31*fold);
  col=mix(col,ivory,max(bright*(1.-smoothstep(.862,.878,r)),striped*(1.-fold*.95)));
  float notch=(1.-smoothstep(.014,.025,seam))*smoothstep(.85,.89,r);
  col=mix(col,indigo,notch);
 }else if(kind==2 || kind==6){
  vec4 sample1=texture(portrait,label.xy);
  if(sample1.a<.42)discard;
  col=sample1.bgr/max(.001,sample1.a);
  // The far temple stays underneath the moving side locks.
  vec2 rel=label.xy*vec2(1536.,1024.)-vec2(604.,158.);
  if(kind==6 && length(rel)<47.5)col=indigo;
 }else if(kind==3){
  float seam=band(.74,.752,label.y);
  col=mix(col,ivory,seam);
 }else if(kind==4){
  float u=label.x;float f=label.y;
  col=mix(col,indigo,band(.893,.974,f));
 }else if(kind==5){
  float f=label.y;
  col=mix(col,ivory,band(.702,.75,f)+band(.814,.871,f));
 }
 pigment=vec4(col,1.);
 shape=vec4(z,tag.x,pen,1.);
}"""
full=r"""#version 330
void main(){
 vec2 v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
 gl_Position=vec4(v*2.0-1.0,0.,1.);
}"""
fx=r"""#version 330
out vec4 ink;
uniform sampler2D colorTex;
uniform sampler2D formTex;
uniform float density;
uniform float border;
const vec4 indigo=vec4(21.,37.,69.,255.)/255.;
const vec4 line=vec4(255.,248.,234.,255.)/255.;
const vec2 disk[12]=vec2[](
 vec2(1.0,0.0),vec2(-1.0,0.0),vec2(0.0,1.0),vec2(0.0,-1.0),
 vec2(.7071,.7071),vec2(-.7071,.7071),vec2(.7071,-.7071),vec2(-.7071,-.7071),
 vec2(.3827,.9239),vec2(-.9239,.3827),vec2(.9239,-.3827),vec2(-.3827,-.9239));
void main(){
 ivec2 i=ivec2(gl_FragCoord.xy);
 vec4 c=texelFetch(colorTex,i,0);
 vec4 m=texelFetch(formTex,i,0);m.y=round(m.y);
 float outline=0.;
 if(m.w>.5){
  if(m.z>0.){
   float closeP=m.z*density*.60;
   for(int k=0;k<8;k++){
    vec4 n=texelFetch(formTex,i+ivec2(round(disk[k]*closeP)),0);n.y=round(n.y);
    bool join=(m.y==20.0 && n.y>20. && n.y<=25.) || (n.y==20. && m.y>20. && m.y<=25.) ||
              (m.y==30. && n.y>30. && n.y<=35.) || (n.y==30. && m.y>30. && m.y<=35.);
    if(n.w<.5 || (m.x-n.x>61.) || (!join && abs(m.y-n.y)>.45 && m.x>=n.x-37.))outline+=.75;
   }
  }
  ink=mix(c,indigo,min(1.,outline));
 }else{
  float edge=0.;
  for(int k=0;k<12;k++){
   vec4 n=texelFetch(formTex,i+ivec2(round(disk[k]*border*density)),0);
   if(n.w>.5)edge+=.72;
   vec4 b=texelFetch(formTex,i+ivec2(round(disk[k]*1.80*density)),0);
   if(b.w>.5){
     edge+=1.;
     outline+=.76*step(.5,b.z);
   }
  }
  ink=mix(line,indigo,min(1.,outline))*min(1.,edge);
 }
}"""
def rgb(c):return np.array(((c>>16)&255,(c>>8)&255,c&255),dtype='f')/255
BONE=0xfffef3e3
MILK=0xfffff8ea
NAVY=0xff152545
SOLES=0xff0c1834
FLOWER=0xfffd5136
@lru_cache(None)
def layout(w,h):
 idx=np.arange(w*h,dtype=np.uint32).reshape(h,w)
 i=idx[:-1,:-1].reshape(-1)
 return np.array([i,i+1,i+w,i+w,i+1,i+w+1]).T.ravel()
class World:
 def __init__(self,actor):
  self.s=actor
  self.vertices=[];self.faces=[];self.n=0;self.portrait=None
 def fabric(self,V,col,group=0,pen=3.,uv=None,style=0):
  h,w,_=V.shape
  n=h*w
  mesh=np.empty((n,11),np.float32)
  mesh[:,:3]=V.reshape(-1,3)
  mesh[:,3:6]=rgb(col) if np.isscalar(col) else col.reshape(-1,3)
  mesh[:,6]=group;mesh[:,7]=pen
  if uv is None:mesh[:,8:10]=0.
  else:mesh[:,8:10]=np.broadcast_to(uv,(h,w,2)).reshape(-1,2)
  mesh[:,10]=style
  self.vertices.append(mesh)
  self.faces.append(layout(w,h)+np.uint32(self.n))
  self.n+=n
 def form(self,org,R,axes,profiles,col,group=0,pen=3.,style=0,count=40,lo=-pi,hi=pi):
  # Profiles perpendicular to the sweep axis. Each key is a distance,
  # lateral radius, depth radius, lateral and depth offsets, V-coordinate.
  v,u,d=axes
  p=np.asarray(profiles,float)
  a=np.linspace(lo,hi,count+1)[None,:]
  witht=lambda j:p[:,j,None] if p.shape[1]>j else 0.
  lat=witht(1)*np.sin(a)+witht(3)
  deep=witht(2)*np.cos(a)+witht(4)
  pos=np.broadcast_to(witht(0),lat.shape)
  nodes=np.stack((pos,lat,deep),-1)@R[:,[v,u,d]].T+org
  lab=None
  if style:
   lab=np.stack(np.broadcast_arrays(a,witht(5)),-1)
  self.fabric(nodes,col,group,pen,lab,style)
 def line(self,V,width,col,group=0,pen=0.,axis=Z):
  # A long smooth ink line with independent width at each point.
  p=np.asarray(V)
  d=np.gradient(p,axis=0)
  side=np.cross(d,axis)
  lengths=np.linalg.norm(side,axis=1)
  r=np.broadcast_to(width,(len(p),))*.5
  side*= (r/np.maximum(.001,lengths))[:,None]
  self.fabric(np.stack([p-side,p+side],axis=1),col,group,pen)
 def finish(self):
  vert=np.concatenate(self.vertices)
  face=np.concatenate(self.faces)
  return vert,face
VIEW=(-272.,-64.,1504.,1728.)
class Atelier:
 def __init__(self,s=1.5):
  self.scale=s
  self.size=size=tuple(int(z*s) for z in VIEW[2:])
  cx=self.cx=new_context()
  self.blouse=shader=cx.program(vertex_shader=vx,fragment_shader=fs)
  self.cover=post=cx.program(vertex_shader=full,fragment_shader=fx)
  self.paint=cx.texture(size,4)
  self.form=cx.texture(size,4,dtype='f2')
  self.hair=cx.texture((1024,1536),4)
  self.hair.filter=gl.LINEAR,gl.LINEAR
  self.raw=cx.framebuffer([self.paint,self.form],cx.depth_renderbuffer(size))
  self.done=cx.framebuffer([cx.texture(size,4)])
  shader['view'].value=VIEW
  shader['portrait'].value=2
  post['colorTex'].value=0
  post['formTex'].value=1
  post['density'].value=s
  self.vao=cx.vertex_array(post,[])
  self.STREAM=12*1024*1024
  self.FACES=8*1024*1024
  self.batch=cx.buffer(reserve=self.STREAM,dynamic=True)
  self.index=cx.buffer(reserve=self.FACES,dynamic=True)
  self.model=cx.vertex_array(shader,[(self.batch,'3f 3f 2f 3f','p','ink','group','uv')],self.index)
 @lru_cache(maxsize=3)
 def contours(self,source):
  if source is None:return self.cover,self.vao
  shader=self.cx.program(vertex_shader=full,fragment_shader=source)
  shader['colorTex'].value=0
  shader['formTex'].value=1
  shader['density'].value=self.scale
  return shader,self.cx.vertex_array(shader,[])
 def image(self,model,rim=3.6,window=VIEW,camera=(0.,0.,0.),contours=None):
  self.blouse['view'].value=window
  self.blouse['camera'].value=camera
  size=tuple(int(z*self.scale) for z in window[2:])
  assert all(a<=b for a,b in zip(size,self.size))
  region=(0,0,*size)
  V,I=model.finish()
  assert V.nbytes<=self.STREAM and I.nbytes<=self.FACES
  self.batch.write(V);self.index.write(I)
  cx=self.cx
  self.raw.use()
  cx.viewport=region
  self.raw.clear(0,0,0,0,depth=1.)
  cx.enable_only(gl.DEPTH_TEST)
  if model.portrait is not None:
   data=model.portrait
   h,w=data.shape[:2]
   if (w,h)!=self.hair.size:
    self.hair.release()
    self.hair=cx.texture((w,h),4)
    self.hair.filter=gl.LINEAR,gl.LINEAR
   self.hair.write(data)
  self.hair.use(2)
  self.model.render(gl.TRIANGLES,vertices=len(I))
  self.done.use()
  cx.viewport=region
  cx.disable(gl.DEPTH_TEST)
  self.paint.use(0);self.form.use(1)
  pen,vao=self.contours(contours)
  pen['border'].value=rim
  vao.render(gl.TRIANGLES,vertices=3)
  data=self.done.read(viewport=region,components=4)
  w,h=size
  return sk.Image.frombytes(data,(w,h),sk.ColorType.kRGBA_8888_ColorType,sk.AlphaType.kPremul_AlphaType)
@lru_cache(maxsize=1)
def studio():return Atelier()
