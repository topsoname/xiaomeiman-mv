"""Day pier only. Let the sun reappear in the strip of water beside the sleeve.
Append after Gaze01/Gaze02 and Porthole03. No extra glints, camera or boat keys.
"""
from math import sin, cos, tau, pi
from functools import wraps
import morningbay as bay
import jetty
from paper import S

T0 = 55.034
START = 55.705
END = 59.777
_bindings = ()


def amount(t, u=None):
    if not START < t < END or (u is not None and abs(t-u-T0) > .0001):
        return 0.
    return S(t, START, 57.761)


def edge(y, t):
    """Quiet water against the hair, cheek and sleeve as seen from the camera."""
    x = 965. - 34.*S(y,424.,483.) - 35.*S(y,535.,584.) - 25.*S(y,600.,660.)
    return x + 195.*S(t,58.977,59.381)


def section(x, y, w, t, gain, extra=0.):
    # Shorten a glint from its right tip. The varying slope of each wave
    # keeps the receding tips from tracing a hard contour around the sleeve.
    q = x + .5*w - (edge(y,t)-7.-extra)
    gap = .5*(q+(q*q+26.)**.5)
    keep = 1. - gain*min(1.,gap/max(.1,w))*S(y,417.,452.)
    z = w*keep
    return x-.5*(w-z), z, (1.-.29*(1.-keep))*S(keep,.08,.46)


def sun(v, u, d, strength):
    # Same seed, colours, phase, height, count and crest drawings as morningbay.
    # Only the low-water spread, heading and the adjacent occlusions change.
    rng = bay.rseed(d.seed+313)
    rise = bay.rising(u)
    guard = S(v.t, START, 56.237)
    covered = 1.-S(v.t,58.703,59.469)
    for i in range(d.screen):
        f = (i+.31)/d.screen
        z = f**1.426
        b = rng.uniform(.0,tau)
        energy = rng.uniform(.71,1.19)
        rate = u*rng.uniform(2.65,5.076)
        g = b+rate
        y = 418. + (255.+62.*rise)*z + (1.+3.96*z)*cos(b+.44*rate)
        slope = (.6+.578*sin(f*pi))*(.945+.175*rise)
        drift = rng.uniform(-53.,48.)*slope
        wave = (5.+12.*z)*sin(b+.713*rate)
        c = bay.lerpC(d,rng.random(),f)
        width = (23.+80.*f)*(.785+.302*cos(g-.351))*d.scale*rng.uniform(.55,1.15)
        k = sin(g)
        a = energy*(.814+.308*cos(g-1.12))
        height = (3.07+4.91*f)*(.866+.278*k)*d.surf

        # Stagger the turn. Anchor the far glints to the disc. Expand the
        # near section behind the pair as the picture slides out from under it.
        local = .31*sin(2.*b+i*1.42)*sin(pi*strength)
        h = S(y,428.,581.)*max(.0,min(1.,strength+local))
        gap = covered*S(y,513.,577.)*(1.-S(y,630.,688.))
        shade = covered*S(y,459.,566.)
        length = 190.*z+25.*sin(pi*f)
        size = width*(1.-.194*h*gap)
        x = 918.-length*(d.lean+(.190-d.lean)*h)
        x += drift*(d.span+(1.127-d.span)*h)+wave
        x -= h*((.370-.190)*shade*length+drift*1.127*.558*gap)

        # Reserve the cool contact reflection below the moving red hull.
        old = bay.offset(x,y,size,u)
        bow = abs(x-674.-29.*u)-.42*size
        clear = 1.-(1.-S(bow,39.,73.))*(1.-S(abs(y-585.),27.,58.))
        margin = (1.+.83*sin(b+1.859*i+.51*k))*9.21-13.07*S(y,679.,709.)
        x,size,part = section(x,y,size,v.t,guard,margin)
        a *= (old+(clear*part-old)*strength)*(1.+(.98-1.)*h)

        style = (0,2,1,0,5)[i%5]
        if i%4 == 3:
            if d.slope:
                bay.crest(v,x+1.,y+height*.825,size*.92,height*.662,0xff25449c,d.slope*a,style,k)
            bay.crest(v,x-.626*size,y+.233*height,.181*size,height*.68,c,.899*a,style,k)
        bay.crest(v,x,y,size,height,c,a,style,k)


class Guide:
    """Move each star with its satellite, retaining the existing exposures."""
    def __init__(self,v,strength):
        self.v = v
        self.dx = 83.*strength

    def __getattr__(self,key):
        return getattr(self.v,key)

    def shift(self,x,y):
        if 832.<x<920. and 470.<y<505.:
            return 38. if self.v.t<58. else 31.
        if 760.<x<854. and y>661.:
            return min(self.dx, edge(678.,self.v.t)-815.)
        if 760.<x<854. and y>632.:
            return self.dx*.49
        return 0.

    def star(self,x,y,*a,**kw):
        return self.v.star(x+self.shift(x,y),y,*a,**kw)

    def dot(self,x,y,*a,**kw):
        return self.v.dot(x+self.shift(x,y),y,*a,**kw)


def install():
    global _bindings
    if _bindings:
        return
    prior, previous, feather = bay.sparks, bay.lighting, jetty.wavelet

    @wraps(prior)
    def path(v,u,d):
        mu = amount(v.t,u)
        return sun(v,u,d,mu) if mu else prior(v,u,d)

    @wraps(previous)
    def point(v,u):
        mu = amount(v.t,u)
        return previous(Guide(v,mu) if mu else v,u)

    @wraps(feather)
    def tips(v,x,y,w,h,c,a):
        if not amount(v.t) or c!=jetty.SHORE or not 412.<y<645.:
            return feather(v,x,y,w,h,c,a)
        if y>514.:
            # The old shallows layer drops a whole wave at 71 px. It now
            # shortens and fades to zero before passing that cutoff.
            gap = abs(x-674.-29.*(v.t-T0))
            coverage = S(gap,71.,95.) if y>543. else S(gap,47.,92.)
            q = S(v.t,START,57.23)*(1.-coverage)
            x += .41*w*q
            w *= 1.-.62*q
            a *= 1.-q
        x,width,opacity = section(x,y,2.*w,v.t,S(v.t,START,56.237))
        return feather(v,x,y,.5*width,h,c,a*opacity)

    _bindings = ((bay,'sparks',prior,path), (bay,'lighting',previous,point),
                 (jetty,'wavelet',feather,tips))
    for m,key,_,handler in _bindings:
        setattr(m,key,handler)


def uninstall():
    """Revert only our own wrappers. In ordinary use simply omit the plugin."""
    global _bindings
    if any(getattr(m,key) is not handler for m,key,_,handler in _bindings):
        raise RuntimeError('Remove the later water pass before shore27_port')
    for m,key,original,_ in _bindings:
        setattr(m,key,original)
    _bindings = ()
