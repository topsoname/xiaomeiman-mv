"""Silverbow01, take M. Turn out of the breeze with the same closed smile.

Her eyes open first. She smiles back just before the camera comes up.
Keep the later viewfinder wink, the second lift and the shutter on their cues.
"""
from functools import wraps


def install():
    import dayeyes as eyes
    import fable26 as portrait
    import instamoment as stage
    from acting_curves import Curve, S

    draw = eyes.eye
    if getattr(draw, '_noon54', False):
        return

    # The pose clock belongs to both portraits. Only the second portrait
    # publishes its film time via fable26.active while inking the face.
    blink0, greet0 = eyes.BLINK, stage.GREET
    lids = Curve(4037.4, 1., 4040., .902, 4041., .773,
                 4043., .47, 4046., .129, 4049.5, 0.)
    smile = Curve(4023., 0., 4040., .006, 4043.6, .021, 4046., .149,
                  4050., .41, 4055.9, .648, 4059., .651)

    def blink(t):
        amount = blink0(t)
        film = portrait.active
        f = 60. * film
        if 4023. < f < 4050.5:
            # dayeyes.eye calls the second lid 5.7 ms back on the pose
            # clock. Keep that order with less than half a frame of delay.
            j = (stage.CLOCK(film) - t) / .0057
            return max(amount, lids(f - .42 * j))
        return amount

    @wraps(draw)
    def eye(v, t, j, settling=False):
        # The original settling mode tucks the lower lashes into the lid
        # until there is space to show them against the opening eye.
        if 4023. < portrait.active * 60. < 4050.5:
            settling = True
        return draw(v, t, j, settling=settling)

    def greet(t):
        k = greet0(t)
        f = t * 60.
        if 4023. < f < 4059.:
            k += (smile(f) - k) * (1. - S(4055., 4059., f))
        return k

    eye._noon54 = True
    eyes.BLINK, eyes.eye, stage.GREET = blink, eye, greet
    stage.expression.cache_clear()
    portrait.cel.cache_clear()
