"""Last part of the calf's breath. The existing beads are caught by
the moving crown, then the existing amber rim settles towards the shoulder.
Add after the daylight Calf on Cape04 only.
"""
from functools import wraps
from math import exp,pi,sin
import numpy as np
from paper import C,WH,S,mix,op,pm,sk
import littlebreath as breath
import bluecalf26 as calf

# The nine particles of littlebreath.twigs in launch order.
# Times, local spine stations and the tangential/normal velocities at
# first touch on the *projected* rim, solved by shore30_knots (offline).
_IMPACTS=(
    (42.5518116,-418.5085,-794.7,701.7),
    (42.5750659,-373.8853,-663.0,808.9),
    (42.6129955,-315.9782,-420.8,806.1),
    (42.5241653,-245.0512,-277.5,935.1),
    (42.5816123,-252.3121,-253.8,919.0),
    (42.6526734,-279.0034,-287.2,888.1),
    (42.5758118,  50.4461, 767.2,731.9),
    (42.5871834, -44.3820, 575.7,709.7),
    (42.6103910,-200.8046, -25.0,750.2))
_FIRST=_IMPACTS[3][0]
_END=42.984

def _land(v,t,w):
    # By this time the three filaments have already parted. Before
    # contact every bead keeps its own original parabola and radius.
    events=iter(_IMPACTS)
    for trail in breath.twigs(t,w):
        for p,r,_ in trail:
            start,station,along,normal=next(events)
            age=t-start
            if age<0.:
                v.dot(p.real,p.imag,r,C)
                continue
            # One bead diameter at the incoming speed is the time unit.
            # At zero the near edge has velocity 'normal'. It spreads into
            # a rounded lens on the local tangent, still behind the ink.
            q=age*normal/(2.*r)
            if q>=2.47:continue
            slide=along*.0125*(1.-exp(-age/.0125))
            x,y,angle=w.crown(station+slide)
            d=2.*r*exp(-q*(.934+.066*exp(-q/.57)))*(1.-S(q,1.43,2.47))
            b=r*(1.-exp(-2.*q))*exp(-.662*q)
            with v.at(x,y,1.,angle):
                v.oval(0.,.5*(b-d),2.*r*(1.+1.144*S(q,0.,1.86)),b+d,C)

def _warm(v,contour,z,t):
    # Same arc-length sampling and inward normal as bluecalf26.gleam.
    # The three large beads and the last light one feed just one edge.
    h=contour[:372:2]
    n=np.arange(0.,372.,2.)
    tang=np.gradient(h)
    inward=1j*tang/np.maximum(abs(tang),1.e-6)
    travel=calf.e(t,41.459,42.113,42.857)
    r=z*17.6*np.sin(pi*np.clip((n-29.)/256.,.0,1.))**.92
    band=np.exp(-.5*((n-138.-35.*sin(2.7*t)+22.*travel)/63.)**2)
    lap=np.zeros_like(n);fold=np.zeros_like(n)
    for index,mark,weight,dist,spread,attack,release in (
        (3,124.61,1.,56.,26.,.115,_END),
        (0, 58.39,.59,41.,29.,.098,42.86),
        (6,232.96,.74,23.,24.,.106,42.93),
        (5,113.26,.52,41.,22.,.124,42.967)):
        start=_IMPACTS[index][0]
        if not start<t<release:continue
        age=t-start
        duration=release-start
        u=1.-(1.-age/duration)**1.53
        w=14.+spread*u
        x=n-mark-dist*u
        lap+=weight*calf.e(age,0.,attack,duration)*np.exp(-.5*(x/w)**2)
        fold+=weight*calf.e(age,0.,.073,.796*duration)*np.exp(-.5*((n-mark+.03*dist*u)/(.83*w))**2)
    a=calf.e(t,_FIRST,42.645,_END)
    shift=S(t,_FIRST,42.931)
    pos=124.61+96.*shift
    line=1.616+.685*lap-.341*fold
    width=.548*band+.498*lap+.273*a*np.exp(-.5*((n-pos)/23.)**2)
    def strip(upper,lower):
        j=slice(15,143)
        q=np.r_[h[j]+upper[j]*inward[j],(h[j]+lower[j]*inward[j])[::-1]]
        return calf.pathxy(np.stack((q.real,q.imag),1),True)
    # Color travels only through the turning part of the original strip.
    light=np.interp(pos,n,h)
    dx=np.interp(pos,n,tang)*(24.+4.*shift)
    shades=[op(mix(0xffffdb9d,0xffffb839,u*a),.41+.34*travel+.347*u*a)
            for u in (0.,.24,.84,1.,.79,.20,.0)]
    tint=sk.Paint(pm(WH))
    tint.setShader(sk.GradientShader.MakeLinear([calf.xy(light-dx),calf.xy(light+dx)],shades))
    v.path(strip(r*.278,r*(line+.095)),WH,.0,(.79+.17*travel)*(1.-a)+.995*a)
    v.c.drawPath(strip(r*line,r*(line+width)),tint)
    x=h[68]+1.28*r[68]*inward[68]
    calf.pool(v,*calf.xy(x),103.*z,44.*z,WH,.48*travel)

def install():
    if getattr(calf.gleam,'_day_return30',False):return
    pre=breath.stream
    old=calf.gleam
    @wraps(pre)
    def stream(v,t,w):
        if _FIRST<t<42.714:return _land(v,t,w)
        return pre(v,t,w)
    @wraps(old)
    def gleam(v,d,a,k,z,t):
        if _FIRST<t<_END and a==1.:return _warm(v,d,z,t)
        return old(v,d,a,k,z,t)
    gleam._day_return30=True
    breath.stream=stream
    calf.gleam=gleam
