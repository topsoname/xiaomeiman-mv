"""A crescent of contact below the two paws, before the red thread.

Place after doze231_pass. The little moon uses the same reflected amber
as the long shot of the sleeping cat. All timing belongs to the active cel.
"""
from functools import wraps
import moonpendant as small
import moonwake as moon
import cradlemotion as k
import dolce231 as act
from paper import S,lerp
from indicate import xy
AMBER=0xffe57644

def mask(v,t,p):
    # Exact rim used by moonpendant.cradle. Keep both halves of the cat,
    # including the bit of chest that shows over the rim, untouched.
    q=S(t,148.10,148.428)
    mid,r=moon.shape_at(.7,k.pose(.421+.135*q),p.hub,p.radius)
    centre=p.hub+(mid-p.hub)*p.rot*lerp(-.13,.713,S(t,148.04,148.366))
    v.disc(*xy(p.hub),p.radius-.56)
    v.disc(*xy(centre),r+.4,True)

def _footprint(v,t,p):
    f=60.*t
    strength=S(f,8893.3,8906.)*S(f,9013.,8998.)
    if strength<.003:return
    _,_,_,_,_,down,_,sink,_=act.act(t,act.plans[act.pick])
    weight=.72*down+.28*sink
    # A single shadow floor ensures the paws never overprint each other.
    # The palm is held on the silk, with the weight settling toward its heel.
    with v.at():
        mask(v,t,p)
        p.place(v)
        v.curve([(81.,489.),(73.,540.,117.,553.,149.,552.),
                 (151.,600.,183.,623.-3.*weight,228.,610.-3.*weight),
                 (255.,601.-2.*weight,266.,555.+1.5*weight,295.,529.+3.*weight),
                 (299.,516.,276.,482.,186.,482.),(81.,489.),()],
                AMBER,a=(.26+.085*weight)*strength)
        v.end()

def install():
    old=small.cradle
    if getattr(old,'_hush401',False):return
    @wraps(old)
    def contact(v,t,p):
        old(v,t,p)
        if 8893.3<60.*t<9013.:_footprint(v,t,p)
    contact._hush401=True
    small.cradle=contact
