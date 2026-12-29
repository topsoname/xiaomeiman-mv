"""Window of reflected light over the cat's dark upper silhouette.
Draw on the actual cel in the shot. No new poses, mattes or outlines.
"""
from functools import lru_cache
from math import ceil,floor
from paper import sk,Paper
import noon21_bask as follow
from noon21_bask import hold,style,ink
import washline59
pick=13
original=follow.edges
@lru_cache(maxsize=1)
def painted():
    return sk.RuntimeEffect.MakeForShader("""
       uniform shader actor;
       uniform float2 source;
       uniform float strength;
       uniform float level;
       uniform float silk;
       uniform float edgeAmount;
       uniform float beamWidth;
       uniform float bounceAmount;
       uniform float aim;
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
         float3 original=mix(ink,sun,k*strength);
         float g=xy.y-level;
         float slope=source.x-xy.x;
         // The narrow reflection is strongest directly above its footprint.
         float width=beamWidth*(.95+.13*top);
         float x=(slope+aim*(g-64.)*.19)/width;
         float weight=exp(-x*x);
         float2 towards=normalize(float2(.44*aim,-1.));
         float e=actor.eval(xy+towards*.51).a;
         float f1=actor.eval(xy+3.63*towards).a;
         float f2=actor.eval(xy+5.62*towards).a;
         float f3=actor.eval(xy+7.37*towards).a;
         float f4=actor.eval(xy+11.21*towards).a;
         float soft=max(.0,e-(f1*.13+f2*.25+f3*.46+f4*.16));
         float peak=weight*weight;
         // A single stroke, tapered over the dark fur and clear of the scarf.
         float2 pos=xy;
         float2 rise=normalize(float2(.24*aim,-1.));
         float ribbon=1.-smoothstep(.02,.35,ink.r-ink.b);
         float track=(1.-smoothstep(153.,172.,g))*ribbon;
         float forward=weight*track*(1.-.179*smoothstep(95.,131.,g));
         float thin=1.09+2.45*forward;
         float size=actor.eval(pos+rise*thin).a;
         float backInk=actor.eval(pos-4.*rise).a;
         float lit=max(.0,1.-size);
         float topLip=actor.eval(pos-1.6*rise).a;
         float blot=lit*(.261+.37*backInk+.369*topLip);
         // Overlap a honey-coloured penumbra under a single stroke.
         // Keep the inside of the ear and the eye untouched.
         float body=weight*edgeAmount*track;
         float warmth=body*soft*bounceAmount*.328;
         float3 base=mix(mix(original,ink,body*.67),float3(.98,.508,.197),warmth);
         float3 tone=mix(float3(1.,.47,.176),float3(1.,.842,.587),peak);
         float intensity=forward*blot*edgeAmount;
         float3 cel=mix(base,tone,intensity);
         return half4(clamp(cel,float3(0.),float3(1.))*c.a,c.a);
       }
    """)

def edges(v,r,phase,sx):
    weight=hold(v.t,77.025,77.422,78.086,78.605)
    if not pick or weight<.001:return original(v,r,phase,sx)
    warm,width,glow,angle=.72,55.,.38,.18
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
    effect=sk.RuntimeShaderBuilder(painted())
    effect.setChild('actor',shader)
    effect.setUniform('edgeAmount',float(weight*warm))
    effect.setUniform('beamWidth',float(width))
    effect.setUniform('bounceAmount',float(glow*weight))
    effect.setUniform('aim',float(angle))
    effect.setUniform('silk',float(style.silk))
    effect.setUniform('strength',float(style.light*(.752+.248*hold(v.t,77.02,77.67,78.259,78.843))))
    effect.setUniform('level',float(y-top-212.))
    effect.setUniform('source',(float(sx-l),float(524.-top)))
    with v.at(l,top):
        v.c.drawRect(sk.Rect.MakeWH(w/k,h/k),sk.Paint(Shader=effect.makeShader()))

def install():
    washline59.pick=11
    washline59.install()
    follow.edges=edges
