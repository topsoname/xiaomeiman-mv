"""Camera-space surfaces of five rounded petals. Choose visible ink by
the front intersection on the viewing ray, never by object-level order.
Three closed forms give coverage, colour hemisphere and height."""
import satinpin32 as test
import bicolor32 as original
import sys
from paper import *
from flowerturn32 import *
from bicolor32 import state,use
from functools import lru_cache
from math import hypot
tests=test.cells
renderer=sys.modules[__name__]
sksl="""
uniform float4 meta;
uniform float4 parts[35];
half4 main(float2 pt) {
    float best=-2.0;
    float3 rgb=float3(0.);
    float coverage=0.0;
    float3 cool=float3(71.,115.,222.)/255.;
    float3 warm=float3(250.,81.,58.)/255.;
    float3 light=float3(255.,204.,103.)/255.;
    float3 kiss=float3(255.,247.,218.)/255.;
    for (int j=0;j<5;++j){
        float3 center=parts[j*7].xyz;
        float2 d=pt-center.xy;
        float3 u=parts[j*7+1].xyz;
        float3 v=parts[j*7+2].xyz;
        float3 n=parts[j*7+3].xyz;
        float3 q=d.x*u+d.y*v;
        float t=1.-dot(q,q);
        float reach=meta.y*length(float2(dot(q,u),dot(q,v)))+0.00001;
        if(t>=-reach) {
            float cov=smoothstep(-reach,reach,t);
            float3 p=q+n*sqrt(max(0.,t));
            float z=center.z+dot(parts[j*7+4].xyz,p);
            float3 face=normalize(float3(dot(p,parts[j*7+5].xyz),dot(p,parts[j*7+6].xyz),dot(p,n)*parts[j*7+4].w));
            float gap=parts[j*7+1].w;
            float band=meta.y*gap;
            float front=smoothstep(-band,band,p.z);
            float3 lacquer=mix(warm,cool,front);
            float seam=meta.z*meta.x*(1.-smoothstep(.016,.045+band,abs(p.z)));
            float3 ink=mix(lacquer,kiss,seam);
            float illum=dot(face,float3(-.57,-.72,.4));
            float shine=smoothstep(.61,.984,illum);
            float glaze=smoothstep(.12,.92,illum);
            float dark=smoothstep(-.16,.66,-illum);
            float edge=smoothstep(.75,.99,1.-face.z);
            ink=mix(ink,kiss,meta.x*meta.w*(.246*shine+.052*glaze+.086*edge));
            ink=mix(ink,ink*float3(.69,.61,.84),.61*dark*meta.x*meta.w);
            float balance=smoothstep(-.011,.011,z-best);
            float amount=coverage<.0001 ? 1. : balance*cov;
            rgb=mix(rgb,ink,amount);
            best=max(best,z);
            coverage=max(coverage,cov);
        }
    }
    return half4(rgb*coverage,coverage);
}
"""
@lru_cache(1)
def engine():return sk.RuntimeEffect.MakeForShader(sksl)
def front(originals,x,y,r):
 matt=originals.copy()
 matt[:,:,3]-=np.array([x,y,0.])
 matt/=r
 B=matt[:,:,:3]
 # Columns in the unit ball that give a unit step across the lens.
 A=B[:,:2]
 world=A.transpose(0,2,1)@np.linalg.inv(A@A.transpose(0,2,1))
 n=np.cross(A[:,0],A[:,1])
 n/=np.linalg.norm(n,axis=1)[:,None]
 l=np.linalg.inv(B).transpose(0,2,1)
 tab=np.zeros((5,7,4),np.float32)
 tab[:,0,:3]=matt[:,:,3]
 tab[:,1:3,:3]=world.transpose(0,2,1)
 tab[:,3,:3]=n;tab[:,4,:3]=B[:,2]
 tab[:,5:7,:3]=l[:,:2,:]
 tab[:,4,3]=np.linalg.norm(l[:,2],axis=1)
 tab[:,1,3]=1.76
 return tab
build=matrix
def design(v,f,k):
 x,y,r,rot,h,g,w,opening,stretch=gesture(f,k)
 m=build(f,k)
 shapes=axes(m)
 if w>.001 and k.shadow>.0:
  v.c.saveLayerAlpha(sk.Rect.MakeLTRB(x-r*1.7,y-r*1.7,x+1.9*r,y+1.9*r),round(255*k.shadow*w))
  with v.at(.11*r*w,.155*r*w):
   for cx,cy,a,b,d in shapes[:5]:
    with v.at(cx,cy,1.,d):v.oval(.0,.0,a,b,N)
  v.end()
 with v.at(x,y,r):
  z=v.c.getTotalMatrix().getMaxScale()
  knobs=[w,1.275/z,k.metal,getattr(k,'paint',.76)]
  values=np.concatenate([np.array(knobs,np.float32),front(m[:5],x,y,r).reshape(-1)])
  uniforms=sk.Data.MakeWithCopy(values.tobytes())
  p=sk.Paint()
  p.setShader(engine().makeShader(uniforms))
  v.c.drawRect(sk.Rect.MakeLTRB(-1.26,-1.26,1.26,1.26),p)
 cx,cy,a,b,d=shapes[-1]
 with v.at(cx,cy,1.,d):
  if w>.0001:
   v.oval(.0,r*.026*w,a+r*.081*w,b+r*.087*w,0xff8f4211,k.shadow*w)
   v.oval(.0,.0,a+r*.046*w,b+r*.046*w,0xffffbe49,.91*w)
  v.oval(.0,.0,a,b,C)
  if w>.0001:v.oval(-.187*a,-.187*b,.332*a,.332*b,WH,w)
def begin(k):
 original.design=design
 original.begin(k)
def install():begin(tests[7])
