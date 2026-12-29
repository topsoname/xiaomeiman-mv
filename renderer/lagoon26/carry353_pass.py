"""Separate the two phrases as the last star leaves the jar.

Append after the existing stack in BrinePetal06 and MoonShutter01.
The letter positions, drawing, timing curves and the star remain upstream.
"""
from functools import wraps

import jarcamera
import windowkey
from paper import S
from sunlace import fade


def install():
    letters = jarcamera.letters
    text = windowkey.text
    if getattr(letters, '_carry353', False):
        return

    @wraps(letters)
    def release(v, left=1., right=1.):
        n = 60. * v.t
        # Keep the gold character through its accent. Shorten just the
        # right-hand group's fade, before swap() retires it at 133.087 s.
        if 7967.9 < n < 7985.22:
            right *= 1. - S(n, 7967.9, 7978.5)
        return letters(v, left, right)

    @wraps(text)
    def receive(v):
        n = 60. * v.t
        # This part of the window composition contains only the first
        # character. Its own rise continues while the ink fades in.
        if 7966.5 < n < 7979.4:
            a = S(n, 7972.1, 7979.4)
            if a <= 0.:
                return
            with fade(v, a):
                return text(v)
        return text(v)

    release._carry353 = True
    jarcamera.letters = release
    windowkey.text = receive
