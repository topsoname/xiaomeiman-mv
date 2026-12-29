"""A cheek against her arm, after her hand caught the tail in daylight.

Take Q for the moonlit pier. Append on Pennant73_04 and ScarletSwell02.
The night cel lives in wharf's local space. All pose keys refer to 60 fps.
"""
from functools import wraps
from math import cos, radians, sin

from paper import Paper, S, sampler, shape, sk
from purring import FUR, INK
import wakeglint
import wharf


def _pose(n):
    def arc(a, b, c, d):
        return S(n, a, b) * (1. - S(n, c, d))

    # Lead with the cheek. The chest arrives three frames later. Dip the
    # near ear under the sleeve, then look up as the light enters the sky.
    cheek = arc(9813.1, 9841., 9856.2, 9884.1)
    chest = arc(9816., 9844., 9859., 9884.4)
    rise = arc(9844., 9859.5, 9862., 9876.)
    angle = -12.5 * arc(9811.7, 9840., 9850., 9881.) + 7.3 * rise
    dy = 47.8 * cheek ** 1.55 + 8.7 * arc(9828., 9839.6, 9846., 9859.) - 8.8 * rise
    dx = -94.6 * cheek - 11.6 * S(cheek, .58, .997)
    return cheek, chest, dx, dy, angle


def _body(v, pose):
    """Ink the shoulders between the moving collar and the seated hips."""
    p, h, dx, dy, angle = pose
    u, b = cos(radians(angle)), sin(radians(angle))

    def joint(x, y):
        x -= 767.
        y -= 728.
        return 767. + dx + x*u - y*b, 728. + dy + x*b + y*u

    left = joint(724.1, 732.8)
    right = joint(806.8, 736.1)
    press = S(.625*p + .375*h, .20, 1.)
    near = (705.7 - 51.8*h - 13.5*press, 813. + 20.5*h + 3.3*press)
    far = (828.6 - 43.*h, 797. + 12.7*h)
    # Both outside curves meet the stationary fur at y=888, above the
    # original tail root. At contact let the chest round into her forearm.
    front = [
        (684.8, 888.),
        (681.4 - 1.2*h - .8*press, 862. + 11.*h - 4.9*press,
         689.3 - 27.3*h - 6.75*press, 838. + 20.4*h - 1.7*press, *near),
        (near[0] - 2.5 - 11.*h + 6.6*press, near[1] - 29. + 13.*h + 1.25*press,
         left[0] - 19.6 + 15.*h - 2.75*press, left[1] + 24. - 8.*h - 1.75*press, *left),
    ]
    back = [
        right,
        (right[0] + 11. + 14.*h, right[1] + 15. - 8.*h,
         far[0] - 4.2 - 22.*h, far[1] - 21. + 7.*h, *far),
        (851. - 26.*h, 820. - 5.*h, 866.3 - 1.7*h, 853. + 3.*h, 866.53, 888.),
    ]
    v.curve(front + [joint(744., 720.), joint(791., 720.)] + back + [()], FUR)
    v.curve(front, INK, 4.25)
    v.curve(back, INK, 4.25)
    x, y = near
    v.curve([
        (x - 2.1, y + .7),
        (x + 5. - 2.*h + 3.*press, y - 10. + 4.*h,
         x + 14. + 2.*h, y - 18. + 6.*h,
         x + 22. + 3.*h - 4.*press, y - 37. + 15.*h - 6.2*press),
        (x + 19. + 5.*h - 2.5*press, y - 16. + 5.*h - 3.*press,
         x + 8. + press, y - 8. + 4.*h - 1.2*press, x + 1.2, y + 1.8),
        (),
    ], INK)
    x, y = far
    v.curve([(x - 1., y + 1.), (x - 8., y - 9. + 5.*h), (x + 3., y - 1.), ()], INK)


def _seated(surface, n):
    pose = _pose(n)
    p, h, dx, dy, angle = pose
    feather = S(p + h + .001*abs(angle), .001, .035)
    if not feather:
        return

    cel = surface.makeImageSnapshot()
    c = surface.getCanvas()
    v = Paper(c, n / 60.)
    with v.at():
        v.clip(534., 564., 395., 324.)
        c.drawRect(sk.Rect.MakeLTRB(667., 570., 927., 888.),
                   sk.Paint(BlendMode=sk.BlendMode.kClear))
        # The arm stays in front. The three fine whiskers emerge from
        # behind the arm one by one. Outside lighting is applied once.
        c.saveLayer(None, sk.Paint(BlendMode=sk.BlendMode.kDstOver))
        try:
            _body(v, pose)
            with v.at(767. + dx, 728. + dy, 1., angle):
                c.translate(-767., -728.)
                # Keep the existing animated ribbon, pivoting at its knot.
                with v.at(808., 726., 1., 8.65*h + 18.5*(p - h)):
                    c.translate(-808., -726.)
                    v.clipshape(shape(
                        (805., 719.8), (833., 710.), (855., 700.), (920., 699.),
                        (920., 804.), (856., 804.), (833., 768.), (818., 748.),
                        (804., 734.), ()))
                    c.drawImage(cel, 0., 0., sampler('best'))
                v.clipshape(shape(
                    (669., 570.), (935., 570.), (935., 697.), (845., 697.),
                    (823., 709.), (812., 717.), (811., 737.), (802., 736.),
                    (793., 731., 744., 730., 725., 735.), (680., 724.), ()))
                c.drawImage(cel, 0., 0., sampler('best'))
        finally:
            c.restore()

        # Join the redrawn fur to the original ink at the still endpoints.
        if feather < .9999:
            v.clip(667., 570., 260., 318.)
            amount = round(255 * feather)
            c.drawPaint(sk.Paint(Color=amount << 24, BlendMode=sk.BlendMode.kDstIn))
            c.drawImage(cel, 0., 0., sampler('linear'),
                        sk.Paint(Color=(255 - amount) << 24, BlendMode=sk.BlendMode.kPlus))


def install(enabled=True):
    before = wakeglint.details
    if getattr(before, '_nearside265', False):
        if not enabled:
            wakeglint.details = before.__wrapped__
        return
    if not enabled:
        return

    @wraps(before)
    def details(v, surface, pix, night, mode):
        n = v.t * 60.
        if night and mode == wharf.SIDELIGHT and 9811.7 < n < 9884.4:
            _seated(surface, n)
        return before(v, surface, pix, night, mode)

    details._nearside265 = True
    wakeglint.details = details
