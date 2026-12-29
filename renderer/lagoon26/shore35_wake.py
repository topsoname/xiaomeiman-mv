"""The little ferry meets a moving sea. Install after wx_scene + postmarks.

Only replace the two strands of weather.surf when the boat is at the sun.
The same projected hull as littleboat gives two contacts, never a new
horizon. The closer ink-blue water is still in front of this drawing.
"""
from math import sin, cos, atan, degrees, floor, pi
from indicate import turn
from lampboat import Board, ring
from paper import C, S, lerp, polygon
import weather


def contacts(x, m, u):
    """Meet the slanting surface on the two outside edges of the ferry."""
    b = Board(190.891 + .431*u, 18.1 - 14.4*S(u, .3, 2.94), 7.12)
    angle = .79*degrees(atan((m(x+53.) - m(x-53.))/106.)) + 1.11*sin(u*6.73)
    a = .88*turn(angle)
    anchor = complex(x, m(x)+2.) + a*1j

    def sides(r):
        p = [complex(*b.pt(*q)) for q in r]
        return tuple(anchor + 1.016*a*f(p, key=lambda w: w.real) for f in (min, max))

    top = sides(ring(1., -32., 97., 23., .77, -4.))
    keel = sides(ring(-3., 4., 74., 16., .81, -.5))

    def end(above, below):
        h = below.imag - m(below.real)
        g = above.imag - m(above.real)
        p = below + (above-below)*(h/(h-g))
        return p.real, h

    (left, stern), (right, bow) = map(end, top, keel)
    return left, right, stern, bow


def ribbon(v, left, right, m, colour, alpha, brush, count=27):
    upper, lower = [], []
    for i in range(count+1):
        f = i/count
        h = lerp(left, right, f)
        mid = m(h)
        a, b = brush(f, h)
        upper.append((h, mid+a))
        lower.append((h, mid+b))
    v.poly(upper+lower[::-1], colour, 0., alpha, True)


def wash(v, x, m, u, t):
    left, right, stern, bow = contacts(x, m, u)
    pressure = .6*S(bow, 6., 12.8) + .4*S(m(x-53.) - m(x+53.), 2., 32.)
    load = S(stern, .7, 7.1)
    cool = S(t, 29.121, 29.5)
    glow = 1. - .39*cool

    # The pale horizon stops where the hull enters the water. Overlap
    # just a fraction of a pixel on the inside of the existing hull ink.
    def wet(f, h):
        p = .069*(h-x) + 11.94*u
        height = 5.53 + .96*cos(p) + .47*sin(p*1.91-.88)
        span = S(f, 0., .058)*(1.-S(f, .951, 1.))
        return -.48*span, height*(.24 + .76*span)

    ribbon(v, left-.46, right+.46, m, 0xff162e68, .851*glow, wet, 47)

    # Use the same sampled crest as wx_solar.swell. Neither of the white
    # strokes may leak into the sky when the bow is on a steep slope.
    edge = -80+18*floor((x+80.-219.)/18.)
    end = edge+18*20
    gate = polygon([(h, m(h)) for h in range(edge, end+1, 18)]
                   + [(end, 1540.), (edge, 1540.)])
    gate.close()
    with v.at():
        v.clipshape(gate)
        reach = 22.5+11.89*pressure

        # Two pale interrupted slivers of the white side, leaving a
        # clear gap in front of them for the bow wave.
        def reflected(f, h):
            p = (h-x)*.062 + 10.94*u
            d = 8.85 + 1.12*cos(p) + .83*sin(2.24*p+.33)
            w = (2.5 + .73*cos(p-.27))*sin(pi*f)**.55
            return d-w, d+w

        tear = x - 4.13 + 8.07*sin(5.416*u-.36)
        ribbon(v, left+3.+4.*sin(6.21*u), tear, m, C, .351*glow, reflected)
        ribbon(v, tear+6., right-reach-3.4, m, C, .39*glow, reflected)

        def nose(f, h):
            r = 1.-f
            d = 1.64 + 9.1*r**1.42 + 1.18*sin(7.63*u + f*3.27)*r
            w = (2.85 + 2.18*pressure)*sin(pi*f)**.78*(f*1.38)
            return d-w, d+w

        ribbon(v, right-reach, right+6.16, m, C, (.713+.213*pressure)*glow, nose)

        # Foam runs aft relative to the transom. When the bow bites and
        # the stern rises, the older, wider mark recedes with the sea.
        for j in (0, 1):
            head = left+5.7-j*10.96
            foot = x-147.+26.*j-10.91*sin(5.*u-1.41*j)+12.*(.53-load)

            def rolls(f, h):
                phase = (h-x)*.078 + 13.43*u - j*.931
                r = 2.67 + 3.74*j + (5.36+4.68*j)*(1.-f**1.51)
                r += (1.06+.61*j)*sin(phase)*(1.-f**2.42)
                r += (.2+.7*j)*load*f*(1.-f)
                w = (2.41-.55*j+.14*pressure)*sin(pi*f)**.65*(.976-.21*cos(phase))
                w *= .872 + .26*load
                return r-w, r+w

            ink = (.774-.19*j+.096*cos(6.*u+j)+.04*pressure)*(1.-.32*cool)
            ribbon(v, foot, head, m, C, ink, rolls)


def install():
    prior = weather.surf
    if getattr(prior, '_shore35_wake', False):
        return

    def surf(v, x, m, u):
        t = u+26.602
        if 26.799 < t < 29.486:
            return wash(v, x, m, u, t)
        return prior(v, x, m, u)

    surf._shore35_wake = True
    weather.surf = surf
