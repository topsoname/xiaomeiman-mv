"""A glance back at the puppy, then the laugh. Append to Jetstream01.

Only the speaking face on the blue blade changes. Use the plate's actual
exposure time for the glance while the two pre-existing leaf clocks meet.
Keep the original petiole, veins, banking, edge lighting and release.
"""
from paper import S, sat, lerp, shape
from indicate import xy, turn
import laurel
import sunbranch as leaf


def _hold(n, a, b, c, d):
    return S(n,a,b) * (1. - S(n,c,d))


def _eye(v, g, look, closed, weight, active):
    # Narrow the opening before lengthening the crescent. The two marks
    # stay in the aperture until the eyelids actually meet.
    u = lerp(closed, S(closed,.078,.82), active)
    w = 13. + 13.*lerp(closed, S(closed,.299,.869), active)
    h = 22. - 16.*u
    top = (16.+2.*weight)*u
    lower = (25.-7.*weight)*u
    lid = shape((-w,7.),
                (-w+.9*u,7.-1.411*h-top, w-1.4*u,7.-1.435*h-top, w,7.),
                (w-14.*u,7.+1.23*h-lower, -w+12.*u,7.+1.3*h-lower, -w,7.), ())
    v.path(lid,g.eye)
    room = 1.-S(u,.59,.878)
    if room <= .001:
        return
    with v.at():
        v.clipshape(lid)
        down = S(look.imag,.1,2.7)
        width = 11.36+1.51*S(look.imag,-.68,1.27)
        x = (look.real*3.71+4.)*(1.-u*u)
        y = 5.72-14.41*u+(look.imag*3.2-1.82-5.72)*(1.-u)**2
        v.oval(x,y,width,(width-.39*down)*room,g.face,1.-S(u,.69,.89))
        dot = (1.-S(u,.096,.427))*(1.-.236*down)
        if dot > .001:
            gx = lerp(max(-6.6,look.real*3.71-5.),-5.456,down)
            gy = lerp(min(15.,look.imag*3.+12.4),18.14,down)
            v.dot(gx,gy-15.*u,2.78*dot,g.face,min(1.,1.36*dot))


def _face(v, g, mood, theta, sway):
    n = 60.*v.t
    look, happy, mouth, tilt, wink = mood
    active = _hold(n,3780.5,3784.,3855.,3858.)
    # Look down and left toward the bark. Eyes come up a few frames
    # before the face turns back into the wind.
    seek = .98*_hold(n,3783.,3788.,3803.,3808.)
    lean = .98*_hold(n,3785.,3796.,3800.,3815.)
    hear = .98*_hold(n,3791.,3798.,3801.,3815.)
    lift = _hold(n,3804.,3816.,3816.,3826.)
    squeeze = _hold(n,3815.,3825.,3826.,3834.)
    laugh = _hold(n,3826.,3837.,3840.,3856.)
    cheek = .318*_hold(n,3825.,3835.,3844.,3857.)
    look += complex(-1.,3.75)*seek+complex(.676,-.029)*lift+.877*squeeze
    tilt += .31*lean-.28*lift+.216*laugh
    wink -= .009*seek+.014*_hold(n,3822.,3828.,3828.,3833.)
    mouth += .091*hear+.023*lift+.221*_hold(n,3820.,3830.,3832.,3839.)+.066*laugh
    width = 1.-.053*lean+.153*squeeze+.06*laugh
    size = 1.+.18*hear+.148*lift+.056*squeeze

    # Use the original leaf's local tangent. The laugh opens as the flex
    # recovers, on the same syllable as the red lyric accent.
    dx = -18.165*lean+5.42*lift+2.13*squeeze+6.56*laugh
    dy = 8.65*lean-6.15*lift+7.46*squeeze-5.86*laugh
    angle = -8.09*lean+3.73*lift+2.11*squeeze-5.24*laugh
    sx = 1.-.062*lean+.032*lift+.044*squeeze+.055*laugh
    sy = 1.+.06*lean+.051*lift-.097*squeeze+.126*laugh
    with v.at(225.+dx,-24.-2.8*sway+dy,.943*sx,-theta*.781+angle,1.035*sy):
        for side in (-1.,1.):
            shut = sat(happy+wink*side)
            with v.at(side*67.,-12.-9.*shut+5.*side*tilt,size*(1.+.061*side*lean),
                      6.*side-2.*tilt,1.+.57*(size-1.)):
                _eye(v,g,look,shut,cheek,active)
            with v.at((88.+.6*g.blush_gap)*side,24.+3.*side*tilt-7.*shut+g.blush_gap):
                for i in (-1,0,1):
                    v.line(13.*i+6.,-7.,13.*i-6.,6.,g.cheek,5.38+1.48*cheek,.904)
        with v.at(.0,9.4-4.*happy,width,tilt*5.,1.):
            laurel.lip(v,g,mouth)


def install():
    previous = leaf.bud
    if getattr(previous, '_shore55', False):
        return

    def bud(v, orig, position, k, a, h, g, mood=None, ripple=.0, sway=.0, bend=13.):
        if mood is None or g is not leaf.INKED or not 3780.5 < 60.*v.t < 3858.:
            return previous(v,orig,position,k,a,h,g,mood,ripple,sway,bend)
        laurel.stalk(v,orig,position+turn(a)*7.12*k,g.face,14.3*k,7.9*k,bend)
        with v.at(*xy(position),k,a,k*h):
            laurel.ornament(v,g,ripple,sway)
            _face(v,g,mood,a,sway)
        return position+460.*k*turn(a)

    bud._shore55 = True
    leaf.bud = bud
