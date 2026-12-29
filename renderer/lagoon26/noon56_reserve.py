"""A photo in the hand, a glance for the next page.

Install after the existing Hearth03 setup. Only readink's 'print' actor is
touched. The same draw call supplies the clean photo and the moving page.
"""
import readink
from paper import S


def _mark(p, distant):
    if not distant:
        return p
    # Her head is tilted. Compress the far eye more along the eye line
    # than in the direction of the lower lid, in the original cel space.
    axis = complex(.82, .57236352085)
    local = p / axis
    return axis * complex(.377 * local.real, .593 * local.imag)


def _glance(n, t, strength=1):
    x, y = _former(n, t, strength)
    f = t * 60.
    if n != 'print' or not 5709.43 < f < 5789.76:
        return x, y
    start = complex(x, y)
    edge = _mark(-3.08+3.47j, strength < .44)
    ahead = _mark(-12.84-4.31j, strength < .44)
    # Read along the moving glint. On reopening, meet the new space
    # before the picture settles. Return only behind the page reflection.
    p = start + (edge-start) * S(f, 5709.43, 5716.48)
    p += (ahead-p) * S(f, 5758.29, 5765.51)
    p += (start-p) * S(f, 5787.27, 5789.76)
    return p.real, p.imag


def _lid(t):
    f = t * 60.
    # The upper lid follows the first glance. The original blink closes
    # completely, hiding the release before her eyes open.
    return _former_lid(t) + .094*S(f, 5713., 5722.)*(1.-S(f, 5747.6, 5754.7))


def install():
    global _former, _former_lid
    if getattr(readink, '_noon56_reserve', False):
        return
    _former = readink.gaze
    _former_lid = readink.SQUEEZE['print']
    readink.gaze = _glance
    readink.SQUEEZE = dict(readink.SQUEEZE, print=_lid)
    readink._noon56_reserve = True
