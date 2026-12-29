"""Follow the jaw from the quiet nose touch to the turn in the final photograph.

Append after the existing artwork. One small contour is prepared in actor
coordinates, before the cat and held lights, and travels with the normal rig.
The later split portrait and the hand-drawn turn reuse that same opening.
"""
from functools import wraps
import sys
import numpy as np
import skia as sk
import motion
from motion_eyes import _surface
from paper import shape, pm, S

INK = 0xff152443
BODY = 0xfffef2e3
PEACH = 0xfff9d9bf

# The short curl on her cheek keeps a narrow opening above the jaw.
MASK=shape((702.,532.7),(712.5,515.),(712.5,503.2),(732.,503.2),(765.4,467.5),(779.6,466.3),(777.8,527.5),(793.,557.1),(757.7,575.35),(750.,581.),(689.,591.),(698.,551.8),(709.8,544.4),())
cheek=shape((695.1,545.48),
    (709.3,536.68,723.42,526.63,735.28,518.49),
    (737.89,516.7,741.05,517.29,744.12,519.95),
    (758.6,532.48,772.17,551.92,785.94,575.17),
    (820.,537.1),(803.04,432.09),(690.26,451.32),())
shade=shape((728.23,523.41),
    (741.32,514.83,757.6,505.17,770.49,491.26),
    (766.07,502.73,760.65,514.8,760.36,525.32),
    (760.14,533.22,764.88,542.77,768.82,546.83),
    (745.2,522.55),(737.85,518.38),())
facecurl=shape((714.1,497.65),(720.48,497.77),
    (722.84,504.64,726.18,507.95,729.23,510.42),
    (723.98,509.19,717.6,506.18,714.1,497.65),())
join=shape((699.1,545.45),
        (714.08,536.1,723.21,530.61,733.48,523.02),
        (738.4,519.38,741.09,520.36,746.27,525.86),
        (757.08,537.35,768.61,554.14,775.78,565.54),
        (778.31,569.54,780.57,573.67,782.51,578.05),
        (787.99,576.65),
        (785.81,571.51,783.69,567.26,780.85,562.62),
        (772.82,549.15,758.27,530.09,747.45,518.79),
        (743.49,514.65,745.54,512.93,751.3,507.1),
        (744.82,512.13,721.41,525.57,701.16,538.55),
        (697.08,541.21,693.21,543.76,689.2,546.17),())


def _chin(out):
    sf = _surface(out)
    c = sf.getCanvas()
    c.save()
    c.clipPath(MASK, False)
    c.clear(sk.ColorTRANSPARENT)
    c.drawPath(cheek, pm(BODY))
    c.drawPath(shade, pm(PEACH,.84))
    c.drawPath(join, pm(INK))
    c.drawPath(facecurl, pm(INK))
    c.restore()
    sf.flushAndSubmit()


class _Layer:
    def __init__(self, v):
        self.v = v

    def __getattr__(self, key):
        return getattr(self.v,key)


class _Hair(_Layer):
    """The pair of strokes at the old neck pivot leaves with the obsolete tips."""
    def __init__(self, v, matte):
        super().__init__(v)
        self.matte = matte

    def clipshape(self, path, *args, **kw):
        return self.v.clipshape(self.matte, *args, **kw)

    def curve(self, pts, *args, **kw):
        if pts and pts[0] in ((758.,514.), (739.,527.)):
            return
        return self.v.curve(pts,*args,**kw)


class _Bridge(_Layer):
    """Join the painted contour to the fixed shoulder on a common tangent."""
    _x = np.arange(45,dtype=np.float64)

    def __init__(self, v, profile, bone):
        super().__init__(v)
        self.idx = 0
        cel = np.asarray(profile.mt._rig('touch').cel)
        # Sample the centre of the stroke on two rows of the posed head,
        # before the 3-D pitch. These rows cross no hair or neckline now.
        def centre(y, fallback):
            row = cel[y,740:785]
            ink = np.maximum(0.,row[:,3].astype(np.float32)-row[:,2]-20.)
            mass = float(ink.sum())
            x = 740.5+float(ink @ self._x)/mass if mass>1. else fallback
            return profile.aim(bone,x,y+.5)
        self.top = centre(528,749.3)
        self.start = centre(534,754.4)

    def curve(self, pts, *args, **kw):
        self.idx += 1
        if self.idx > 2:
            return self.v.curve(pts,*args,**kw)
        from indicate import xy
        a = self.start
        end = 784.22+579.8j
        d = abs(end-a)
        direction = (a-self.top)/max(abs(a-self.top),.1)
        p = a+direction*min(d*.166,19.)
        q = end-(.49+.87j)*max(15.,d*.262)
        if self.idx == 1:
            # Keep both sides of the shirt and the distant neckline.
            pts = list(pts)
            pts[0] = xy(self.top+1.-1j)
            pts[-2] = (*xy(q),*xy(p),*xy(a))
            return self.v.curve(pts,*args,**kw)
        return self.v.curve([xy(self.top),xy(a),(*xy(p),*xy(q),*xy(end))],INK,5.78)


class _Jaw(_Layer):
    """The first key of the turn carries the short profile line of the held cel.

    Use the new cheek's own arc and give the tapered end back as the ear turns.
    The earlier parts of the contour, including the nose and chin, stay intact.
    """
    def __init__(self,v,u):
        super().__init__(v)
        self.leave = 1.-S(u,.003,.497)

    def path(self,path,colour,w=0.,*args,**kw):
        if w!=6.08 or self.leave < .01:
            return self.v.path(path,colour,w,*args,**kw)
        arc = sk.PathMeasure(path,False)
        stop = arc.getLength()-149.7*self.leave
        length = 24.*self.leave
        pen = sk.Path()
        arc.getSegment(0.,stop-length,pen,True)
        self.v.path(pen,colour,w,*args,**kw)
        a,b = [],[]
        for u in np.linspace(0.,1.,14):
            tip,tangent = arc.getPosTan(stop-length*(1.-u))
            half = .5*w*(1.-u*u)
            dx,dy = half*tangent.y(),-half*tangent.x()
            a.append(sk.Point(tip.x()+dx,tip.y()+dy))
            b.append(sk.Point(tip.x()-dx,tip.y()-dy))
        end = sk.Path()
        end.addPoly(a+b[::-1],True)
        return self.v.path(end,colour,0.)


def _return():
    import liftcoat as profile
    import arcface
    import twinpin26 as take
    from nacre6_cut import Turn
    # The cutting edge lies in the stroke, perpendicular to its motion.
    gate = sk.Path().addRect(sk.Rect.MakeLTRB(730.,534.2,779.,578.))
    edge = sk.Op(profile.outline,gate,sk.PathOp.kDifference_PathOp)
    upper, fitted = profile.upper, profile.fitted

    @wraps(upper)
    def hair(v, image):
        if 196.64 < take.clock < 199.19:
            v = _Hair(v,edge)
        return upper(v,image)

    @wraps(fitted)
    def collar(v, bone):
        if 196.64 < take.clock < 199.19:
            v = _Bridge(v,profile,bone)
        return fitted(v,bone)

    profile.upper, profile.fitted = hair, collar

    # Carry the same silhouette into the next set of hand-drawn keys.
    # The far tuft is fully hidden. Let the cheek curl unroll as she turns.
    back, trace, oldshade = arcface.Face.draw, arcface.Face.path, Turn.draw

    @wraps(back)
    def rear(fig, left, right, *args, **kw):
        if 198.84 < take.clock < 199.16 and left.startswith('M1232 687 Q1257 759 1189 770'):
            return
        return back(fig,left,right,*args,**kw)

    @wraps(trace)
    def tip(fig, left, right, *args, **kw):
        path = trace(fig,left,right,*args,**kw)
        if not (198.84 < take.clock < 199.16 and 0. <= fig.u < .494):
            return path
        if left.startswith('M1009 381 C984 244') and path.countPoints()==31:
            d = 1.-S(fig.u,.036,.376)
            delta = {15:(0.,-14.*d),16:(2.*d,-39.*d)}
        elif left.startswith('M1334 474 C1394 595') and path.countPoints()==7:
            d = 1.-S(fig.u,.01,.494)
            delta = {2:(11.3*d,8.*d),3:(-8.64*d,-39.1*d),4:(17.52*d,3.*d)}
        else:
            return path
        pts = path.getPoints(path.countPoints())
        for i,(x,y) in delta.items():
            pts[i] = sk.Point(pts[i].x()+x,pts[i].y()+y)
        return sk.Path.Make(pts,path.getVerbs(),[],path.getFillType())

    @wraps(oldshade)
    def warm(fig, left, right, *args, **kw):
        # Use the existing cast under the turning jaw. Hand it back as
        # soon as its own warmth takes over. Auricle and nuzzle are unchanged.
        if (198.84 < take.clock < 199.16 and 0. <= fig.u < .416
                and left.startswith('M1235 709 L1282')):
            h = fig.path('M1215 674 C1298 652 1341 665 1379 620 C1357 685 1322 730 1293 731 Q1247 723 1215 674 Z',
                         'M1043 811 C1101 801 1187 764 1274 709 C1181 797 1126 862 1096 867 Q1063 875 1043 811 Z',
                         fig.turn,roundness=.254,lift=2.)
            with fig.v.at():
                fig.v.clipshape(fig.neck)
                fig.v.path(h,PEACH,0.,.85*(1.-S(fig.u,.005,.416)))
        return oldshade(fig,left,right,*args,**kw)

    arcface.Face.draw, arcface.Face.path, Turn.draw = rear,tip,warm

    cheekart = Turn.cheek
    @wraps(cheekart)
    def turn(fig):
        if not (198.84 < take.clock < 199.16 and 0. <= fig.u < .497):
            return cheekart(fig)
        canvas = fig.v
        try:
            fig.v = _Jaw(canvas,fig.u)
            return cheekart(fig)
        finally:
            fig.v = canvas

    Turn.cheek = turn



def install():
    # The separate pitch rig is only present in Focusing and NightLetter.
    profile = sys.modules.get('liftcoat')
    if getattr(profile,'_auricle',False) and not getattr(profile,'_noon68_lift',False):
        _return()
        profile._noon68_lift = True
    previous = motion.animate_face
    if getattr(previous,'_noon68_profile',False):
        return

    @wraps(previous)
    def actor(name,t,out,outside,mirrored=False):
        if (name=='touch' and (7417.5<t*60<7676.5 or 11651.5<t*60<11946.5)
                and not outside(688,465,797,592)):
            _chin(out)
        return previous(name,t,out,outside,mirrored)

    actor._noon68_profile=True
    motion.animate_face=actor
