"""Two-sided ink. Use both original drawings as independent charts on a
flexible, depth-tested blade and move the same piece across the two shots."""
import hashlib,sys,numpy as np,cv2
from pathlib import Path
from functools import lru_cache
from math import pi,cos,sin,radians
import moderngl as gl
from gl_context import new_context
from paper import *
from breeze6_stage import turn,xy,breath,window,pool,tint,gradient,aura
import breeze6_draft as dra,breeze6_bank as bank
import laurel,sunbranch as leaf,saltwind as pup
home=Path(__file__).parent
pick=10
marks={
 10:'f8a83c54a6abd8c01a10fd1617010d4bea559650fed286d01320616f0ad5ff60',
 11:'b5b5948d94cd576cb13311afc9f01f63dbbeddf7f84b9bf0b10832bafb466ed1',
 12:'80e6e8171b7f6c9a0c56200f635e739fa1532b89d07e71f8cd11757e933f74e3',
}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(3)
def sets(i):
    path=home/'blender'/('WindLeafB'+str(i)+'-loft.npz')
    assert sha(path)==marks[i]
    with np.load(path)as f:
        assert np.max(f['error'])<.001
        return dict(f)
def cubic(data,i,t):
    a,b,c,d=data[i-1:i+3]
    return b+.5*t*((c-a)+t*((2.*a-5.*b+4.*c-d)+t*((3.*b-3.*c)+d-a)))
def pose(j,n):
    bag=sets(j)
    offset=(n-3763.)*4. if n<3800 else 133.+(n-3844.)*4.
    k=int(offset)
    return tuple(cubic(bag[key],k,offset-k)for key in ('P','chart','W','A'))
def facestock(v,stamp,angle,u):
    t=u+leaf.START
    wink=1.-S(t,63.008,63.224)
    k=S(t,63.716,63.94)
    opened=breath(t,63.742,63.988,64.499)
    mood=(-1.-.67j,max(wink,k),.035+.9*opened,-.189,.014*wink)
    with v.at(.0,.0,1.,-angle):
        leaf.bud(v,7.12*turn(angle),.0j,1.,angle,1.,leaf.INKED,mood,
                   .247*cos(7.34*u),.218*sin(u*6.34),.0)
def atlas(p):
    n,x,y,w,a,h,u,_,_=p
    # The first panel uses a 480 x 320 ink window. A second panel of
    # 120 x 80 units is placed directly below, at four times the scale.
    k=2
    surf=sk.Surface(480*k,640*k)
    cv=surf.getCanvas()
    cv.clear(N)
    v=Paper(cv,n/60.,k)
    with v.at(10.*k,160.*k,k):facestock(v,n,a,u)
    below=n>3800.
    tone=mix(0xffffbb54,0xfff37c42,S(n/60.,64.31,64.456)) if below else N
    with v.at(240.*k,480.*k,4.*k):
        v.box(-61.,-40.,122.,81.,tone)
        pup.leaf(v,0.,0.,100.,.0,1.,tone,0xfffff1cb if below else C)
    return surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kRGBA_8888_ColorType)
vertex="""#version 330
in vec4 lightbox; // xy registration, camera depth, perspective denominator
in vec4 charts;
in vec3 normal;
out vec4 maps;
out vec3 tilt;
void main(){
   maps=charts; tilt=normal;
   gl_Position=vec4(lightbox.xy,-lightbox.z,1.)*lightbox.w;
}"""
frag="""#version 330
uniform sampler2D pigment;
uniform float impulse;
uniform float warm;
uniform float sun;
uniform float shade;
uniform float reverse;
in vec4 maps;
in vec3 tilt;
out vec4 color;
const vec3 blue=vec3(22.,38.,73.)/255.;
const vec3 ice=vec3(133.,174.,238.)/255.;
const vec3 coral=vec3(244.,121.,66.)/255.;
const vec3 honey=vec3(255.,191.,99.)/255.;
const vec3 sugar=vec3(255.,241.,187.)/255.;
void main(){
    vec3 n=normalize(tilt);
    if(maps.x<-.5){
        float crosslight=reverse-.143*maps.y+.029*n.y;
        vec3 stalk=mix(blue,ice,smoothstep(.31,.68,crosslight)*warm);
        stalk=mix(stalk,mix(honey,coral,sun),smoothstep(.47,.70,crosslight)*warm);
        color=vec4(mix(stalk,ice,impulse*.086*smoothstep(-.16,.54,n.x*.3-n.y)),1.);
        return;
    }
    // Use the same physical midrib on both faces. No image blends or
    // dissolves inside the bend. The inverse belongs on the back only.
    vec2 a=(vec2(10,160)+460.*maps.xy)/vec2(480,640);
    vec2 b=(vec2(240,480)+4.*vec2(99.*maps.z-49.,100.*maps.w))/vec2(480,640);
    vec3 painted=texture(pigment,gl_FrontFacing?a:b).rgb;
    if(!gl_FrontFacing && impulse>.001){
        vec3 root=mix(blue,mix(honey,coral,sun),warm);
        painted=mix(painted,root,(1.-smoothstep(.065,.145,maps.x))*smoothstep(.0,.38,impulse));
    }
    float graze=pow(clamp(1.-abs(n.z),0.,1.),2.);
    float glimmer=pow(max(.0,dot(n,normalize(vec3(-.23,.95,.12)))),8.);
    if(gl_FrontFacing || warm<.5){
        vec3 sky=mix(ice,honey,.11*warm);
        painted=mix(painted,sky,impulse*shade*(.181*graze+.184*glimmer));
    }else{
        painted=mix(painted,sugar,.193*graze*impulse);
    }
    color=vec4(painted,1.);
}"""

def normalise(z):
    return z/np.maximum(1e-8,np.sqrt((z*z).sum(axis=-1,keepdims=True)))
def normals(w):
    xyz=w[:,:3].copy()
    xyz[:,:2]*=w[:,3:]
    body=xyz[:1495].reshape(65,23,3)
    a,b=np.gradient(body,axis=(0,1))
    heads=normalise(np.cross(a,b));heads[0]=heads[1];heads[-1]=heads[-2]
    stem=xyz[1495:].reshape(27,10,3)
    tip=normalise(stem-np.mean(stem,axis=1,keepdims=True))
    return np.r_[heads.reshape(-1,3),tip.reshape(-1,3)]
class Ink:
    def __init__(self):
        self.ctx=c=new_context()
        c.enable_only(gl.DEPTH_TEST);c.front_face='cw'
        c.depth_func='<='
        self.p=p=c.program(vertex_shader=vertex,fragment_shader=frag)
        self.tex=c.texture((960,1280),4,dtype='f1')
        self.tex.repeat_x=False;self.tex.repeat_y=False
        faces=sets(10)['faces']
        tris=np.int32(faces[:,[0,1,2,0,2,3]])
        self.stalk=-np.ones((270,4),np.float32)
        self.stalk[:,1]=np.repeat(np.linspace(-.625,1.,27),10)
        self.ib=c.buffer(tris.tobytes())
        self.buf=c.buffer(reserve=1765*11*4,dynamic=True)
        self.vao=c.vertex_array(p,[(self.buf,'4f 4f 3f','lightbox','charts','normal')],index_buffer=self.ib,index_element_size=4)
        self.width=0;self.height=0
        self.fbo=None
    def ensure(self,a,b):
        if a<=self.width and b<=self.height:return
        if self.fbo is not None:
            for g in self.old:g.release()
        self.width=max(256,self.width,((a+127)//128)*128)
        self.height=max(192,self.height,((b+127)//128)*128)
        c=self.ctx
        size=(self.width,self.height)
        col=c.renderbuffer(size,4,samples=4)
        dep=c.depth_renderbuffer(size,samples=4)
        target=c.renderbuffer(size,4)
        self.fbo=c.framebuffer([col],dep)
        self.resolve=c.framebuffer([target])
        self.old=self.fbo,self.resolve,col,dep,target
    def draw(self,j,n,s):
        c,p=self.ctx,self.p
        z,m,w,k=pose(j,n)
        n,x,y,scale,a,h,u,_,_=z
        R=radians(a)
        nm=normals(w)
        coords=w[:,:2]@np.array([[cos(R),sin(R)],[-sin(R),cos(R)]])
        coords=coords*scale*s+np.array([x*s,y*s])
        x0,y0=np.int32(np.floor(coords.min(axis=0))-3)
        x1,y1=np.int32(np.ceil(coords.max(axis=0))+3)
        width,height=map(int,(x1-x0,y1-y0))
        # Work in device pixels so that no further image expansion is needed.
        ss=max(1,min(3,int(np.ceil(1060./(s*scale)))))
        box=(width*ss,height*ss)
        self.ensure(*box)
        self.fbo.use()
        self.fbo.clear(.0,.0,.0,.0,1.)
        c.viewport=(0,0,*box)
        self.tex.write(np.ascontiguousarray(atlas(z)))
        self.tex.build_mipmaps(0,6)
        self.tex.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR);self.tex.use(0)
        p['pigment']=0
        p['impulse']=k[2];p['warm']=float(n>3800)
        p['sun']=S(n,3858.6,3867.36)
        p['reverse']=S(n,3858.58,3860.36)
        p['shade']=.59
        xyw=(coords-[x0,y0])*[2./width,2./height]-1.
        data=np.ascontiguousarray(np.c_[xyw,w[:,2:],np.r_[m,self.stalk],nm],np.float32)
        self.buf.write(data)
        self.vao.render(gl.TRIANGLES)
        c.copy_framebuffer(self.resolve,self.fbo)
        raw=self.resolve.read((0,0,*box),4,alignment=1)
        out=np.frombuffer(raw,np.uint8).reshape(box[1],box[0],4)
        if ss>1:out=cv2.resize(out,(width,height),interpolation=cv2.INTER_AREA)
        return int(x0),int(y0),out
@lru_cache(1)
def head():return Ink()
def lay(v,n,j):
    # Draw into the existing layer. The result is already premultiplied.
    m=np.asarray(v.c.getTotalMatrix().get9()).reshape(3,3)
    scale=float(m[0,0])
    assert abs(scale-m[1,1])<.001 and abs(m[0,1])<.0001
    x,y,arr=head().draw(j,n,scale)
    im=sk.Image.fromarray(arr,colorType=sk.ColorType.kRGBA_8888_ColorType,alphaType=sk.AlphaType.kPremul_AlphaType)
    with v.at(.0,.0,1./scale):
        v.c.drawImage(im,x,y)
def first(v,t,old):
    n=t*60.
    if not pick or not 3765.<n<3792.5:return old(v,t)
    return lay(v,n,pick)
def last(v,t,old):
    n=t*60.
    if not pick or not 3847.15<n<3875.05:return old(v,t)
    z,w,theta,h=bank.placement(t)
    k=breath(t,63.667,64.15,64.857)
    with window(v,683.,-81.,1356.,1081.,1.):
        lay(v,n,pick)
        vec=turn(theta)*w
        gradient(v,z-.371j*vec,z+.195j*vec,[tint(0xff8caee7,.467*k),tint(0xff547ae1,.121*k),
                 tint(0xff5c4881,.023*k)],[.0,.353,1.],sk.BlendMode.kSrcATop)
        aura(v,z+vec*.384-vec*.142j,.275*w,0xffffdf8b,.353*k)
def install():
    if getattr(bank,'_ink56',False):return
    a=dra.initial;b=bank.main
    dra.initial=lambda v,t:first(v,t,a)
    bank.main=lambda v,t:last(v,t,b)
    bank._ink56=True
