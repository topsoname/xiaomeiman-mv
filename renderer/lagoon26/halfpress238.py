"""At first contact, keep the soft lamp and let the paw settle on its own.
Install after conch71_touch on LilacPress01 and LilacPress02. The three
exposure strokes and their star stay with the later, full press.
"""
import cabinet
import catchlight
import conch71_touch


def chime(v, t):
    # The previous drawing has only the two focus strokes in this branch.
    # Their time support is 184.917 .. 185.113 s. Never draw over the paw.
    if 184.80 < t + catchlight.MARK < 185.19:
        return
    return conch71_touch._cue(v, t)


def install():
    if catchlight.chime is chime and cabinet.chime is chime:
        return
    if catchlight.chime is not conch71_touch._cue or cabinet.chime is not conch71_touch._cue:
        raise RuntimeError("Install halfpress238 after conch71_touch on the focus plates")
    catchlight.chime = cabinet.chime = chime
