"""Keep the eye readable as the camera withdraws behind the iris.

Use after shutterpetal36, and after noon55_unweight where present.
Times below are measured in frames from 185 seconds. Only the carriage
and the right edge have new spacing. Each actor keeps its original clock.
"""
import steadicam29 as camera
import sandglass29 as iris


def ease(n, a, b):
    u = max(0., min(1., (n-a)/(b-a)))
    return u*u*u*(10.+u*(6.*u-15.))


def travel(t, plate):
    n = t*60.-11100.
    if plate is _plate and 36.41 < n < 68.64:
        # Allow the first hint of movement under the release, leave
        # time for the wink to open, then return on the long glide.
        focus = ease(n, 39.49, 49.54)
        beat = .165*(ease(n, 36.41, 40.89)-focus)
        beat -= .689*(focus-ease(n, 48.17, 68.64))
        t += beat/60.
    return _travel(t, plate)


def edge(u, v, t, track):
    x = _edge(u, v, t, track)
    n = t*60.-11100.
    if track is _plate.starboard and 35.49 < n < 68.36:
        # The closer rim leads by less than one frame. Let it coast
        # past the scarf and settle with the engraving. Screen pixels.
        x -= 26.8*ease(n, 35.49, 39.913)
        x += (26.8+12.35)*camera.glide(n, 39.913, 56.99, 3.81, 10.97)
        x -= 12.35*ease(n, 56.99, 68.36)
    return x


def install():
    global _plate, _edge, _travel
    if getattr(camera, '_noon57_rail', False):
        return
    _plate = camera.settings
    _travel, _edge = camera.progress, iris.edge
    camera.progress, iris.edge = travel, edge
    camera._noon57_rail = True
