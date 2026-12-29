"""Let the existing lead gull cross her fingers, then return to its flock.

Append to Sunframe87_02, Sunframe87_03, Breakers90_01 and Breakers90_02.
The hand silhouettes, sea, sunset, two trailing gulls and seat are untouched.
"""
from contextvars import ContextVar
from functools import wraps

import morningbay as bay
from acting_curves import axes
from paper import S,lerp
from reflection import density
from throughhands import ENDLOOK
from viewline import eased

# The left wrist hides the start. Rest the right thumb on the glint,
# and let the bird lift its wings just before the hands separate.
_x,_y=axes(3283.,503.,456.,3285.,558.,448.,3288.,646.,444.,
           3290.5,713.,438.,3294.,807.,422.,3297.,867.,424.,
           3301.,914.,437.,3306.,929.,443.)
_trailing=ContextVar("trailing397",default=False)

def _pose(t,flight):
    f=t*60.
    u=t-ENDLOOK
    x,y,w,phase,power,col,bank,detail=flight(u,0)
    # Use the same projected sun as summer.vista during the reverse.
    pan=eased(t,54.988,55.515,.357,.501)
    cx=lerp(945.,918.,pan)
    cy=lerp(462.,384.,pan)-82.*bay.rising(u)
    r=lerp(103.,158.,pan)
    nx=(_x(f)-945.)/103.
    ny=(_y(f)-462.)/103.-.205*S(f,3304.,3335.)
    if f>3306.:
        # Rejoin the original track with its horizontal velocity. As the
        # sun fills the opening, the gull's relative span falls by half.
        end=3341./60.-ENDLOOK
        target=(flight(end,0)[0]-918.)/158.
        slope=(flight(end+1./120.,0)[0]-flight(end-1./120.,0)[0])/158.
        q=(f-3306.)/35.
        nx=lerp(-16./103.,target,S(q))+35.*slope*q*q*(q-1.)
    x=cx+r*nx
    y=lerp(cy+r*ny,y,S(f,3311.,3341.))
    width=lerp(111.,w,S(f,3293.,3328.))
    # A short glide, one upstroke, then join the original beat.
    phase+=.51*(1.-S(f,3300.,3340.))
    beat=.04+.84*S(f,3293.,3302.)*(1.-S(f,3304.,3316.))
    power=lerp(beat,power,S(f,3321.,3340.))
    bank=lerp(lerp(-6.,1.,S(f,3285.,3299.)),bank,S(f,3304.,3333.))
    return x,y,width,phase,power,col,bank,detail

def install():
    old_air=bay.air
    if getattr(old_air,'_lookout397',False):return
    flight=bay.flight
    @wraps(flight)
    def route(u,j):
        pose=flight(u,j)
        # Disable the original lead only while the host draws this flock.
        if j==0 and _trailing.get():return (*pose[:2],0.,*pose[3:])
        return pose
    @wraps(old_air)
    def air(v,u):
        f=v.t*60.
        if not 3285.<f<3341. or abs(v.t-u-ENDLOOK)>.00001:
            return old_air(v,u)
        with density(v,S(f,3285.,3285.95)):
            bay.soar(v,*_pose(v.t,flight))
        token=_trailing.set(True)
        try:return old_air(v,u)
        finally:_trailing.reset(token)
    air._lookout397=True
    bay.air=air
    bay.flight=route
