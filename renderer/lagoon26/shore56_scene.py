"""A meteor in the leaves' eyes. Append after Dogstar03 and Honeydew01.

Only change the two speaking faces, once the leaves are fully exposed.
Keep the stem, the location of the light, the bend and the warm trailing
veins from the ink pass. The small leaf laughs five frames after its peer.
"""
from math import sqrt

from paper import S, N, C, lerp, sat, shape, mix
from indicate import turn, xy
import laurel
import moonbranch as tree
import forthestar as meteor
import prismdog


def _hold(n, a, b, c, d):
    return S(n,a,b) * (1. - S(n,c,d))


def _motion(q, n, blue, start):
    look, happy, mouth, tilt, wink = q.mood
    beat = n - (1.7 + 5.*blue)
    lift = _hold(n,start,start+9.,8660.+4.*blue,8669.+4.*blue)
    bend = _hold(n,8662.+3.*blue,8668.+3.*blue,8669.+3.*blue,8679.+3.*blue)
    laugh = S(beat,8669.,8681.) * (1.-S(n,8687.,8697.))
    weight = _hold(n,start,start+9.,8689.,8697.)
    smile = S(beat,8667.,8684.)
    if blue:
        dx = .94*(-9.34*lift-6.98*bend-6.4*laugh)
        dy = .94*(-7.22*lift+2.21*bend-4.63*laugh)
        angle = .94*(5.61*lift+2.03*bend-2.93*laugh)
        sy = 1.+.87*(.031*lift-.066*bend+.081*laugh)
        sx = 1.+.87*(-.031*lift+.041*bend+.055*laugh)
        tilt += -.302*lift+.166*bend+.146*laugh
        opening = .042+.032*lift+.061*bend+.605*S(beat,8663.,8683.)
    else:
        dx = .94*(11.49*lift+7.07*bend+5.22*laugh)
        dy = .94*(-6.41*lift+4.28*bend-4.98*laugh)
        angle = .94*(-4.21*lift+2.21*bend-3.81*laugh)
        sy = 1.+.87*(.032*lift-.072*bend+.11*laugh)
        sx = 1.+.87*(-.037*lift+.044*bend+.075*laugh)
        tilt += .274*lift-.159*bend+.242*laugh
        opening = .016+.028*lift+.043*bend+.904*S(beat,8664.,8685.)
    mouth = lerp(mouth,opening,weight)
    happy = lerp(happy,.111*bend+.98*smile,weight)
    wink *= 1. - .688*_hold(n,start,start+9.,8674.,8693.)
    eyes = 1.+.94*(.125*lift+.138*bend)
    origin = complex(225.+dx,-24.-2.8*q.flex+dy)
    return origin,.943*sx,-q.th*.781+angle,1.035*sy,(look,happy,mouth,tilt,wink),eyes


def _eye(v, g, n, blue, side, start, look, k, ray):
    # Narrow the eyelids before stretching them into a crescent.
    active = _hold(n,start,start+9.5,8688.,8697.)
    u = lerp(k,S(k,.065,.857),active)
    w = 13.+13.*lerp(k,S(k,.226,.915),active)
    h = 22.-16.*u+1.18*_hold(n,8665.,8679.,8686.,8697.)*u
    lid = shape((-w,7.),
                (-w+.9*u,7.-1.411*h-16.*u, w-1.4*u,7.-1.435*h-16.*u, w,7.),
                (w-14.*u,7.+1.23*h-25.*u, -w+12.*u,7.+1.3*h-25.*u, -w,7.), ())
    v.path(lid,g.eye)
    lit = 1.-S(k,.121,.71)
    if lit <= .001:
        return

    # Screen projection of the half direction on a convex eye, with an
    # artistic depth of 97 units. The existing highlights stay inside
    # their own aperture even while the leaf turns under the light.
    d = sqrt(abs(ray)**2 + 97.**2)
    half = ray/sqrt(2.*d*(d+97.))
    x = min(4.451,max(-4.51,8.378*half.real))*(1.-u*u)
    y = 5.72-14.41*u+(-4.41+17.31*half.imag+(1.19 if blue else -.551))*(1.-u)**1.84
    warmth = _hold(n,8656.+blue*3.,8663.+blue*3.,8665.+blue*2.,8675.)
    radius = 5.49+.522*warmth
    size = 1.-S(u,.585,.876)
    # A smooth exposure independent of the quantized palette transition.
    onset = n+(-.593*side if blue else .725*side)
    pulse = S(onset,8655.3 if blue else 8645.3,8666.8 if blue else 8655.6)
    tint = mix(N,mix(C,0xffffe4a7,.625*warmth),pulse)
    fill = (1.-S(k,.077,.412))*S(pulse,.125,.952)
    rise = S(n,start,start+1.17)
    if rise<1.:
        x = lerp(look.real*3.71+4.,x,rise)
        y = lerp(look.imag*3.2-1.82-6.*k,y,rise)
        radius = lerp(5.68,radius,rise)
    with v.at():
        v.clipshape(lid)
        if size>0.:
            v.oval(x,y,2.*radius,2.*radius*size,tint,lit)
        if fill>.001:
            v.dot(max(-6.02,x-7.89),13.1-10.1*u,2.66,C,fill)
        if rise<1.:
            v.dot(look.real*3.71-5.,look.imag*3.+12.4-5.*k,2.7,N,1.-rise)


def _face(v, q, n, blue, start):
    g = q.col
    origin,w,angle,h,mood,eyes = _motion(q,n,blue,start)
    look,happy,mouth,tilt,wink = mood
    # Include the rising bough's screen offset when looking at the meteor.
    pan = prismdog.FINAL
    height = pan.low*(1.-S(q.t,pan.rise,pan.height))
    target = meteor.place(q.t)
    with v.at(*xy(origin),w,angle,h):
        for side in (-1.,1.):
            k = sat(happy+wink*side)
            eye = complex(side*67.,-12.-9.*k+5.*side*tilt)
            rot = 6.*side-2.*tilt
            center = origin+turn(angle)*complex(w*eye.real,h*eye.imag)
            at = q.p+1j*height+q.sz*turn(q.th)*complex(center.real,q.yaw*center.imag)
            ray = (target-at)*turn(-q.th-angle-rot)
            with v.at(*xy(eye),eyes,rot,1.+.517*(eyes-1.)):
                _eye(v,g,n,blue,side,start,look,k,ray)
            with v.at((88.+.6*g.blush_gap)*side,24.+3.*side*tilt-7.*k+g.blush_gap):
                for i in (-1,0,1):
                    v.line(13.*i+6.,-7.,13.*i-6.,6.,g.cheek,5.38,.904)
        with v.at(.0,9.4-4.*happy,1.,tilt*5.):
            laurel.lip(v,g,mouth)


def install():
    previous = tree.paint
    if getattr(previous,'_shore56',False):
        return

    def paint(v,q):
        n = v.t*60.
        blue = q.sz<.95
        start = 8654.5 if blue else 8644.5
        if q.mood is None or not start<n<8697.:
            return previous(v,q)
        laurel.stalk(v,q.pivot,q.p+turn(q.th)*7.12*q.sz,q.col.face,
                     14.3*q.sz,7.9*q.sz,22.7)
        with v.at(*xy(q.p),q.sz,q.th,q.sz*q.yaw):
            laurel.ornament(v,q.col,q.arc,q.flex)
            _face(v,q,n,blue,start)

    paint._shore56 = True
    tree.paint = paint
