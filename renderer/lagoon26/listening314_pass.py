"""The hands settle first. She listens, then softens before the arms open.

Append to the three KindWind53 reels. Everything uses the continuous
exposure time, including the moving pin, the jaw shadow and the lashes.
"""
from functools import wraps

import numpy as np

import endface
import shore10_smile
from acting_curves import Curve
from stagebody import Bone, Rxyz, vec
from suncurve import Heart


LOW = vec(-1., 492., -22.)
BEND = Curve(12180., 0., 12194., .035, 12207., .278, 12221., .747, 12230., 1.,
             12236., .987, 12246., .763, 12261., .368, 12275., .095, 12292., 0.)
LEAN = Curve(12183., 0., 12204., .205, 12219., .645, 12233., .983, 12241., 1.,
             12256., .763, 12272., .44, 12287., .113, 12303., 0.)
ANSWER = Curve(12214., 0., 12228., .07, 12243., .61, 12258., .975, 12266., 1.,
               12276., .913, 12290., .427, 12303., 0.)


def listen(g, frame):
    # Rotate the neck about its base in rib space, keeping its length.
    # The bone's final turn is smaller. The hair, jaw and pin all use it.
    p, r = BEND(frame), LEAN(frame)
    bend, nod, roll, yaw = 6.45*p, 3.14*p, -2.83*r, .67*r
    bone = g.head
    joint = LOW + Rxyz(-bend, yaw*.4, roll*.24) @ (bone.p - LOW)
    g.head = Bone(bone.p, bone.r @ Rxyz(-nod, yaw, roll), g.rib(joint))
    g.skull = g.head(bone.p)


def release(i):
    # The cheek and the two eyelids lead the inked mouth corners.
    return .475 * np.array([.91*ANSWER(i+5.2), .94*ANSWER(i+2.1),
                           1.03*ANSWER(i+3.7), ANSWER(i+.1), .92*ANSWER(i+.1)])


def install():
    original = Heart.__init__
    place = endface.Head.place
    if getattr(original, '_listening314', False):
        return

    @wraps(original)
    def beat(g, t):
        original(g, t)
        frame = t * 60.
        if 12180. < frame < 12303.:
            listen(g, frame)

    @wraps(place)
    def warmth(self, g):
        positions = place(self, g)
        frame = g.t * 60.
        if 12208.8 < frame < 12303.:
            shore10_smile.region(self).move(g, positions, release(frame))
        return positions

    beat._listening314 = True
    Heart.__init__ = beat
    endface.Head.place = warmth
