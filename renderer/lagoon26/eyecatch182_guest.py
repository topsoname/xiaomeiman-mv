"""First glimpse of the black cat on the sea wall. Append after the V43 walk.
Use the drawing's mirrored paper coordinates so both cast and ambient shadows
read the same foot positions as the visible visitor.
"""
from dataclasses import replace
from functools import wraps

import gait
import windowcat
from paper import S, event


_STEP = 23.
# First airborne interval on the approach or departure, by limb.
_SWING = (.612, .863, 1.112, 1.363)


def _place(p, r, shift, body):
    # The ankle and pad are local to the ribcage. A painted contact mark
    # is already in world coordinates and gets the full planted offset.
    d = (shift - body) / r.zoom
    contact = (p.contact[0] + shift, p.contact[1])
    if d == 0.:
        return replace(p, contact=contact) if shift else p
    wrist = (p.wrist[0] + d, p.wrist[1])
    links = (40., 43., -1.) if p.front else (39., 48., 1.)
    return replace(p, joint=gait.triangle(p.root, wrist, *links), wrist=wrist,
                   pad=(p.pad[0] + d, p.pad[1]), contact=contact)


def _peek(raw, t):
    r, q, face, blink = raw
    if q >= 1.751:
        return raw

    # Enter a little farther on the existing stop. Recover the extra
    # distance in the first short step, one paw at a time off the floor.
    advance = _STEP * S(t, 18.165, 18.577) * (1. - S(q, .98, 1.73))
    paws = tuple(_place(p, r, _STEP * (1. - S(q, a, a + .388)), advance)
                 for p, a in zip(r.paws, _SWING))

    # The foot stops first. A curious lean follows, then keep the eyes
    # smiling for a few more frames before the original turn into profile.
    lean = S(t, 18.49, 18.968) * (1. - S(t, 19.462, 19.917))
    ease = 1. - .25 * S(t, 18.999, 19.239) + .16 * S(t, 19.286, 19.476)
    if 19.2 < t < 19.64:
        # Keep the album exposure at 19.516445 s on a clean crescent.
        u = max(0., abs(t - 19.4415) - .0615)
        blink = 1. - event(u, -.0975, .195)
    head = (r.head[0] + 5.7 * lean * ease, r.head[1] - 1.32 * lean)
    pose = replace(r, origin=(r.origin[0] + advance, r.origin[1]), paws=paws,
                   head=head, turn=r.turn + 3.1 * lean * ease)
    return pose, q, face, blink


def install():
    prior = windowcat.cue
    if getattr(prior, '_eyecatch182', False):
        return

    @wraps(prior)
    def cue(t):
        raw = prior(t)
        if not 18.09 < t < 20.47:
            return raw
        return _peek(raw, t)

    cue._eyecatch182 = True
    windowcat.cue = cue
