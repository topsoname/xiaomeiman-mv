"""Blue cloud between the signal and the storm. Install last on Hydrofoil02.

Only the sunlit edge moves. The lamp cel hands the exact same scallop to the
sea cel. Both use the scene's real sun and the existing foreground outline.
"""
from functools import wraps
import lantern
import wx_solar as sea
from paper import S, WH, pm, sk
from relay import tint

FIRST, LAST = 1620.36, 1767.98
BRIGHT = (0xfffff2ce,0xfffff2cf,0xffffefc2,0xffffebba,
          0xffffe9b6,0xffffebbf,0xffffebbf,0xffeff4eb)
LEVEL = (.994,.971,.878,.733,.604,.385,.114,.0)
GAP = (-123.,-64.,-38.,-19.,-7.,5.,23.,44.)


def source(t,width):
    # Get the disk in the cloud's coordinate frame. In lantern.view the
    # foreground still rises; in wx_solar.coastclouds it slides out and down.
    u = t-26.602
    rise = 1.-S(t,26.578,27.114)
    q = S(t,29.061,29.712)
    drift = S(t,29.196,29.849)
    x = 1620.-74.*u+468.*q+(8.+16.*u)*drift+381.*rise
    y = 800.+233.*q+146.*rise
    k = width/500.
    h = k*sea.lerp(628./505.,1.,drift)
    sx,sy,r,_ = sea.w.solar(t)
    return (sx-x)/k,(sy-y)/h,r,k,h


def direct(v,t,width,f):
    strength = S(f,FIRST,1629.70)*(1.-S(f,1753.63,1762.84))
    if strength<.0002:
        return

    x,y,r,k,h = source(t,width)
    normal = S(x,-275.,-45.)
    dx,dy = 5.58-2.24*normal,10.34-2.32*normal
    # Keep the brightest part inside the visual overlap. The original
    # disk projects a tighter penumbra about the two successive high points.
    across = S(f,1649.29,1733.16)
    scale = .734
    x = x*scale+(-136.8+114.36*across)*(1.-scale)
    y = y*scale+(-110.-35.*across)*(1.-scale)
    r *= scale
    reach = r+GAP[-1]
    shades = [tint(c,strength*a) for c,a in zip(BRIGHT,LEVEL)]
    stops = [(r+d)/reach for d in GAP]
    with v.at():
        v.clipshape(sea.LITTLE)
        with v.at(dx,dy):
            v.clipshape(sea.LITTLE,True)
            with v.at(x-dx,y-dy,1./k,.0,1./h):
                fill = sk.Paint(pm(WH))
                fill.setShader(sk.GradientShader.MakeRadial(
                    (.0,.0),reach,[shades[0],*shades],[.0,*stops]))
                v.c.drawCircle(.0,.0,reach,fill)


def over(v,t,width,c):
    f = 60.*t
    # Preserve the lower cool turn and the ambient light during the exit.
    old = S(t,27.2,27.538)*(1.-S(t,29.156,29.665))
    ambient = old*S(f,1747.94,LAST)
    with v.at(.0,.0,width/500.):
        v.path(sea.LITTLE,c)
        if ambient>=.001:
            with v.at():
                v.clipshape(sea.LITTLE)
                with v.at(7.4,11.7):
                    v.clipshape(sea.LITTLE,True)
                    sea.pool(v,-103.,-109.,322.,137.,sea.MILK,.969*ambient)
        if old>=.001:
            with v.at():
                v.clipshape(sea.LITTLE)
                with v.at(-8.2,-13.1):
                    v.clipshape(sea.LITTLE,True)
                    sea.pool(v,122.,26.,312.,132.,sea.J,.746*old)
        direct(v,t,width,f)


def install():
    if getattr(sea.puff,'_shingle128',False):
        return
    drifting,air = sea.puff,lantern.cloud

    @wraps(drifting)
    def puff(v,t,width,c):
        if FIRST<60.*t<LAST:
            return over(v,t,width,c)
        return drifting(v,t,width,c)

    @wraps(air)
    def arriving(v,x,y,w,c=sea.C,shadow=None,a=1.):
        if (x==.0==y and w==505. and c==sea.L and shadow is None
                and a==1. and FIRST<60.*v.t<1634.):
            return over(v,v.t,w,c)
        return air(v,x,y,w,c,shadow,a)

    puff._shingle128 = True
    sea.puff,lantern.cloud = puff,arriving
