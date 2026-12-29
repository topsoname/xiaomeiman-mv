"""The white kitten's two ears and two loose ends, from flight to the pendulum.

Append to the active ns_scene reels.  Work only in the original cat's
local drawing planes. No changes to source plates, camera, eyes or timing.
"""
from functools import wraps

import acting_cat
import ns_dream
import sleepingpaw as cat
from paper import N, R, Paper, S, sk


def _air(t):
    return 145.204 < t < 150.349


def _light(v):
    # The ear nearer the girl has a pale cup. Do not close the small
    # crease against the dark edge or against the whiskers below it.
    v.curve([(374.,177.), (397.,142.,442.,118.,473.,115.),
             (470.,155.,449.,193.,435.,217.), (426.,193.,396.,185.,374.,177.),()],
            0xffffb586, 0., .46)
    v.curve([(365.,180.), (393.,139.,439.,114.,476.,115.),
             (433.,132.,410.,150.,385.,172.), (394.,171.,412.,176.,427.,188.),
             (404.,181.,392.,177.,365.,180.),()], N)


def _ribbon(v, sway, red=R):
    # A single fold inside each end. Keep the upper end behind the
    # hanging one, with its original delay as the head curls forward.
    with v.at(449.,454.,1.,-19.*sway):
        v.c.translate(-449.,-454.)
        cat.ink(v,[(439.,449.), (480.,434.,509.,462.,535.,511.),
                   (541.,524.,551.,542.,559.,552.),
                   (523.,529.,478.,542.,446.,479.),()], red, 7.94)
        v.curve([(445.,459.), (462.,457.,488.,472.,511.,497.),
                 (491.,484.,460.,467.,445.,470.),()], N)
    cat.ink(v,[(414.,459.), (385.,493.,395.,544.,430.,598.),
               (452.,569.,481.,506.,456.,462.),()], red, 8.21)
    v.curve([(445.,463.), (439.,481.,433.,501.,439.,526.),
             (425.,506.,424.,480.,431.,462.),()], N)
    cat.ink(v,[(418.,456.), (416.,441.,427.,430.,441.,429.),
               (458.,426.,468.,441.,468.,458.), (461.,488.,420.,484.,418.,456.),()],
            red, 8.35)


def _flight(v):
    # The actor's local canvas, before the existing ear pivot, wrist
    # motion, sleeve occlusion and lighting. The flight drawing is at
    # one-third the scale of the kitten on the clock.
    fur=0xfffdf2e4
    v.curve([(457.,442.), (471.,424.,489.,419.,500.5,418.4),
             (504.,432.,497.,455.,486.6,470.), (477.,455.,465.,451.,457.,442.),()], fur)
    with v.at(497.8,421.,.334):
        v.c.translate(-474.,-116.)
        _light(v)
    # Reveal her red kerchief and his cream shoulder where the former
    # extra points tucked between the layers. Keep the thin line to the paw.
    v.curve([(482.,524.), (490.,519.,494.,520.,497.,524.),
             (505.,525.,515.,530.,519.,535.), (518.,538.), (524.,544.),
             (518.,546.), (485.,541.),()], 0xff192743)
    v.curve([(502.3,519.1), (501.,527.8,514.,529.5,524.3,542.5), (521.8,530.9),
             (516.,522.),()], 0xfffc5239)
    v.curve([(480.,533.), (501.,529.,519.,542.,532.,557.),
             (535.,574.), (525.,584.), (471.,584.),
             (467.,568.,468.,548.,477.,539.),()], fur)
    with v.at(485.,533.35,.334):
        v.c.translate(-441.,-456.)
        _ribbon(v,0.,0xfffc5039)


class _Ears:
    """Register the incoming silhouette to the last ear flick on the arm.

    Measured on the original bent head, in pendulum units. The far ear
    arrives first. Both offsets vanish before the relaxed head takes over.
    """
    def __init__(self, v):
        self.v=v
        f=60.*v.t
        up=S(f,8863.,8870.)
        self.far=up*(1.-S(f,8869.,8879.72))
        self.near=up*(1.-S(f,8872.,8880.25))

    def __getattr__(self,name):
        return getattr(self.v,name)

    def fit(self,ops):
        if not self.near:
            return ops

        def offset(x,y):
            k=S(x,176.,259.)*S(y,317.,169.)
            a=S(x,325.,441.)
            return (x+k*((1.-a)*self.far*17.22+a*self.near*21.75),
                    y+k*((1.-a)*self.far*(-10.76)+a*self.near*3.67))

        return [tuple(u for xy in zip(op[::2],op[1::2]) for u in offset(*xy)) for op in ops]

    def curve(self,ops,c,*args,**kw):
        if ops[0]==(474.,116.) and c==N:
            return _light(self)
        # Only inner-ear and rim points. Leave the original facial
        # features in their own pose, including every stroke of the blink.
        if ops[0] in ((277.,147.),(336.,157.),(478.,277.),(374.,177.),(365.,180.)):
            ops=self.fit(ops)
        return self.v.curve(ops,c,*args,**kw)


def _lead(v,t,o):
    # At the hand-off the aperture is a cut-out of the incoming cat.
    # Only the rim and shoulder should reach it before the painted head.
    f=60.*t
    start=S(f,8867.72,8873.92)
    if start<.001:
        return
    with v.at():
        v.disc(o.hub.real,o.hub.imag,o.radius)
        o.place(v)
        v.c.clipRect(sk.Rect.MakeLTRB(0.,171.,297.,294.),sk.ClipOp.kDifference,True)
        v.c.saveLayerAlpha(None,round(255.*start))
        cat.chest(v)
        cat.relax(v,t,0.)
        v.c.saveLayer(None,sk.Paint(BlendMode=sk.BlendMode.kDstIn))
        soft=sk.Paint(Color=0xffffffff,AntiAlias=True)
        soft.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,14.))
        soft.setAlphaf(S(f,8868.7,8873.8))
        v.c.drawOval(sk.Rect.MakeLTRB(187.,-41.,641.,203.),soft)
        v.c.drawOval(sk.Rect.MakeLTRB(381.,-12.,609.,311.),soft)
        soft.setAlphaf(1.)
        v.c.drawOval(sk.Rect.MakeLTRB(391.,341.,728.,617.),soft)
        v.c.restore()
        v.c.restore()
        v.end()


def install():
    old,head,silk=acting_cat.sea,cat.head,cat.silk
    if getattr(old,'_seamwing315',False):
        return
    pen,iris=cat.ink,ns_dream.vignette

    @wraps(old)
    def flight(c,t,out):
        old(c,t,out)
        if _air(t):
            _flight(Paper(c,t))

    @wraps(head)
    def target(v,*args,**kw):
        return head(_Ears(v) if _air(v.t) else v,*args,**kw)

    @wraps(pen)
    def ink(v,ops,*args,**kw):
        return pen(v,v.fit(ops) if isinstance(v,_Ears) else ops,*args,**kw)

    @wraps(silk)
    def cloth(v,h=0.):
        if not _air(v.t):
            return silk(v,h)
        # Retain the original collar and tie attachment.
        cat.ink(v,[(212.,423.), (374.,463.,458.,392.,475.,403.),
                   (476.,424.,478.,451.,464.,466.), (435.,482.,321.,514.,230.,484.),()],
                R,8.2)
        _ribbon(v,h)

    @wraps(iris)
    def outline(v,t,z,r,o,f):
        if 147.617<t<148.054:
            _lead(v,t,o)
        return iris(v,t,z,r,o,f)

    flight._seamwing315=True
    acting_cat.sea,cat.head,cat.silk=flight,target,cloth
    cat.ink,ns_dream.vignette=ink,outline
