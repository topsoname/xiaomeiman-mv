"""Thread the eye between two paper lanterns. Append to Distant01 and Distant02.

Only the near lights and the optical softness of the moon change here. The
moon position, horizon, moving paper boat, its wipe to the ferry, the shore
and the landing with the seated girl all keep their original projection.
"""
from copy import copy
from contextlib import ExitStack
from functools import lru_cache
from math import atan, sin, cos, degrees
from paper import S
import foreshore as lamps
import homewater as home
import hanglight as suspension

# Times are continuous sixtieths of a second, including the shutter samples.
FIRST = 9750.55
LAST = 9800.
# Measure the passage at the lower hoop, not on the shade's growing centre.
# Keep its first leg slow while the type is readable, then pass underneath.
CUES = (
    (FIRST, 9760.7, 9769.04, 9777.71, 12.06, 37.8, .432, 9768.86, 9802.41),
    (9767.34, 9779.53, 9779.76, 9789., 21.95, 50.1, .393, 9772.9, 9805.94),
)
START = (9758.75, 9771.32)

def distance(frame, a, b):
    """Integral of a cubic ease into a constant velocity."""
    if frame <= a:
        return 0.
    if frame >= b:
        return frame - .5*(a+b)
    u = (frame-a)/(b-a)
    return (b-a)*u**3*(1.-.5*u)

def travel(n, j):
    a,b,c,d,u,w,depth,x,y = CUES[j]
    k = 1./(1.-depth*S(n,x,y))
    lift = u*distance(n,a,b)+(w-u)*distance(n,c,d)
    lift += ((650.,685.)[j]-826.)*(k-1.)
    ink = 1.-S(n,*((9770.54,9779.1),(9775.36,9785.1))[j])
    blur = (8.8+4.51*(k-1.))*S(n,9771.+3.44*j,9781.7+3.84*j)
    return k,-12.*S(n,9769.,9794.),lift,ink,blur

@lru_cache(2)
def swing(j):
    # Continue the real two-link motion at the old angle and angular
    # velocity. A little displaced air reaches the nearer light first.
    history, origin = suspension.record(j)
    phase = (START[j]/60.-suspension.O[j]-origin)/suspension.H
    i = int(phase)
    start = history[i]*(1.-phase+i)+history[i+1]*(phase-i)
    def gust(t):
        q = S(t,0.,.149)*(1.-S(t,.165,.347))
        a = .381*q*(-1. if not j else .74)
        return a,.49*a
    return suspension.bob(j).solve(start,1.22,drag=(.183,.923),wind=gust)

def angle(lamp, n, lift, k):
    m = copy(lamp)
    j = m.j
    pair = suspension.bob(j)
    if n > START[j]:
        motion = swing(j)
        u = (n-START[j])/60./suspension.H
        i = int(u)
        f = u-i
        a,b = (motion[i]*(1.-f)+motion[i+1]*f)[:2]
        m.center += pair.L*(suspension.unit(a)-m.axis)
        m.a,m.b = a,b
    # As each shade passes overhead, see a little more of its open
    # lower hoop. Reproject both links, retaining the charm's cord length.
    z = min(.17,max(0.,.724*atan((lift+134.*(k-1.))/4260.)))
    d = z*.32*(1. if j else -1.)
    m.a += d
    m.b += .73*d
    m.turn -= z
    light = m.light = copy(m.light)
    light.si = sin(m.turn)
    light.co = cos(m.turn)
    light.h = light.h0*light.co
    m.axis = suspension.unit(m.a)
    m.angle = -degrees(m.a)
    m.knot = m.center+m.axis*m.height*(light.h+11.5)
    m.star = m.knot+suspension.unit(m.b)*pair.T*m.width
    return m

def raise_light(v, lamp):
    n,j = lamp.t*60.,lamp.j
    k,x,lift,ink,blur = travel(n,j)
    m = angle(lamp,n,lift,k)
    # Constrain each optical layer outside the full spill of its paper.
    # The near lamp is already clear when the far one still carries ink.
    cx = 960.+x+(m.center.real-960.)*k
    cy = 826.-lift+(m.center.imag-826.)*k
    radius = 752.*k+5.*blur+6.
    bottom = cy+621.*k+5.*blur+6.
    if bottom <= 0.:
        return
    with v.at():
        if blur>.175:
            v.clip(cx-radius,-3.,2.*radius,bottom+3.)
        with home.focus(v,blur), v.at(960.+x,826.-lift,k):
            v.c.translate(-960.,-826.)
            m.draw(v,ink)
            if not j:
                lamps.pull(v,m)

def install():
    if getattr(home,'_shore16',False):
        return
    if not getattr(home,'_pier7_move',False) or not getattr(home,'_shore11',False):
        raise RuntimeError('Append shore16_scene to the original Distant01 or Distant02 layers.')
    paint = lamps.Strand.paint
    lights = home.Passage.lamps
    moon = home.voyage.moon

    def early(st,v):
        if not (FIRST < v.t*60. and v.t < home.BEGIN):
            return paint(st,v)
        st.sky(v)
        st.sea(v)
        st.boat(v)
        st.lyrics(v)
        raise_light(v,st.left)

    def passage(q,v):
        if q.t < home.BEGIN or q.t*60. >= LAST:
            return lights(q,v)
        raise_light(v,q.st.left)
        raise_light(v,q.st.right)

    def rack(v,x,y,r,*args,**kwargs):
        n = v.t*60.
        if not (home.BEGIN <= v.t and n < 9785.6):
            return moon(v,x,y,r,*args,**kwargs)
        blur = 7.34*(1.-S(n,9774.9,9785.6))
        if blur <= .175:
            return moon(v,x,y,r,*args,**kwargs)
        # The moon callback first paints the horizon and distant coast.
        # Keep them sharp; open the optical layer at the first lunar rim.
        local = copy(v)
        with ExitStack() as stack:
            def rim(cx,cy,radius,*ar,**opts):
                if cx == x and cy == y and radius >= r:
                    local.dot = v.dot
                    w = 1.18*r+5.*blur+8.
                    stack.enter_context(v.at())
                    v.clip(x-w,y-w,2.*w,2.*w)
                    stack.enter_context(home.focus(v,blur))
                return v.dot(cx,cy,radius,*ar,**opts)
            local.dot = rim
            return moon(local,x,y,r,*args,**kwargs)

    lamps.Strand.paint = early
    home.Passage.lamps = passage
    home.voyage.moon = rack
    home._shore16 = True
