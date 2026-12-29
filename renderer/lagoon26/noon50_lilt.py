"""The open palm stays on the pier as the girl leans after the star.

Append to StarGaze01 after noon25_witness on [9885,9975). No day rig,
seat, camera, water, text, lamp or star paths are changed.
"""
from functools import lru_cache, wraps
from math import cos, sin, radians
import cv2
import numpy as np

import motion
from motion import _ease as ease
from paper import Paper, sk, sampler, S
import wharf
import purring
import noon25_witness as gaze

WRIST = (635.,907.)


def _lift(n, a, b, c):
    return S(n,a,b)*(1.-S(n,b,c))


def _reach(t):
    # The head starts at 9889. Weight follows over the planted wrist,
    # easing off by a small fraction of a degree as the circles widen.
    n = 60.*t
    return 3.37*S(n,9893.,9941.)+.14*_lift(n,9905.,9937.,9952.)


def _neck(t):
    # Carry the pivot of the original look, not the angle of her face.
    theta = radians(-_reach(t))
    c, s = cos(theta)-1., sin(theta)
    x = gaze.GIRL[0]-WRIST[0]
    y = gaze.GIRL[1]-WRIST[1]
    return c*x-s*y, s*x+c*y


def _bob(t):
    n = 60.*t
    return _lift(n,9896.,9926.,9948.)-.21*_lift(n,9936.,9953.,9968.)


def _kerchief(t):
    n = 60.*t
    return _lift(n,9901.,9932.,9955.)-.17*_lift(n,9940.,9954.,9969.)


def _hem(t):
    n = 60.*t
    return _lift(n,9905.,9937.,9957.)-.21*_lift(n,9942.,9959.,9971.)


class _Shoulders(motion._Field):
    """Move the previous head, hair and scarf controls along with their roots.

    Compose displacement vectors only. The original ink still takes one
    sample even at the fine dark line under the chin. The seat and the cat
    have their own motion and are never carried along by this gesture.
    """

    def __init__(self, rig):
        self.attached = tuple(g for g in rig.fields if g.rect[1] < 530)
        super().__init__((124,0,941,894), rig.size, 4)
        rig.fields.append(self)

    def evaluate(self, t, work):
        field = super().evaluate(t,work)
        if not _reach(t):
            return field
        x, y, width, _ = self.rect
        # The limits include the extreme motion of the free ribbon tip.
        height = 626
        change = np.zeros((height,width,2),np.float32)
        for g in self.attached:
            i, j, w, h = g.rect
            p, q = i-x, j-y
            # This cel has already evaluated the original local fields.
            # Replace each native offset by the one at the moving root.
            shift = g.buf.reshape(h,w,2)-g.base
            lo, top = max(0,p-46), max(0,q-34)
            hi, end = min(width,p+w+14), min(height,q+h+27)
            uv = field[top:end,lo:hi]-np.array((i,j),np.float32)
            change[top:end,lo:hi] += cv2.remap(shift,uv,None,cv2.INTER_LINEAR)
            hi, end = min(width,p+w), min(height,q+h)
            change[q:end,p:hi] -= shift[:end-q,:hi-p]
        field[:height] += change
        return field


def _bind(rig):
    gaze.rigging(rig)
    f = _Shoulders(rig)
    x, y = f.x, f.y

    # Clear the whiskers and swivelled ear. The right arm turns about
    # the hand while the sleeve and left waist absorb most of the twist.
    free = 1.-ease(592.,627.,y+.36*(x-625.))*ease(619.,664.,x)
    arm = ease(451.+.123*(y-635.),524.+.105*(y-635.),x)
    chest = ease(790.,534.,y)
    elbow = ease(879.,805.,y)
    load = free*(chest+(1.-chest)*elbow*arm)
    crown = ease(437.-14.*ease(366.,548.,x),322.-16.*ease(391.,536.,x),y)
    ends = ease(537.,826.,x)
    gaze.hinge(f,WRIST,lambda t:(-_reach(t),0.,0.),load*(1.-crown))
    gaze.hinge(f,gaze.GIRL,lambda t:(0.,*_neck(t)),crown*(1.-ends))
    gaze.hinge(f,gaze.GIRL,lambda t:(0.,*_neck(t)),crown*ends,.155)

    # One pass of wind. The hair rises first, then the two ends of the
    # scarf. Only the free edge of the skirt clears its resting place.
    lift = ease(548.,827.,x)*ease(397.,314.,y)*ease(43.,143.,y)
    collar = ease(476.,638.,x)*ease(360.,430.,y)*ease(581.,496.,y)
    ribbon = ease(608.,779.,x)*free*ease(386.,458.,y)
    f.pose(_bob,2.2*lift,-17.1*lift)
    f.pose(_kerchief,1.42*collar+3.7*ribbon,-7.2*collar-12.3*ribbon)
    h = rig.patch((51,745,260,1097),5)
    edge = ease(786.,946.,h.y)*ease(232.,98.,h.x)
    folds = ease(852.,976.,h.y)*ease(1054.,959.,h.y)
    h.pose(_hem,edge*4.8,-edge*(4.6+7.18*folds))


@lru_cache(maxsize=1)
def _player():
    return motion._Rig('together',bind=_bind)


class _Details(gaze.Details):
    def curve(self, pts, *args, **kwargs):
        # Carry the hand-inked smile with the cheek, leave the cat's
        # independent ear and head tilt under their original controls.
        if pts[0] == (357.1,250.7):
            with self.v.at(*_neck(self.v.t)):
                return super().curve(pts,*args,**kwargs)
        return super().curve(pts,*args,**kwargs)


def install():
    before = gaze.stage
    if getattr(before,'_noon50_lilt',False):
        return

    @wraps(before)
    def stage(v,u):
        if not (9893. < v.t*60. < gaze.LAST and abs(v.t-u-163.01)<.0001):
            return before(v,u)
        from backpleat import sea_collars
        pix, surface, _ = wharf.plate()
        c = surface.getCanvas()
        c.clear(0)
        q = Paper(c,v.t)
        with q.at():
            for exclude in (wharf.edge(),purring.unhook(),gaze.cut(v.t)):
                q.clipshape(exclude,True)
            _player().render(c,v.t,sea_collars(3),1024.,1536.,
                             sk.Paint(AntiAlias=True),sampler('linear'))
        purring.ear(_Details(q),u,'dusk')
        purring.rump(q)
        purring.tail(q,purring.wrap(u,'dusk'))
        return pix,surface

    stage._noon50_lilt = True
    gaze.stage = stage
