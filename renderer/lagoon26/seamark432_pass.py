"""Dawn from the upper street. The two original harbour buildings sit below the sill."""
from functools import lru_cache, wraps
from typing import NamedTuple

from paper import S, lerp, mix, polygon, sk
import promenade235
import sunroad


class House(NamedTuple):
    key: str
    x: float
    z: float
    eave: float
    scale: float
    haze: float


# Bay coordinates, with sea level at 0 and the eye at 4.5. The two footprints
# are disjoint in depth. The balcony on the near house faces the camera.
QUAY=House('linen', -3.34526135, 9.10, 2.03256224, .01259, .150)
NEAR=House('terrace', -3.66113462, 7.60, 2.83997633, .01187, .051)


@lru_cache(None)
def building(house):
    mesh=next(m for m in promenade235.scene('R',True) if m.site.key==house.key)
    def local(p):
        return tuple((x-b)/mesh.amp for x,b in zip(p,mesh.base))
    def place(x,z,h):
        return (house.x+house.scale*x,house.z+house.scale*z,-house.eave-house.scale*h)
    out=[]
    for tag,verts in mesh.faces:
        cells=tuple(local(p) for p in verts)
        x,z,h=cells[0]
        lit=(tag=='arch' and x>12. and h>-28.) or (tag=='lip_t' and h>-31.)
        out.append((tag,tuple(place(*p) for p in cells),lit))
    return tuple(out)


def between(p,r,k):
    return tuple(lerp(x,y,k) for x,y in zip(p,r))


def paint(v,q,house,occupied):
    light=.46+.54*S((q.h-q.sy)/q.r,-.59,.22)
    mist=0xffaec7ed
    sun=0xffffe0a4
    tile=house.key=='linen'
    ridge=0xffac565e if tile else 0xff405b8b
    bright=0xffef825e if tile else 0xff6c8ebc
    shade=0xffce6356 if tile else 0xff476591
    cool=mix(0xff91afd8,0xffb2c5da,light*.65)
    warm=mix(0xffbbc8e1,0xffffddae,light)
    colors=dict(wall=cool,shade=0xff827c95,pane=0xff3b5a8b,arch=0xff334f7f,
      ridge=ridge,ridge_e=0xff6d748d,lip=0xff7088b2,lip_e=0xffada4b2,lip_t=0xffbac7d7,
      iron=0xff334b73,iron_e=0xff466397,bar=0xff415a85,bar_e=0xff667c98)
    def xy(p):
        z=q.point(*p)
        return z.real,z.imag
    def tone(c):
        return mix(c,mist,house.haze)
    def line(p,r,c,w,a):
        v.line(*xy(p),*xy(r),tone(c),w,a)
    def patch(points,c,a):
        v.poly([xy(p) for p in points],tone(c),.0,a)
    def wash(poly,p,r,c1,c2):
        fill=sk.Paint(AntiAlias=True)
        fill.setShader(sk.GradientShader.MakeLinear([xy(p),xy(r)],[tone(c1),tone(c2)]))
        v.c.drawPath(polygon(poly),fill)
    def below(p,d):
        return (*p[:2],p[2]+d*house.scale)
    # The opening iris can see beyond the nominal 1920 by 1080 field.
    clip=v.c.getLocalClipBounds()
    for tag,pts,lit in building(house):
        poly=[xy(p) for p in pts]
        if max(x for x,y in poly)<clip.left()-8. or min(y for x,y in poly)>clip.bottom()+8.:
            continue
        if tag=='slope':
            a,b,c,d=pts
            wash(poly,between(d,c,.72),between(a,b,.22),mix(bright,sun,.29*light),shade)
            for t in (.29,.57,.85):
                e,f=between(d,a,t),between(c,b,t)
                line(between(e,f,.13),between(e,f,.82),ridge,1.22,.31)
            line(d,c,sun,2.55,.86*light)
            line(a,b,sun,1.58,.75*light)
            continue
        if tag in ('wall','wall_e') and len(pts)==4:
            a,b,c,d=pts
            side=tag=='wall_e'
            wash(poly,c,below(c,86.),warm if side else cool,0xffb2c1da if side else 0xff7494c5)
            if side:
                patch([d,c,below(c,6.3),below(d,6.3)],0xff69678a,.39)
                line(d,c,0xff55547b,2.12,.64)
                line(c,below(c,69.),sun,1.69,.56*light)
            continue
        glow=lit and occupied
        if glow and tag=='arch':
            wash(poly,pts[7],pts[0],0xffbc7060,0xffffd37c)
        else:
            v.poly(poly,tone(colors[tag]))
        if tag in ('shade','pane','arch'):
            a,b=pts[:2]
            c,d=pts[2],pts[-1]
            side=tag=='shade'
            arch=tag=='arch'
            if not arch:
                patch([d,c,between(c,b,.29),between(d,a,.23)],0xff293e67,.36)
            patch([a,b,between(b,c,.68),between(a,d,.42)],sun if glow else 0xff86abdc,.48)
            cap=pts[7] if arch else between(c,d,.5)
            line(between(a,b,.5),cap,0xffe5dabc if glow else 0xffbcd2e5,1.48,.71)
            if glow:
                patch([a,b,below(b,3.),below(a,3.)],sun,.48)
            line(a,b,sun if side else 0xffdde7fa,1.72,.87*light)
            if side:
                line(a,d,sun,1.34,.65*light)
                line(b,c,0xff605c82,1.37,.68)
            elif arch:
                line(d,c,0xffe2be84 if glow else 0xffa3bbd0,1.33,.51)
        elif tag=='wall' and len(pts)==3:
            a,b,c=pts
            patch([a,c,b,below(b,5.3),below(c,5.3),below(a,5.3)],0xff536995,.51)
        elif tag=='ridge':
            a,b=pts[:2]
            if a[0]>b[0]:
                line(a,b,sun,1.43,.74*light)
            elif abs(a[2]-b[2])>.02:
                line(a,b,0xffd5e3f4,1.47,.53)
        elif tag=='lip_t':
            a,b,c,d=pts
            if glow:
                patch([between(d,c,.75),between(d,c,.885),between(a,b,.91),between(a,b,.72)],sun,.69)
            line(a,b,sun,1.73,.58*light)
        elif tag=='iron':
            line(*pts[2:4],0xffb5d2ed,1.45,.63)


def install():
    prior=sunroad.sea
    if getattr(prior,'_seamark432',False):return
    @wraps(prior)
    def sea(v,q,e):
        prior(v,q,e)
        # The metal rim still hides both roofs at the entrance. The original
        # hand and ledge then pass in front. No opacity track on the houses.
        if 929.80<q.t*60.<1049.28:
            paint(v,q,QUAY,False)
            paint(v,q,NEAR,True)
    sea._seamark432=True
    sunroad.sea=sea
