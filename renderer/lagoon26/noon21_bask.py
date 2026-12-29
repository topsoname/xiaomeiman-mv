"""The black cat walks through the last patch of warm sun, Cumulus02/03."""
from dataclasses import replace,dataclass
from functools import wraps,lru_cache
from math import cos,sin,tau,radians,floor,ceil
import hn_heat as heat
from paper import sk,N,R,Paper,S,event
from noon9_stride import clearance
import anchorcat28 as pier

@dataclass(frozen=True)
class Style:
    breath:float=1.
    light:float=.72
    under:float=1.
    first:float=77.744
    clock:float=.96
    arc:float=0.
    silk:float=0.
    inclination:float=2.26
    ivory:float=.949
    size:float=1.022
    chin:float=.584
    grin:float=1.53

# At f4649.75 the eye crosses the centre of the sun. Keep the reflection
# on the eye for that crossing, then close to the established smile.
style=Style(light=.568,silk=1.,under=.868,first=77.496,clock=.938,
            inclination=2.742,arc=.92,chin=.725,grin=1.864)
def hold(t,a,b,c,d):
    return S(t,a,b)*(1.-S(t,c,d))

def rig(t,y):
    u=t-heat.noon.DAY
    phase=u*315./(232.*.72)
    aim=event(u,.17,1.88)
    r=clearance(heat.gait.pose(630.+315.*u,y,.72,phase,look=aim))
    k=style.breath*hold(t,77.131,77.731,78.33,78.781)
    ease=hold(t,77.411,77.999,78.202,78.62)
    hx,hy=r.head
    # Keep the chest and paws unchanged. As the eyes close let the neck
    # absorb the short pitch of the step; the chin stays in the sunlight.
    up=k*(style.inclination*ease+2.8*.77*cos(2.*tau*(phase-.395)))
    ymean=(-88.*.54-85.*.17-63.7)-6.*aim
    cy=hy+k*(.61*(ymean-hy)-1.98*ease)
    return replace(r,turn=r.turn-up,head=(hx+1.13*k*ease,cy)),phase

def ink(v,r,phase):
    t=v.t
    sun=hold(t,77.09,77.743,78.278,78.755)
    intensity=.685+.277*sun
    eye=1.-hold(t,77.861,78.026,78.28,78.464)
    focus=6.062+style.clock*(t-style.first)
    actor=Paper(v.c,focus,v.k)
    p=replace(pier.lift,chin=style.chin,grin=style.grin,ivory=style.ivory,size=style.size)
    def face(q,a):
        pier.eye(actor,a,intensity,p)
        if style.arc and .04<a<.53:
            # A narrow unbroken arc joins the two pieces of ivory when the
            # iris crosses the curve of the lower lid in the last blink.
            w=hold(a,.04,.212,.26,.53)
            x=27.84
            y=-.661*hold(focus,5.745,6.004,6.588,7.153)
            edge=8.1*p.size
            left=x-edge,y+1.064-a*1.31
            right=x+edge,y+.87-a*1.147
            hi=-3.54-6.38*a
            q.curve([left,(x-6.13-a*2.,y+hi,x+3.28+a*11.,y+hi+.21,*right)],pier.C,2.87,w*style.arc)
    heat.gait.draw(v,r,phase,N,R,eye,face=face)
    pier.street.cat.loose(v,r,phase,intensity)

def contact(v,r,phase,sx):
    k=style.under
    if k<=.0 or r.origin[1]>1085.:return heat.shadows(v,r,phase,sx)
    marks=[]
    for p in r.paws:
        x,y=p.contact
        # The footprint origin is below the wrist. The rounded flat of
        # the pad is slightly further forward, past the ball of the foot.
        x+=k*r.zoom*(6.79+8.63*sin(radians(2.74*p.tilt)))
        h=max(.0,r.zoom*p.lift)
        f=k*h/(584.-h)
        marks.append(replace(p,contact=(x+(x-sx)*f,y+191.*f),lift=p.lift*(1.+.23*k)))
    heat.shadows(v,replace(r,paws=tuple(marks)),phase,sx)
    for p in marks:
        a=1.-S(p.lift,.0,5.76)
        if a<=.001:continue
        x,y=p.contact
        v.oval(x,y+1.,18.42,3.45,0xff532c38,a*k*(.158+.072*p.side))

@lru_cache(maxsize=1)
def sunline():
    return sk.RuntimeEffect.MakeForShader("""
       uniform shader actor;
       uniform float2 source;
       uniform float strength;
       uniform float level;
       uniform float silk;
       half4 main(float2 xy) {
         half4 c=actor.eval(xy);
         if (c.a<.002) return c;
         float2 d=normalize(source-xy);
         float top=1.-smoothstep(73.,143.,xy.y-level);
         float low=1.-smoothstep(139.,215.,xy.y-level);
         float inner=actor.eval(xy-4.9*d).a;
         float a=actor.eval(xy+d*.85).a;
         float b=actor.eval(xy+d*(2.85-.65*silk)).a;
         float f=actor.eval(xy+d*(6.34-1.845*silk)).a;
         float ring=(.75*max(.0,a-b)+.25*max(.0,a-f));
         float3 ink=c.rgb/c.a;
         float3 sun=mix(float3(1.,.507,.249),float3(1.,.824,.475),.471+.51*top);
         float k=(.566+.434*top)*low*ring*(.18+.82*inner);
         float fit=1.-smoothstep(43.,265.,abs(source.x-xy.x));
         sun=mix(sun,float3(1.,.759,.372),silk*fit*.66);
         k*=1.-silk*(.752-.752*fit);
         return half4(mix(ink,sun,k*strength)*c.a,c.a);
       }
    """)

def edges(v,r,phase,sx):
    if style.light<=.0:return ink(v,r,phase)
    x,y=r.origin
    k=v.k
    l=floor((x-218.)*k)/k
    top=floor((y-238.)*k)/k
    w=ceil(371.*k)
    h=ceil(256.*k)
    canvas=sk.Surface(w,h)
    c=canvas.getCanvas()
    c.clear(0)
    c.scale(k,k)
    c.translate(-l,-top)
    ink(Paper(c,v.t,k),r,phase)
    layer=canvas.makeImageSnapshot()
    shader=layer.makeShader(sk.TileMode.kDecal,sk.TileMode.kDecal,sk.SamplingOptions(sk.FilterMode.kLinear),sk.Matrix.Scale(1./k,1./k))
    effect=sk.RuntimeShaderBuilder(sunline())
    effect.setChild('actor',shader)
    effect.setUniform('silk',float(style.silk))
    effect.setUniform('strength',float(style.light*(.752+.248*hold(v.t,77.02,77.67,78.259,78.843))))
    effect.setUniform('level',float(y-top-212.))
    effect.setUniform('source',(float(sx-l),float(524.-top)))
    with v.at(l,top):
        v.c.drawRect(sk.Rect.MakeWH(w/k,h/k),sk.Paint(Shader=effect.makeShader()))

def install():
    original=heat.walker
    if getattr(original,'_noon21',False):return
    @wraps(original)
    def crossing(v,t,y,sun):
        if not (76.748<t<78.995) or y>1292.:return original(v,t,y,sun)
        r,q=rig(t,y)
        contact(v,r,q,sun)
        edges(v,r,q,sun)
    crossing._noon21=True
    heat.walker=crossing
