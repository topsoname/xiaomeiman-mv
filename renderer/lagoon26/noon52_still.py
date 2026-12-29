"""A single breath under the morning window. Place after windowsun36.

The lens already advances. Move the far shoulder first, then let the nearer
sleeve and the hair settle. The cheek keeps contact with the planted wrist.
The near kitten, its ear channels and the enamel pin stay in their own space.
"""
from functools import lru_cache,wraps
from math import cos,pi,radians
import skia as sk
import daydoze,motion
from motion import _ease as E
import petal6_cut as nap
from paper import sampler

FIRST=4377.5
LAST=4497.

def phase(offset):
    # Time in 60 fps exposures. Breathing through a hold, never cycling.
    start=FIRST+4.4*offset
    crest=4431.5+4.4*offset
    release=4481.+4.*offset
    def amount(t):
        f=60.*t
        if not start<f<release:return 0.
        z=(f-start)/(crest-start) if f<crest else (release-f)/(release-crest)
        return .5-.5*cos(pi*z)
    return amount

def articulate(r):
    motion._bind(r,'snooze')
    motion.perform(r,'snooze')
    # The usual hair wind, ribbon and ear deformations are summed with this
    # support field before resampling the original cel. No second filtering.
    f=r.patch((218,0,1536,958),8)
    x,y=f.x,f.y
    under=E(558.,714.,y)
    upper=E(914.+37.*under,1118.+14.*under,x)*E(98.,425.,y)
    rib=E(1124.,1474.,x)
    sleeve=E(439.,753.,y-.123*(x-1122.))
    hold=E(929.,424.,y)
    back=upper*hold*rib*(1.-sleeve)
    front=upper*hold*(1.-rib)*(1.-sleeve)
    hem=upper*hold*sleeve
    f.pose(phase(0.),1.47*back,-14.65*back)
    a=radians(-.47)
    f.pose(phase(1.),(-(y-839.)*a-.36)*front,(-12.62+(x-1218.)*a)*front)
    f.pose(phase(2.),-1.04*hem,-(12.40+1.41*rib)*hem)
    # The line of contact is inclined along the top of her arm. Stop
    # just short of it, and keep the roots under the red flower stationary.
    wrist=673.+.224*(x-610.)
    depth=E(48.,301.,y)
    falloff=E(251.+325.*depth,842.-128.*depth,x)
    head=falloff*E(wrist-18.,wrist-148.,y)*(1.-upper)
    ends=E(1001.,1407.,x)*E(468.,216.,y)
    tilt=radians(-.52)
    dx=-(y-575.)*tilt*head
    dy=(x-611.)*tilt*head
    f.pose(phase(2.82),dx*(1.-ends),dy*(1.-ends))
    f.pose(phase(4.),dx*ends,dy*ends)

@lru_cache(maxsize=1)
def player():
    return motion._Rig('snooze',bind=articulate)

def install():
    prior=daydoze.rest
    if getattr(prior,'_noon52',False):return
    @wraps(prior)
    def rest(v,u,p):
        if not FIRST<v.t*60.<LAST:return prior(v,u,p)
        # Retain petal6_cut's geometry and windowsun36's original paint.
        h=794.+52.*p
        w=1.5*h
        with v.at(1305.-85.*p,1098.,1.,-4.+3.*p):
            v.c.translate(-.495*w,-h)
            player().render(v.c,v.t,nap.knot(),w,h,sk.Paint(AntiAlias=True),
                    sampler('best' if h*v.k>1095.68 else 'linear'))
    rest._noon52=True
    daydoze.rest=rest
