"""Settle into the last smile. Append to Wisps88_02 and Taffeta83_02.

Her gaze remains closed. The collar, projected wrists and taking lens keep
their original movement. The rosette and chin shadow follow the skull.
"""
from functools import lru_cache, wraps

import numpy as np

import endface
import shore10_smile
from paper import S
from stagebody import Bone, Rxyz, smooth, vec
from suncurve import Heart


_BASE = vec(-1., 492., -22.)


def _hold(n, begin, crest, keep=.91):
    # One slow release. The existing breath continues underneath.
    return S(n, begin, crest) * (1. - (1. - keep) * S(n, crest, 12837.))


def _settle(g, n):
    # Move through the base of the neck in rib space, then let the head
    # take the last few degrees. The joint stays on its original radius.
    roll = 4.78 * _hold(n, 12605., 12736.)
    yaw = .58 * _hold(n, 12614., 12725.)
    pitch = 3.2 * _hold(n, 12642., 12752., .90)
    bone = g.head
    swivel = Rxyz(.35*pitch, .47*yaw, .54*roll)
    pivot = _BASE + swivel @ (bone.p - _BASE)
    g.head = Bone(bone.p, bone.r @ Rxyz(pitch, yaw, roll), g.rib(pivot))
    g.skull = g.head(bone.p)


@lru_cache(3)
def _relief(head):
    # Measured along the two short arcs of ink on the original cel.
    # Lift their outside ends, keeping the fine central break open.
    q = head.x - 895.25
    v = head.y + .192*q - 355.
    u = q / 29.
    left = smooth(-u, .0, .86)
    mask = smooth(abs(q), 70., 33.) * smooth(v, -49., -7.) * smooth(v, 42., 9.)
    width = smooth(abs(u), .15, 1.25)
    lift = smooth(abs(u), .36, 1.32)
    pull = np.sign(u)*width*3.72 - 1.03*np.tanh(4.42*u)*np.exp(-2.11*u*u)
    x = mask*pull
    y = mask*(1.53 - (6.33 + left*1.24)*lift - .14*pull)
    z = mask*(.6 - 2.17*lift)

    # Carry all three strokes of each blush together on the same cheek.
    def cheek(cx, cy):
        dx = head.x - cx
        dy = head.y - cy + .18*dx
        return smooth(abs(dx), 43., 19.) * smooth(abs(dy), 35., 11.)

    a, b = cheek(820., 324.), cheek(949., 299.)
    c = a + b
    ids = np.flatnonzero(c + mask > .00001)
    return ids, np.c_[x, y, z][ids], np.c_[.44*(b-a), -2.43*c, 1.74*c][ids]


def _smile(head, g, n, points):
    # Both cheeks lead the lids. The mouth arrives as she lifts
    # her chin, after the arms have taken their second quiet breath.
    cheek = .87 * _hold(n, 12635., 12734.)
    near = .31 * _hold(n, 12639., 12737.)
    far = .31 * .98 * _hold(n, 12641., 12743.)
    lips = 1.11 * _hold(n, 12654., 12748.)
    shore10_smile.region(head).move(g, points, np.array([near, far, 0., 0., 0.]))
    ids, mouth, flush = _relief(head)
    points[ids] += (lips*mouth + cheek*flush) @ g.head.r.T


def install():
    before = Heart.__init__
    place = endface.Head.place
    if getattr(before, '_solace429', False):
        return

    @wraps(before)
    def steady(g, t):
        before(g, t)
        n = 60.*t
        if 12605. < n < 12852.:
            _settle(g, n)

    @wraps(place)
    def warm(self, g):
        points = place(self, g)
        n = 60.*g.t
        if 12635. < n < 12852.:
            _smile(self, g, n, points)
        return points

    steady._solace429 = True
    Heart.__init__ = steady
    endface.Head.place = warm
