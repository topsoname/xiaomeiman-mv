"""Mirror close-up, take 32. Append after noon32_release on both sides of the wipe.

Hold the flower on the original timing. Once she has blinked, part the
fingertips and allow the wrist to drop before the mirror takes the hand away.
Only the existing articulated hand is animated. All inks, shadows, the flower
and the clipping disc continue to use their original drawing passes.
"""
from dataclasses import replace
from functools import wraps

import barrette as pin
import noon32_release as release
from noon32_release import ease, hinge
from stagebody import local


def relax(r, frame):
    if frame <= 6942. or frame >= 7008.5:
        return

    # Offset the thumb slightly from the index. Leave the actual pinch intact.
    part = ease(frame, 6942., 6958.)
    free = ease(frame, 6944., 6963.)
    arm = ease(frame, 6947., 6984.)
    wrist = ease(frame, 6954., 6992.)
    curl = ease(frame, 6955.6, 6990.8)
    rest = ease(frame, 6961., 6997.)

    # Rotate the chain about its existing elbow, with a small counter-pitch
    # at the wrist. The sleeve end keeps the original forearm weights.
    r.arm, palm, *digits = hinge(
        (r.arm, r.palm, *r.first, *r.last), pin.ELBOW,
        -6.7 * arm, .2 * arm, .1 * arm)
    r.palm, a, b, c, u, w = hinge(
        (palm, *digits), pin.HUB, 2.5 * wrist, -2. * wrist, -wrist)

    r.last = hinge(
        (u, w), local(245., 496., -24.), -3. * wrist, -10. * arm, 6.3 * free)
    a, b, c = hinge(
        (a, b, c), local(157., 408., 51.), 0., 0., -4.5 * part)
    b, c = hinge((b, c), local(190., 341., 53.), 0., 0., free)
    c, = hinge((c,), local(269., 316., 69.), 0., 0., -2. * curl)

    # Let the fingertip come to rest last, retaining the negative space
    # between thumb and index without freezing the hand in a pinch.
    b, c = hinge((b, c), local(190., 341., 53.), 0., 6. * rest, 7. * rest)
    c, = hinge((c,), local(269., 316., 69.), 0., rest, 7. * rest)
    r.first = a, b, c
    r.g = replace(r.g, curl=r.g.curl - .5 * curl)


def install():
    old = release.let_go
    if getattr(old, '_unpin331', False):
        return

    @wraps(old)
    def follow(r, frame):
        old(r, frame)
        relax(r, frame)

    follow._unpin331 = True
    release.let_go = follow
