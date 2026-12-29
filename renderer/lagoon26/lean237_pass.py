"""Shared look on the quay. Install after the existing moonwatch acting stack.

Carry the last look of the embrace into the reverse shot. Meet the cat's
eyes, use the joint blink to look away, then allow the chin to rise. The
collar, paws, moon and passing star retain all of their original marks.
"""
from copy import copy
from functools import wraps
from math import radians
import sys

from indicate import turn, xy
from paper import Paper, S, imagefile, sampler, shape
import listen_turn as cue
import moonwatch as m
import motion

# In moonwatch's original drawing coordinates. Forelock, nose, flower and
# iris share one rigid level. Only the lower contour of the nape is redrawn.
ORIGIN = 582. + 516.j
PIVOT = 588. + 439.j
STEP = 6.82 + 3.06j
ANGLE = 8.25
PIN = 639.72 + 201.j


def bow(f):
    return (.924 + .076 * S(f, 7680., 7707.5)) * (1. - S(f, 7707.5, 7729.))


def near(f):
    # The change of focus is concealed by the lids.
    return 1. - S(f, 7705.65, 7708.25)


def turn_level(f):
    w = bow(f)
    r = -ANGLE * w
    root = PIVOT + (ORIGIN - PIVOT) * turn(r) + STEP * w
    angle = r + m.tilt(f / 60. - m.ZERO)
    return lambda z: root + (z - ORIGIN) * turn(angle), angle


def shared_blink():
    blink0 = m.blink
    watch0 = cue.watch

    def blink(t):
        f = (t + m.ZERO) * 60.
        if not 7675. < f < 7729.:
            return blink0(t)
        delay = 8.25 - .138 * (f - 7698.95)
        return blink0(t - delay / 60.) * (1. - .136 * near(f))

    @wraps(watch0)
    def watch(t):
        f = (t + m.ZERO) * 60.
        view, center = watch0(t)
        if not 7675. < f < 7720.:
            return view, center
        # The cat closes first and opens slightly later. Shorten only
        # the closed hold. Keep the curved eyelids of noon17_share.
        delay = 10.55 - 5.5175 * S(f, 7703.45, 7708.6825)
        delay *= 1. - S(f, 7716.3325, 7720.)
        changed = copy(view)
        changed.eyelid = watch0(t - delay / 60.)[0].eyelid
        return changed, center

    m.blink = blink
    cue.watch = watch


def look(v, t, k):
    if k < .001:
        return m.lashes(v, t)
    eye = copy(v)

    def at(x=.0, y=.0, s=1., r=.0, vv=None):
        # Pivot only the iris, preserving both glints and the inked lids.
        if r == 23.8 and 500. < x < 507.:
            return v.at(x + 1.54*k, y + 13.6*k, s*(1. + .16*k),
                        r - 28.28*k, 1. - .233*k)
        return v.at(x, y, s, r, vv)

    eye.at = at
    return m.lashes(eye, t)


CAP = shape((357., -24.), (367., 258.), (421.8, 279.), (421.8, 409.),
            (489., 493.), (502., 522.), (553., 522.), (639., 524.),
            (650., 524.), (660., 536.), (845., 528.), (1322., 548.),
            (1322., -24.), ())


def nape(w):
    # Slip the moving joint under the dark curl behind the ear.
    return shape((494., 438.8), (538., 438.8), (606., 491.8), (623., 490.5),
                 (637.4 - 3.7*w, 492.15 - 11.65*w), (643.4 - w, 495.9 - 2.9*w),
                 (644., 507.), (646.1, 523.), (483., 530.), ())


def neck(v, point, w):
    a = point(519.43 + 438.9j)
    b = point(637.68 - 2.43*w + 1j*(488.15 - 5.15*w))
    start = a + complex(8.52 - .78*w, 22. - 4.55*w)
    end = complex(530.12 - .32*w, 502.)
    back = b + complex(1.24 - 6.27*w, 15.75 + .25*w)
    front = [xy(a), (*xy(start), *xy(end), 526.77, 524.)]
    rear = [xy(b), (*xy(back), 641.4, 515., 643.9, 525.)]
    v.curve(front + [(643.9,525.), (641.4,515., *xy(back), *xy(b)),
                    xy(point(628.+470.j)), xy(point(536.+429.j)), ()], m.SKIN)
    v.curve(front, m.BLUE, 4.82)
    v.curve(rear, m.BLUE, 5.43)


def head(v, f):
    m.erase(v, CAP)
    point, r = turn_level(f)
    w = bow(f)
    neck(v, point, w)
    with v.at(*xy(point(0.j)), 1., r):
        with v.at():
            v.clipshape(m.head())
            v.clipshape(nape(w), True)
            v.c.drawImage(imagefile('lunar'), 0., 0., sampler('best'))
        # Same tip as the existing drawing, before the local wind field.
        m.line(v, [(973.,256.), (1024,257,1041,247,1076,226),
                   (1055,247,1024,267,1001,273)])
        look(v, f / 60. - m.ZERO, near(f) * 1.04)


def loose_hair():
    old = m.wind

    @wraps(old)
    def rig(r):
        old(r)
        # The far locks hang down instead of rising as one with the skull.
        # Their 3- and 6-frame delays are sampled in the same pass as the wind.
        field = r.patch((648,0,1334,562), 7)
        w = motion._ease(693.,1064.,field.x) * motion._ease(538.,413.,field.y)

        def drift(t):
            f = t * 60.
            if not 7675. < f < 7735.:
                return 0.
            trail = .34 * (.58 * bow(f - 3.) + .42 * bow(f - 6.))
            return radians(ANGLE) * (bow(f) - trail)

        field.pose(drift, -(field.y - 331.) * w * .35, (field.x - 588.) * w)

    m.wind = rig
    motion._rig.cache_clear()


def flower():
    # The light from the existing travelling star meets the new pin position
    # in both the portrait pass and the separately drawn petal reflections.
    honey = sys.modules.get('harbor6_honey')
    if honey and not getattr(honey.pin, '_lean237', False):
        pin0 = honey.pin

        @wraps(pin0)
        def pin(u, pan):
            p = pin0(u, pan)
            f = (u + m.ZERO) * 60.
            if not 7675. < f < 7729.:
                return p
            old = ORIGIN + (PIN - ORIGIN) * turn(m.tilt(u))
            point, _ = turn_level(f)
            return p + (.718 + .045*pan) * (point(PIN) - old)

        pin._lean237 = True
        honey.pin = pin

    rose = sys.modules.get('dogrose35')
    if rose and not getattr(rose.hairpin, '_lean237', False):
        petal0 = rose.hairpin

        @wraps(petal0)
        def petals(v, *args, **kw):
            f = v.t * 60.
            if not 7675. < f < 7729.:
                return petal0(v, *args, **kw)
            w = bow(f)
            with v.at(*xy(PIVOT + STEP*w), 1., -ANGLE*w):
                v.c.translate(-PIVOT.real, -PIVOT.imag)
                return petal0(v, *args, **kw)

        petals._lean237 = True
        rose.hairpin = petals


def install():
    flower()
    previous = m.original
    if getattr(previous, '_lean237', False):
        return
    shared_blink()
    loose_hair()

    @wraps(previous)
    def girl(c, absolute):
        previous(c, absolute)
        f = absolute * 60.
        if 7675. < f < 7729. and bow(f) > .00001:
            head(Paper(c, absolute), f)

    girl._lean237 = True
    m.original = girl
