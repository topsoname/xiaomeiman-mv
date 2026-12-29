"""Settle a little farther from the kitten before she closes one eye.

The photographer, top plate, lamp and ink strokes share the same
point of view. Keep their actual half-press, shutter and release.
After the click, let the close ring coast past on its own trajectory.
The viewfinder mark becomes the first of the seven lights.
"""
from dataclasses import replace
from math import pi, sin

# Distance along the far rail, in sixtieths from t=185. The close
# element, its shutter samples and focus marks keep their old clocks.
TRAVEL = (35.68988, 75.69372225442, 6.5132, 7.30701236714,
          -.20035428454, -.07109092862, -.02038620894, -.01677615944,
           .0031701485, -.04563864638, .00769858182, -.00343250568)
START, PARK, PASS = -51.2, -7.6, 35.22
X, Y, STEP = -35., -10.8, .092

def _dock(n):
    u = max(0., min(1., (n-START)/(PARK-START)))
    return u*u*u*(10.+u*(-15.+6.*u))

def _aim(stage, n, v):
    # Carry the offset from the original stop to the edge of the
    # reflected image. Lose it entirely at the second stop.
    h = _dock(n)*(1.-v-.28*v*(1.-v))
    if h < 1e-7:
        return stage
    return replace(stage, x=stage.x+X*h, y=stage.y+Y*h,
                   z=stage.z*(1.-STEP*h))

def _decay(n, start, end):
    u = max(0., min(1., (n-start)/(end-start)))
    return 1.-u*u*(3.-2.*u)-.67*sin(2.*pi*u)*u*u*(1.-u)*(1.-u)

class _Corners:
    """Keep the original brackets, focusing dot and click intact."""
    def __init__(self, v):
        self.v = v
    def __getattr__(self, key):
        return getattr(self.v, key)
    def sing(self, key, *args, **kw):
        if key != 'keep':
            return self.v.sing(key, *args, **kw)

def _pullback():
    import aureole as iris
    import redglass52 as glass
    import relief36 as focus
    from paper import N
    source = focus.control
    assert TRAVEL[0]-source.path.ahead*60. > PASS and TRAVEL[1] < 77.4
    glass.CARRIAGE = TRAVEL
    focus.control = replace(source, path=replace(source.path,
                                                end=185.+TRAVEL[1]/60.))
    old = iris.sign
    def sign(v, t):
        # No shared peak in the two dissolves. The heavier lower
        # strokes remain until the last gleam has cleared the mount.
        n = t*60.-11100.
        if not 39.13 < n < 47.46:
            return old(v, t)
        if n < 41.82:
            old(_Corners(v), t)
        if n < 45.29:
            v.sing('keep',350.,315.,125,N,'m700',1.19,0,2,
                   how='rise',lead=(.137,.149),amplitude=.648,
                   a=_decay(n,39.13,45.29))
        if n < 47.24:
            v.sing('keep',394.,547.,178,N,'m900',1.15,2,4,
                   how='hit',lead=(.146,.189),a=_decay(n,40.48,47.24))
    iris.sign = sign

def install():
    import catchlight as live
    import cabinet as plate
    import sys
    if getattr(live, '_headway291', False):
        return
    if getattr(sys.modules.get('steadicam29'), '_redglass52', False):
        _pullback()
    mount, photo = live.rig, plate.portrait
    def setup(t):
        n = (t+live.MARK)*60.-11100.
        stage = mount(t)
        return _aim(stage, n, 0.) if START < n < PASS else stage
    def portrait(t):
        n = t*60.-11100.
        f,p,q = photo(t)
        if START < n < 77.42:
            x = mount(t-live.MARK).x
            f.setup = _aim(f.setup, n, (x-f.setup.x)/(x-458.))
        return f,p,q
    def marks(old):
        def cue(v,t):
            n = (t+live.MARK)*60.-11100.
            if not START < n < 43.:
                return old(v,t)
            h = _dock(n)
            with v.at(951.+X*h,658.+Y*h,1.-STEP*h):
                with v.at(-951.,-658.):
                    return old(v,t)
        return cue
    live.rig = setup
    plate.portrait = portrait
    live.chime = marks(live.chime)
    plate.chime = marks(plate.chime)
    live._headway291 = True
