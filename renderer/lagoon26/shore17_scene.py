"""Three harbour gulls bank into the same turn as the train.
Add after the two existing Cape passes. No change to the carriage or its reflection.
"""
from cmath import rect
from copy import copy
from dataclasses import replace
from functools import lru_cache
from math import floor, hypot, radians

from paper import S, lerp
import coastline as sea
import harbourgull as gull
import quay
import saltcurve as bay


def bank(q, gain, yaw, lean, lift):
    return replace(q, yaw=lerp(q.yaw, yaw, gain), bank=lerp(q.bank, lean, gain),
                   air=lerp(q.air, lift, gain))


def project(time, outside, j):
    # Track motion brakes for the match cut. Let the gulls carry some of
    # their own momentum until hidden by the glass.
    u = outside + .33 * max(0., time - 43.081 - outside)
    z, size, q = quay.stage(u, j)
    a = u - quay.POLES[j].fly
    if a <= -.137:
        return z, size, q, 0., 0.

    # Same takeoff, same toe lock. Shorten the first recovery near the foam.
    draw = S(a, -.137, -.022) * (1. - S(a, .077, .163))
    pull = S(a, .188, .379) * (1. - S(a, .467, .592))
    flex = q.power * (1. - (.354, 0., .192)[j] * draw - (.314, .244, .082)[j] * pull)
    lift = gull.BOB(q.f) * S(a, .093, .326) * (flex - q.power)
    arc = S(a, .084, .39) * (1. - S(a, .727, 1.06))
    z += 1j * ((19.9, 13., 3.)[j] * arc + 9. * lift)
    q = replace(q, power=flex, tilt=q.tilt - 4.2 * lift)

    if j == 0:
        # In silhouette the far wing should not continue the line of the beak.
        z += 10.9j * S(a, .756, 1.223)
        turn = .24 * S(a, .183, .345) + .76 * S(a, .641, .886)
        turn *= 1. - .328 * S(a, 1.136, 1.343) * (1. - S(a, 1.414, 1.661))
        q = bank(q, turn, 33., -22., .26)
    elif j == 1:
        turn = S(a, .651, 1.001) * (1. - S(a, 1.337, 1.573))
        q = bank(q, turn, 35., -17., .392)
    else:
        # Leader turns first, keeping both primaries inside the right edge.
        z += -46. * S(a, .332, 1.102) + 23.j * S(a, .338, 1.194)
        turn = S(a, .407, .976)
        size *= 1. - .098 * turn
        q = bank(q, turn, 28., -23., .54)
        lean = S(a, .409, .719) * (1. - S(a, .742, 1.08))
        catch = S(a, .706, .951) * (1. - S(a, .982, 1.136))
        q = replace(q, tilt=lerp(q.tilt, -38., S(a, .481, 1.373)),
                    cycle=q.cycle - .054 * S(a, .393, 1.107),
                    power=lerp(q.power, .118, turn) * (1. - .622 * catch),
                    bank=q.bank - 5.9 * lean, yaw=q.yaw + 2.892 * catch)

    # Head still directs the flight. Feet trail only after the leg impulse.
    free = S(a, .218, .597)
    pitch = q.tilt * (.346 if j == 2 else .181) * S(a, .457, 1.079) * free
    fold = free * (9.2 + 3.7 * S(a, .422, 1.061))
    return z, size, q, pitch, fold


def draw(v, q, pitch, fold):
    if not (pitch or fold):
        return gull.bird(v, q)
    with v.at(0., 0., 1., q.tilt):
        gull.pen(v, q, -1)
        with v.at(0., 6., 1., fold):
            v.c.translate(0., -6.)
            gull.walk(v, q)
        gull.tail(v, q)
        gull.hull(v, q)
        gull.pen(v, q, 1)
        head = gull.head(q)[1]
        with v.at(head.real, head.imag, 1., pitch):
            v.c.translate(-head.real, -head.imag)
            gull.face(v, q)


@lru_cache(maxsize=80)
def corridor(n):
    t = n / 60.
    u = t - 43.081 if t < 46.279 else 3.198 + sea.catchup((t - 46.279) / .852)
    spots = []
    for j in range(3):
        p, z, q, _, _ = project(t, u, j)
        basis = rect(z, radians(q.tilt))
        head = p + gull.head(q)[1] * basis
        neck = p + (-29. + 6.j) * basis
        spots.append((head.real, head.imag, z * 33.5, 1.))
        spots.append((neck.real, neck.imag, z * 26., .84))
    return tuple(spots)


def quiet(v):
    # Dim an entire glint, briefly and gradually, when it would touch a face.
    # Do not cut holes into the water or change the shoreline itself.
    m = v.t * 60.
    center = floor(m / 3.) * 3
    mix = S(v.t, 44.27, 44.514)
    row = []
    for n in range(center - 15, center + 19, 3):
        weight = 1. - S(abs(m - n), 1.267, 15.45)
        if weight > .00001:
            row.extend((x, y, r, mix * weight * k) for x, y, r, k in corridor(n))

    def bar(x, y, width, theta, color, sw, a=1.):
        strength = 0.
        if x > 716. and 334. <= y <= 1111.:
            half = .5 * width
            for X, Y, r, amt in row:
                if amt <= strength or abs(y - Y) > r * 2.096 or abs(x - X) > half + r * 2.096:
                    continue
                d = hypot(max(0., abs(x - X) - half), abs(y - Y))
                strength = max(strength, (1. - S(d, .964 * r, 2.096 * r)) * amt)
        return v.bar(x, y, width, theta, color, sw, a * (1. - .948 * strength))

    local = copy(v)
    local.bar = bar
    return local


def install():
    if getattr(quay, '_shore17', False):
        return
    original = quay.birds
    shore = bay.shorebreak

    def birds(v, u, omit=(), bones=False):
        if not 44.27 < v.t < 46.59 or omit or bones:
            return original(v, u, omit, bones)
        for j in (1, 0, 2):
            p, k, q, pitch, fold = project(v.t, u, j)
            with v.at(p.real, p.imag, k):
                draw(v, q, pitch, fold)

    def coast(v, u, line):
        return shore(quiet(v) if 44.27 < v.t < 46.59 else v, u, line)

    quay.birds = birds
    bay.shorebreak = coast
    quay._shore17 = True
