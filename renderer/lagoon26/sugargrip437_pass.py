"""Keep the two contacts, let the finger joints take the weight of the cloud.

Append to Cirrus71_02, Nougat02, Fleece84_01 and Unwrap92_01. Existing
cloud, candy, pad shadows, folded fingers and release still own their timing.
"""
from contextvars import ContextVar
from functools import wraps
from math import acos, atan2, cos, hypot, radians, sin

import numpy as np
import gesture
import marzipan39 as rear
import sugargrip as hand
from acting_curves import Curve
from indicate import turn, xy
from paper import N, S, op


_frame = ContextVar('sugargrip437', default=None)

# A little give on landing, followed by a firmer pinch as the cloud turns.
# The near pad leads. The thumb relaxes first at the end.
_index = Curve(2175.9,23., 2183.,28.5, 2193.,24.6, 2202.,24.8, 2214.,27.5,
               2221.,28.2, 2226.,27.8, 2231.,26.7, 2237.,32.)
_thumb = Curve(2178.,23., 2187.,27.8, 2196.,24.6, 2202.,24.8, 2215.,29.9,
               2223.,27.1, 2228.,26.4, 2232.,26.8, 2236.,36.)
_dx = Curve(2176.,0., 2183.,-1.4, 2191.,1.6, 2201.,.8, 2213.,-1.6,
            2225.,1.3, 2232.,.5, 2237.,0.)
_dy = Curve(2176.,0., 2183.,5.4, 2192.,-4.6, 2201.,-.3, 2213.,5.7,
            2225.,-5.6, 2232.,-1.2, 2237.,0.)
_front = Curve(2176.,0., 2186.,.63, 2194.,.27, 2201.,.36, 2213.,.76,
               2224.,1., 2230.,.72, 2237.,0.)
_back = Curve(2179.,0., 2188.,.61, 2195.,.29, 2203.,.33, 2215.,.71,
              2225.,.96, 2230.,.64, 2236.,0.)
_tuck = Curve(2176.,0., 2185.,.75, 2195.,.13, 2203.,.27, 2216.,.81,
              2225.,1., 2233.,.30, 2237.,0.)


def _pulse(n, a, b, c, d):
    return S(n, a, b) * (1. - S(n, c, d))


def _place(chain, side, move, target, weight):
    # Combine the last two segments with the desired distal bend. Solve
    # the other joint from their resultant. Preserve the actual projected
    # segment lengths and both original contact centres in cloud space.
    root = chain[0]
    tip = chain[3] - move
    vectors = np.diff(chain, axis=0)
    a, b, c = np.linalg.norm(vectors, axis=1)
    u, v = vectors[1:]
    old = atan2(u[0]*v[1] - u[1]*v[0], u @ v)
    bend = old + weight * (side * radians(target) - old)
    tail2 = b*b + c*c + 2.*b*c*cos(bend)
    gap = tip - root
    length = hypot(*gap)
    angle = acos(max(-1., min(1., (a*a + length*length - tail2)/(2.*a*length))))
    axis = atan2(gap[1], gap[0]) - side*angle
    first = root + a*np.array((cos(axis), sin(axis)))
    delta = tip - first
    axis = atan2(delta[1], delta[0]) - atan2(c*sin(bend), b + c*cos(bend))
    second = first + b*np.array((cos(axis), sin(axis)))
    chain[1:] = first, second, tip


def _cushion(chain, side, original, weight):
    # Use the original path layout so the wrist, rear shadow and the
    # warm crescent on the cotton all read the same softened contour.
    if weight <= 0.:
        return original
    u, w, y = map(hand.norm, np.diff(chain, axis=0))
    d, g, h = (hand.perp(v, side) for v in (u, w, y))
    first = np.asarray(original[2][-2:]) - 23.*w
    second = np.asarray(original[4][-2:]) - 12.*y
    inner = np.asarray(original[7][-2:]) - 10.*y
    tip = chain[3]
    r = 37. if side > 0 else 27.6
    rows = original.copy()

    def draw(i, a, b, end):
        cubic = hand.cubic(a, b, end)
        rows[i] = tuple(x + (z-x)*weight for x, z in zip(original[i], cubic))

    draw(1, original[1][:2], first-67.*u-2.*d, first-31.*u)
    draw(2, first-5.*u, first+6.*w, first+33.*w)
    draw(3, first+52.*w-2.2*g, second-42.*w-1.8*g, second-22.*w)
    draw(4, second-5.5*w-1.65*g, second+5.7*y-1.65*h, second+19.*y)
    corner = tip + (.762*h + .566*y)*r
    heel = tip + (-1.137*h + .108*y)*r
    draw(5, second+36.*y-1.2*h, tip+(.134*y+1.044*h)*r, corner)
    draw(6, corner+(.50*y-.56*h)*r, heel+(.98*y+.197*h)*r, heel)
    draw(7, heel-18.*y-5.8*h, inner+33.*y-7.6*h, inner+13.*y)
    draw(8, inner+5.*y, inner-5.5*w, inner-17.*w)
    if side < 0:
        upper = np.asarray(original[9][-2:]) - 16.*w
        draw(9, inner-39.*w-1.6*g, upper+40.*w-1.7*g, upper+21.*w)
        draw(10, upper+6.*w, upper-6.*u, upper-17.*u)
    return rows


def install():
    take = gesture.cotton
    if getattr(take, '_sugargrip437', False):
        return
    previous, pad = hand.pose, hand.pad
    digit, folded = rear.digit, rear.folded

    @wraps(previous)
    def pose(t):
        actor = previous(t)
        n = _frame.get()
        if n is not None:
            move = 1.14*np.array((_dx(n), _dy(n)))
            actor.origin = tuple(np.asarray(actor.origin) + move)
            _place(actor.i, -1, move, _index(n), _pulse(n, 2176., 2182., 2232., 2237.))
            _place(actor.j, 1, move, _thumb(n), _pulse(n, 2178., 2184., 2232., 2236.))
        return actor

    @wraps(pad)
    def skin(chain, side=1):
        original = pad(chain, side)
        n = _frame.get()
        if n is None:
            return original
        pressure = _front(n) if side < 0 else _back(n)
        return _cushion(chain, side, original, .76*pressure)

    @wraps(digit)
    def curl(actor, i=2):
        p, r = digit(actor, i)
        n = _frame.get()
        if n is None:
            return p, r
        amount = .8*_tuck(n - 1.20*i)*(1. - S(n, 2232., 2237.))
        if not amount:
            return p, r
        pivot = complex(40., -112.) if i != 2 else complex(76., -108.)
        rot = r*turn((-7.4, -4.7, -1.4)[i]*amount)
        return p + (r-rot)*pivot - 1j*(5., 4., 2.)[i]*amount, rot

    @wraps(folded)
    def rim(v, actor, i):
        result = folded(v, actor, i)
        n = v.t*60.
        if i == 0 and 2161.1 < n < 2196.:
            # The middle finger enters behind the index. Continue its
            # existing dark edge under the near finger until it is hidden.
            p, r = curl(actor, i)
            a, b = (p + r*z for z in (-13.-82.j, -4.-101.j))
            alpha = _pulse(n, 2161.1, 2163.7, 2191., 2196.)
            hand.line(v, [xy(b), xy(a)], 6.4*abs(r), op(N, alpha))
        return result

    @wraps(take)
    def cotton(v, *args, **kwargs):
        n = v.t*60.
        if not 2176. < n < 2237.:
            return take(v, *args, **kwargs)
        token = _frame.set(n)
        try:
            return take(v, *args, **kwargs)
        finally:
            _frame.reset(token)

    hand.pose, hand.pad = pose, skin
    rear.digit, rear.folded = curl, rim
    cotton._sugargrip437 = True
    gesture.cotton = cotton
