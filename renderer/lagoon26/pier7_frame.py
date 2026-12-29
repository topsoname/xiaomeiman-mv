"""Keep the swing of the far shoe inside its backing cel on the night pier.
Only the overscan changes. The camera, bench depth and knees are untouched.
"""
import wharf

START, END = 162.79, 163.327


def install():
    if getattr(wharf, '_pier7_overscan', False):
        return
    wharf._pier7_overscan = True
    original = wharf.calves

    def legs(v, cam, scene, t, edge=5.2, window=wharf.WINDOW):
        if scene == 'dusk' and START < v.t < END and window == wharf.WINDOW:
            # 192 cel units is a whole 288 samples at 1.5x. The outer
            # heel can reach x=-70 when it appears against the water.
            x, y, width, height = window
            window = (x - 192., y, width, height)
        return original(v, cam, scene, t, edge, window)

    wharf.calves = legs
