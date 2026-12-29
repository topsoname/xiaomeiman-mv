"""Silverbow01, take X. Catch the flower just before the lens does.

The second portrait and the title share a pose clock. Work on the film clock
of the second portrait alone. Keep the wink, socket, viewfinder and hands on
their original marks. The last adjustment settles behind the rising finder.
"""
from functools import wraps


def install():
    import dayeyes as eyes
    import daywind as hair
    import fable26 as portrait
    from acting_curves import Curve

    if getattr(eyes.OPEN, '_noon59', False):
        return

    # 60 fps. Brief shift, hold through the reflection, then track back
    # to the axis. The open lid follows the iris by just under a beat.
    start, catch, hold, release = 4138.3, 4144.37, 4159.3, 4180.5
    span = catch - start
    track = Curve(start, 0., start + .21 * span, .131,
                  start + .57 * span, .712, catch, 1., hold, 1.,
                  hold + .57 * (release - hold), .308, release, 0.)
    follow = Curve(start + .48, 0., start + .41 * span, .213,
                   start + .821 * span, .731, catch + 2.39, 1., hold, 1.,
                   hold + .59 * (release - hold), .363, release + 1.1, 0.)

    def axis(before, target):
        def position(t):
            u = before(t)
            return u + (target - u) * track(60. * portrait.active)
        return position

    class Lid(tuple):
        _noon59 = True

        def __new__(cls, pair, handle_offsets):
            q = super().__new__(cls, pair)
            q.offsets = handle_offsets
            return q

        def __getitem__(self, index):
            path = super().__getitem__(index)
            f = 60. * portrait.active
            if index != 1 or not start < f < release + 1.1:
                return path
            h = follow(f)
            return tuple(v + h * d for v, d in zip(path, self.offsets))

    # Keep both outer canthi fixed. The inside handle of the lower lid
    # rolls out with the glance so all three fine lashes remain distinct
    # from the iris. Reuse the original lash, pupil and corneal ink.
    eyes.OPEN = Lid(eyes.OPEN, (0., 0., 0., .81 * 3.26,
                                0., 1.68 * 3.26, 0., .19 * 3.26))
    eyes.BASE = Lid(eyes.BASE, (0., 0., 3.81, 4.6, 6.85, 6.7, 0., .91))
    x, y = eyes.LINES
    eyes.LINES = axis(x, 7.32), axis(y, 3.39)

    # Do not borrow or populate the one-entry title cache while inking
    # this small portion of the second portrait. portrait.cel still
    # caches the finished result by film time.
    before = hair.face

    @wraps(before)
    def face(t):
        if start < 60. * portrait.active < release + 1.1:
            return before.__wrapped__(t)
        return before(t)

    face.cache_clear = before.cache_clear
    hair.face = face
    before.cache_clear()
    portrait.cel.cache_clear()
