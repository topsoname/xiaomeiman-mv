"""The two trucks turn independently under a single, straight carriage sill.

Append after brassline26. Keep the axles, springs, paint on the body, window
and camera untouched. Only the light on top of a wheel can go into shade.
"""
from copy import copy
from functools import wraps
from math import degrees

from paper import S, sk
import brassline26
import rail


def install():
    previous = brassline26.seat
    if getattr(previous, '_shore70', False):
        return

    @wraps(previous)
    def seat(v, frame):
        if not 45. < v.t < 46.6:
            return previous(v, frame)

        # brassline26 adds its highlights last. Use the sill as a holdout
        # in body space and keep both wheel assemblies in their own frames.
        with v.at(frame.x, frame.y, rail.SIZE, degrees(frame.a)):
            body = v.c.getTotalMatrix()
        to_body = sk.Matrix()
        if not body.invert(to_body):
            return previous(v, frame)

        def clearance(x, y):
            pixel = v.c.getTotalMatrix().mapXY(x, y)
            return to_body.mapXY(pixel.x(), pixel.y()).y() + 10.5

        def exposed(pen, *args):
            # Restrict only the crossing strokes. The sleepers, lower
            # reflections and unshaded axles keep their original coverage.
            matrix = v.c.getTotalMatrix()
            with v.at():
                v.c.setMatrix(body)
                v.c.clipRect(sk.Rect.MakeLTRB(-310., -10.5, 310., 83.), True)
                v.c.setMatrix(matrix)
                return pen(*args)

        def arc(x, y, r, start, sweep, color, width, a=1.):
            if (r, start, sweep) == (19.6, 186., 139.):
                gap = clearance(x, y)
                # The high arc loses the sky before the last small tip
                # can flicker in isolation. The lower bounce stays put.
                if gap < 21.36:
                    a *= S(gap, 10.3, 21.36)
                    return exposed(v.arc, x, y, r, start, sweep, color, width, a)
            return v.arc(x, y, r, start, sweep, color, width, a)

        def line(x, y, X, Y, color, w=3., a=1.):
            if min(clearance(x, y), clearance(X, Y)) < .5 * w + .65:
                return exposed(v.line, x, y, X, Y, color, w, a)
            return v.line(x, y, X, Y, color, w, a)

        local = copy(v)
        local.arc, local.line = arc, line
        return previous(local, frame)

    seat._shore70 = True
    brassline26.seat = seat
