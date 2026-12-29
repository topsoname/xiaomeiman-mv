"""Retain the 0.28 shutter and the cue. Resolve the fast spray in three frames."""
def install():
    import shutter
    if getattr(shutter, '_conch47_shutter', False):
        return
    previous = shutter.samples

    def samples(t):
        n, angle = previous(t)
        if 6366.5 < 60. * t < 6369.5 and n == 3 and abs(angle - .28) < 1.e-9:
            return 9, angle
        return n, angle

    shutter.samples = samples
    shutter._conch47_shutter = True
