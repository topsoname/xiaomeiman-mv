"""Keep the loose corner turning after the first return reaches profile.

For V67 FlaxLight91_03 and _04, append after sailread389_pass.
The original sheet still prints the words and supplies the other three corners.
"""
from copy import copy
from functools import wraps
from math import cos, pi, radians, sin

import numpy as np

import canvasail as cloth
import linen
import oa_linen
from paper import C, L, S, mix, polygon
from skiff import SHEET


_C, _S = cos(radians(44.)), sin(radians(44.))
_SPAN = (cloth.LIP * cloth.W - 29.) * _C
_DISTANCE = np.linspace(0., _SPAN, 257)
_STEPS = oa_linen.ramp((_DISTANCE[1:] + _DISTANCE[:-1]) / (2. * _SPAN), 0., .68)


def _across(f, k):
    return (_SPAN - cloth.W * _C * np.asarray(f)
            - .5 * cloth.H * _S * (np.asarray(k) + 1.))


class _Corner:
    def __init__(self, sheet):
        self.source = sheet
        self.pressure = sin(pi * (sheet.a - .04) / .955) ** 1.35
        self.arc = 1.44 * self.pressure
        basis = sheet.B @ sheet.A
        self.along = basis @ np.array([-_C, -_S, 0.])
        self.normal = basis[:, 2]
        # Integrate unit tangents across the diagonal, then remove the
        # straight strip. The hinge and embroidered flower stay on the flat.
        theta = self.arc * _STEPS
        self.extra = np.r_[0., np.cumsum(np.exp(1j * theta) - 1.) * _SPAN / 256.]
        eye = sheet.view[2]
        facing = (eye @ self.normal) * np.cos(theta) - (eye @ self.along) * np.sin(theta)
        turns = np.flatnonzero(np.diff(np.signbit(facing)))
        self.cut = _DISTANCE[turns[0] + 1] if len(turns) else None

    def visible(self, s, tip):
        if self.cut is None:
            return s
        return np.maximum(s, self.cut) if tip else np.minimum(s, self.cut)

    def shape(self, f, k, face, tip):
        xyz = self.source.shape(f, k, face)
        s = _across(f, k)
        q = self.visible(s, tip)
        delta = np.interp(q, _DISTANCE, self.extra)
        if self.cut is not None:
            # Extend hidden coordinates outward so the native hem can be
            # clipped independently on each side of the silhouette.
            a = self.arc if tip else 0.
            delta += (s - q) * (complex(cos(a), sin(a)) - 1.)
        delta = np.asarray(delta)
        return xyz + delta.real[..., None] * self.along + delta.imag[..., None] * self.normal

    def outline(self, sheet, tip):
        # Retain the native 12 stations on the hinge, foot and straight
        # left edge. Only refine the two curves that bound the raised corner.
        corner, right, foot, left, _ = cloth.keys(0)
        a = b = corner
        if self.cut is not None:
            reach = _SPAN - self.cut
            a = (reach / (_C * cloth.W), -1.)
            b = (0., 2. * reach / (_S * cloth.H) - 1.)
            if tip:
                return cloth.polyline(sheet, 0, [a, b, corner, a], 73)
        edge = np.linspace(left, corner, 12)[:8]
        points = cloth.polyline(sheet, 0, [a, right], 73)
        points += cloth.polyline(sheet, 0, [right, foot, left], 12)
        points.extend(sheet.map(*edge.T, 0))
        points += cloth.polyline(sheet, 0, [edge[-1], b], 73)
        if self.cut is not None:
            points.append(sheet.map(*a, 0))
        return points

    def light(self, v, panel, tip):
        f, k, tri = oa_linen.warp(0., cloth.LIP, 48, 42)
        k = -1. + (k + 1.) * _SPAN / (_S * cloth.H)
        q = self.visible(_across(f, k), tip) / _SPAN
        turn = oa_linen.ramp(q, 0., .68)
        theta = self.arc * turn
        eye = self.source.view[2]
        facing = abs((eye @ self.normal) * np.cos(theta) - (eye @ self.along) * np.sin(theta))
        grazing = oa_linen.ramp(facing, .66, .09) * oa_linen.ramp(q, 0., .21)
        crest = np.exp(-((turn - .79) / .19) ** 2) * oa_linen.ramp(facing, 0., .44)
        edge = oa_linen.ramp(q, .61, .98)
        tint = oa_linen.tonemap(.26 * grazing + .08 * edge, .071 * crest,
                                .39 * crest + .086 * edge, self.pressure)
        oa_linen.shade(v, panel.map(f, k), tint, tri)

    def paint(self, v, tip):
        # A private projection leaves shore31_print's hinge measurements
        # and the timing of both sets of lettering untouched.
        sheet = copy(self.source)
        sheet.shape = lambda f, k, face: self.shape(f, k, face, tip)
        panel = cloth.Patch(sheet, 0)
        boundary = self.outline(sheet, tip)
        v.poly(boundary, mix(C, L, S(sheet.a, .238, .657)))
        with v.at():
            v.clipshape(polygon(boundary))
            self.light(v, panel, tip)
            linen.hem(v, panel, 1. - .69 * S(sheet.a, .141, .347))
            linen.flower(v, panel, -1., 1. - S(sheet.a, .187, .487))


def install():
    original = cloth.Patch.rule
    if getattr(original, '_flaxbreeze416', False):
        return

    @wraps(original)
    def draw(self, v):
        a = self.a
        if (self.face != 0 or not .04 < a.a < .995
                or not 9459.1 < (a.u + SHEET) * 60. < 9474.08):
            return original(self, v)
        folded = _Corner(a)
        folded.paint(v, False)
        if folded.cut is not None:
            folded.paint(v, True)

    draw._flaxbreeze416 = True
    cloth.Patch.rule = draw
