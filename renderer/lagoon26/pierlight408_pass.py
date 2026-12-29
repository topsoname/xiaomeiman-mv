"""Hold the kitten's weight on the girl's arm while they watch the star.

Append to the unaltered HeartPier89_02, ScarletSwell03, Follow75_01 and
Follow75_02. The cat is inked on the native wharf cel before moonlight.
The original shoulder response and both gaze rigs run at their own times.
"""
from functools import wraps
import cv2
import numpy as np
from paper import S, sk, sampler, Paper, shape
import wharf
import wakeglint
import nearside265_pass as nuzzle


FIRST = 9833.
LAST = 9959.49


def _rest(n):
    # Start at the last low contact of the existing sniff. Keep the cheek
    # against the arm as the ear rises. The chest follows three frames
    # later; retain 83 percent of its weight without moving the rump.
    ear = S(n, 9844., 9865.)
    weight = S(n, 9855., 9874.)
    breath = S(n, 9869., 9891.)
    lift = S(n, 9859., 9885.)
    chest = S(n, 9862., 9890.)
    # The girl's shoulder follows the star over her planted wrist.
    # Let the cat stay in light contact as its own gaze starts to dip.
    look = S(n, 9901., 9938.)
    dx = -106.2 - 6.8*ear - 1.6*weight - 2.6*lift - 6.5*look
    dy = 56.5 - 4.*ear + 4.5*weight - .7*breath - 16.7*lift + 7.1*look
    roll = -12.5 + 16.8*ear - 1.1*breath + 5.25*lift - 1.6*look
    return 1.-.16*lift, 1.-.17*chest, dx, dy, roll


def _arm(pix):
    # Extract the existing forearm before drawing the kitten behind it.
    # The faint right-hand cast is kept off the hair, wrist and fingertips.
    matte = pix[599:878, 516:667, 3].copy()
    x = np.arange(516., 667., dtype=np.float32)[None]
    y = np.arange(599., 878., dtype=np.float32)[:, None]
    keep = np.clip((x - (533. + .16*(y - 632.)))*.16, 0., 1.)
    edge = np.uint8(np.rint(matte*keep))
    edge = cv2.copyMakeBorder(edge, 0, 0, 0, 34, cv2.BORDER_CONSTANT)
    mask = wakeglint.soft(wakeglint.shift(edge, 20., 9.), 2.1)
    window = np.clip((y - 641.)*.022, 0., 1.)*np.clip((857. - y)*.027, 0., 1.)
    return np.rint(mask*window*(1. - edge/255.)).astype('uint8')


def _hold(surface, n, rise=19.3):
    # Continue the same key drawing. Keep the turning head in the local
    # cel so the native gaze, ear and whiskers follow the falling light.
    pose = _rest(n)
    _, _, dx, dy, roll = pose
    cel = surface.makeImageSnapshot()
    c = surface.getCanvas()
    v = Paper(c, n / 60.)
    with v.at():
        v.clip(534., 564., 395., 324.)
        c.drawRect(sk.Rect.MakeLTRB(667., 570., 927., 888.),
                   sk.Paint(BlendMode=sk.BlendMode.kClear))
        c.saveLayer(None, sk.Paint(BlendMode=sk.BlendMode.kDstOver))
        try:
            nuzzle._body(v, pose)
            with v.at(767. + dx, 728. + dy, 1., roll):
                c.translate(-767., -728.)
                # Let the upper streamer leave the contour of the back.
                angle = 8.65 - rise*S(n, 9844., 9865.)
                with v.at(808., 726., 1., angle):
                    c.translate(-808., -726.)
                    v.clipshape(shape(
                        (805., 719.8), (833., 710.), (855., 700.), (920., 699.),
                        (920., 804.), (856., 804.), (833., 768.), (818., 748.),
                        (804., 734.), ()))
                    c.drawImage(cel, 0., 0., sampler('best'))
                v.clipshape(shape(
                    (669., 570.), (935., 570.), (935., 697.), (845., 697.),
                    (823., 709.), (812., 717.), (811., 737.), (802., 736.),
                    (793., 731., 744., 730., 725., 735.), (680., 724.), ()))
                c.drawImage(cel, 0., 0., sampler('best'))
        finally:
            c.restore()


def install():
    prior = wakeglint.details
    if getattr(prior, '_pierlight408', False):
        return
    already = getattr(prior, '_nearside265', False)
    first_draw = nuzzle._seated

    @wraps(first_draw)
    def draw(surface, n):
        if not FIRST < n < LAST:
            return first_draw(surface, n)
        mask = _arm(wharf.plate()[0])
        if n > 9844.:
            _hold(surface, n)
        else:
            first_draw(surface, n)
        paint = sk.Paint(Color=0xff183969, BlendMode=sk.BlendMode.kSrcATop)
        paint.setAlphaf(.145*S(n, FIRST, 9841.))
        surface.getCanvas().drawImage(
            wakeglint.skin(mask), 516., 599., sampler('linear'), paint)

    @wraps(prior)
    def light(v, surface, pix, night, mode):
        n = v.t*60.
        if (night and mode == wharf.SIDELIGHT and FIRST < n < LAST
                and (not already or n >= 9884.4)):
            draw(surface, n)
        return prior(v, surface, pix, night, mode)

    # On the first reel the existing foreground painter calls draw itself.
    # The following three only carry the turning heads, so call it here.
    nuzzle._seated = draw
    light._pierlight408 = True
    wakeglint.details = light
