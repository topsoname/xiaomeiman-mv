"""Three-plane entry. Keep the 3D camera on the optical-centre ray, with
the offshore horizon and timing of the reflection on their original path."""
from contextlib import contextmanager
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import hashlib
from sunroad import Bay
from paper import event
import diopter
import numpy as np
from paper import S, sk, pm, WH,C,U,lerp
import sunfinder as sea, distant as passage, nearshore as rack, enamel
import amberlens41,claspfield41 as pin,citrine41 as jewel
import stagebody, dayblouse,daywind,daylight,daybox,dayfinger,sunhands,sunpalm
from indicate import xy
panels=(stagebody,dayblouse,daywind,daylight,daybox,dayfinger,sunhands,sunpalm)
home=np.array([stagebody.AX,stagebody.AY,stagebody.FOCAL])
project=stagebody.project
@contextmanager
def nodal(target,mag):
    """In a normalised drawing plane the object seated at target stays
    the same absolute size. Every other point advances in perspective."""
    centre=project(target)
    eye=home+(target-home)*(1.-1./mag)
    def moved(P):
        ratio=(home[2]-P[...,2])/(eye[2]-P[...,2])
        return centre+(project(P)-centre)*(ratio/mag)[...,None]
    old=[p.project for p in panels]
    save_eye,cam,draw,marker=pin.eye,pin.silhouette,jewel.draw,pin.screen
    def cone(t):
        c,a=cam(t)
        return centre+(c-centre)/mag,a/mag
    def screen(p):
        return centre+(marker(p)-centre)/mag
    def cast(t,f):
        m,L,_=amberlens41.frame(t,f)
        p,r=pin.mount(t,f)
        return m,L,pin.shade(m,L,p,r[:,2])
    try:
        for p in panels:p.project=moved
        pin.eye=pin.D@(eye-pin.base)/pin.scale
        pin.silhouette=cone
        pin.screen=screen
        jewel.draw=lambda v,q,f,provider: draw(v,q,f,cast)
        yield moved
    finally:
        for p,z in zip(panels,old):p.project=z
        pin.eye,pin.silhouette,jewel.draw,pin.screen=save_eye,cam,draw,marker
@dataclass(frozen=True)
class Haze:
    track:int
    unseat:float
    clear:float
    edge:float
    width:float
    height:float
    power:float
    reach:float
    roll:float
    shape:float
    taper:float
    wash:float
treatment=Haze(4,916.,930.,.181,1.765,1.154,.54,944.,1.83,.505,.196,.154)

@lru_cache(None)
def shader(glint):
    header="""
      uniform float4 gate;
      uniform float4 weight;
      uniform float4 light;
      half4 main(float2 xy){
        float2 uv=(xy-gate.xy)*gate.zw;
        float k=dot(uv,uv);
        float2 s=uv*uv;
        float d=sqrt(mix(k,sqrt(dot(s,s)),weight.x));
    """
    if glint:
        tail="""
         float lift=clamp(.5+.5*uv.x,0.,1.);
         float sun=1.-smoothstep(.0,.259,abs(uv.y-light.x));
         float edge=1.-smoothstep(0.,1.,abs(d-.995)/weight.z);
         float milk=1.-smoothstep(0.,1.,abs(d-1.025)/light.z);
         float catchlight=(1.-smoothstep(.226,.745,abs(uv.y-light.x)))*(.475+.525*lift);
         float gleam=edge*(catchlight+sun*lift)*weight.w;
         float halo=milk*(.18+.82*catchlight)*light.w;
         float a=clamp(gleam+halo,0.,.79);
         return half4(mix(half3(.625,.783,1.),half3(1.,.864,.595),(.67*sun+.33*catchlight))*a,a);
         }"""
    else:tail="return half4(1.-smoothstep(1.-weight.y,1.+weight.y,d));}"
    return sk.RuntimeEffect.MakeForShader(header+tail)
def veil(v,t,r,far,d,F,prism):
    i=t*60.
    let=S(i,F.unseat,F.clear)
    open=S(i,F.unseat+3.,F.reach)
    softness=S(i,F.unseat+1.,F.clear+7.)
    fall=(1.-S(i,936.,953.))
    if i<=F.unseat+.2:
        enamel.landscape(v,t,r,far,d,r)
        prism(v,t,r,r)
        return
    horizon=far*(Bay(t).h-lerp(523.,540.,d))
    y=F.shape*open*horizon
    rx=r*(1.+open*(F.width-1.))
    ry=r*(1.+open*(F.height-1.))
    span=max(.71/r,F.edge*softness)
    flick=let*fall
    unit=[.0,y,1./rx,1./ry]
    arc=[open*F.power,span,.009+.034*let,F.taper*flick]
    mask=[(horizon-y)/ry,.0,.271+.083*let,F.wash*flick]
    def brush(h):
        z=sk.RuntimeShaderBuilder(shader(h))
        z.setUniform("gate",[float(x)for x in unit])
        z.setUniform("weight",[float(x)for x in arc])
        if h:z.setUniform("light",[float(x)for x in mask])
        p=sk.Paint();p.setShader(z.makeShader())
        p.setBlendMode(sk.BlendMode.kScreen if h else sk.BlendMode.kDstIn)
        v.c.drawPaint(p)
    with v.at():
        # Clip only beyond the outer edge of the virtual lens, so the
        # original gradients never show their painted plate boundaries.
        ex=rx*(1.+span)+3.;ey=ry*(1.+span)+3.
        v.c.clipRect(sk.Rect.MakeLTRB(-ex,y-ey,ex,y+ey))
        v.c.saveLayer(None,None)
        with v.at(.0,.0,far):
            v.c.translate(-lerp(1016.,960.,d)-48.*event(t,14.83,.976),-lerp(523.,540.,d))
            diopter.sea.scenery(v,Bay(t))
        brush(False)
        v.end()
    # The reflection dies away on the glass; do not stretch a dark rim
    # across the image when it starts to open beyond the metal ring.
    glow=1.-S(i,F.unseat,F.clear-1.)
    enamel.veil(v,r,t,glow*glow)
    if glow>.00025:
        v.c.saveLayerAlpha(None,round(255.*glow**2))
        prism(v,t,r,r)
        v.end()
    if flick>.003:brush(True)

@lru_cache(1)
def route():
    base=Path(__file__).resolve().parent
    sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    scene=base/'blender'/'SunGate01-camera.npz'
    drawing=base/'blender'/'SunGate01-layout.npz'
    assert sha(scene)=='14759d553bd84ddadb923bb3efcfa38aa4042b8614ab9b8df1349e9f38223c17'
    with np.load(scene)as view,np.load(drawing)as marks:
        assert sha(drawing)==view['setup'].item()
        assert np.array_equal(view['stamps'],marks['stamps'])
        assert np.max(view['validation'])<.006
        return np.c_[marks['pose'],view['views']]

def frame(v,prior,F=treatment):
    t=v.t
    if t<=passage.MARK or t>=15.98:return prior(v)
    row=amberlens41.read(route(),(t*60.-903.)*4.)
    front,d=row[6],row[9]
    view=row[18:]
    far=view[9]/1456.
    mag=view[12]
    if mag<=1.0000001:return prior(v)
    # The image already clears all four corners by this point.
    if t*60.>=954.75:
        with v.at(view[10],view[11],far):
            v.c.translate(-960.,-540.)
            diopter.sea.scenery(v,Bay(t))
        return
    p=sea.Pose(t);q=p.q
    scale=view[3]*mag/(stagebody.FOCAL*p.k)
    c=p.focus
    x,y=c.real,lerp(c.imag,540.,d)
    soft=11.*S(t,15.042,15.585)+25.*S(t,15.407,15.878)
    blur=soft*lerp(1.,F.roll,S(t,15.1,15.31))
    out=sk.Paint(pm(WH))
    out.setImageFilter(sk.ImageFilters.Blur(blur,blur,sk.TileMode.kClamp))
    v.c.saveLayer(None,out)
    target=q.box(sea.lens.SCOPE)
    with v.at(x,y,scale):
        v.c.translate(-c.real,-c.imag)
        v.all(U)
        # The pale disc sits behind the actor and drifts less than the hands.
        Z=-430.
        orb=(home[2]-Z)/((home[2]-Z)-(home[2]-target[2])*(1.-1./mag))/mag
        a,j,r=p.orb
        v.dot(c.real+(a-c.real)*orb,c.imag+(j-c.imag)*orb,r*orb,C)
        with nodal(target,mag):
            with v.at(*xy(p.h),p.k):
                sea.lens.sunhands.act(v,q)
                sea.lens.glass(v,q)
            sea.marks(v,p)
    v.end()
    if t>15.129:v.all(0xff3d6192,.238*S(t,15.129,15.846))
    with v.at(x,y):
        veil(v,t,front,far,d,F,rack.rim)
def install():
    if getattr(sea,'_seagate54',False):return
    sea._seagate54=True
    # Hand the view across before the foreground defocus becomes visible.
    # This keeps the thin enamel reflection sharp at the transfer.
    rack.MARK=15.043
    prior=sea.opening
    sea.opening=lambda v:frame(v,prior)
