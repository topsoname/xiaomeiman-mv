"""Ink an animated stop directly from the camera-space blade sweeps.
Generate true circular arcs, including the first tiny clear crescents at
the outside and the crossover from eight crescents to one aperture.
"""
from paper import *
from curtain29 import unit,pair,B,PITCH,L as radius,R as seat,SMALL,WIDE,bound
from dataclasses import dataclass
from cmath import phase
from math import acos,tan
from relay import pool,tint
import aureole as halo
import json,hashlib
@dataclass(frozen=True)
class Treatment:
    begin:float=186.444
    end:float=186.954
    dark:float=187.048
    ease:float=.0
    turn:float=9.
    side:int=1
    edge:float=1.
    lamp:float=.92
    shade:float=.88
    thickness:float=.97
    seat:float=.38
    rim:float=.63
    flick:float=.78
    hold:float=.0
model=Path(__file__).resolve().parent/'blender'
@lru_cache(None)
def assembly(name='FStop01'):
    data=json.loads((model/(name+'-motion.json')).read_bytes())
    assert data['error']<.001 and len(data['samples'])==241
    sha=lambda file:hashlib.sha256(file.read_bytes()).hexdigest()
    return data['samples']
def pose(t,c):
    q=res(t,c.begin,c.end)
    q+=q*q*(1.-q)*(1.-q)*(c.ease+c.hold*(q-.5))
    sa=assembly();v=sat(q)*(len(sa)-1)
    i=min(int(v),len(sa)-2);h=v-i
    # Read all eight leaves from the observed mechanism. Average their
    # equivalent local frames before inking so a join cannot diverge by
    # even one bit at opposing arcs.
    def sample(k):
        a=sa[k]
        centres=0j;normals=0j
        for j,s in enumerate(a['foils']):
            rot=unit(-PITCH*j)
            centres+=complex(*s['center'])*rot
            normals+=complex(*s['normal'][:2])*rot
        return centres*.125,normals*.125,a['bearing']
    i0=min(len(sa)-4,max(0,i-1))
    knots=[sample(j) for j in range(i0,i0+4)]
    def cubic(k):
        a,b,c0,d=[row[k]for row in knots]
        t=v-i0
        return a+t*((b-a)+(t-1.)*.5*((c0-2.*b+a)+(t-2.)*(d-3.*c0+3.*b-a)/3.))
    center=cubic(0);normal=cubic(1)
    centre=unit(radians(c.turn))*center
    return centre,normal/abs(normal)*unit(radians(c.turn)),cubic(2)
def sweep(p,o,r,a,b,start=False):
    if start:p.moveTo(*pair(o+r*unit(a)))
    k=max(1,ceil(abs(a-b)/.626))
    da=(b-a)/k
    u=(4./3.)*1j*tan(.25*da)
    for j in range(k):
        w=r*unit(a+da*j)
        z=r*unit(a+da*(j+1))
        p.cubicTo(*pair(o+w*(1+u)),*pair(o+z*(1-u)),*pair(o+z))
    return p
def edge(o,r,a,b):
    return sweep(sk.Path(),o,r,a,b,True)
@dataclass
class Blades:
    m:complex
    n:complex
    d:float
    gap:float
    rho:float
    theta:float
    beta:float
    gamma:float
    facet:sk.Path
    window:sk.Path
    seam:sk.Path
    lip:sk.Path
    line:complex
def paths(m,normal):
    d=abs(m);g=radius-d
    if g>=seat:return
    b=PITCH/2.
    rho=sqrt(radius**2-(d*sin(b))**2)-d*cos(b)
    beta=atan2(rho*sin(b),d+rho*cos(b))
    gamma=acos(bound((d*d+radius*radius-seat*seat)/(2.*d*radius)))
    a=phase(-m)
    aperture=sk.Path()
    for i in range(8):
        sweep(aperture,m*unit(PITCH*i),radius,a+PITCH*i-beta,a+PITCH*i+beta,i==0)
    aperture.close()
    start=a-min(gamma,beta)
    facet=edge(m,radius,start,a+gamma)
    s=m+radius*unit(a+gamma)
    end=phase(s)
    if rho>=seat:
        width=2.*atan2(radius*sin(gamma),radius*cos(gamma)-d)
        sweep(facet,0j,seat,end,end-width)
    else:
        sweep(facet,0j,seat,end,end-PITCH)
        sweep(facet,m*unit(-PITCH),radius,a+gamma-PITCH,a+beta-PITCH)
    facet.close()
    lip=edge(m,radius,start,a+min(gamma,beta))
    seam=edge(m,radius,a+min(gamma,beta),a+gamma)
    return Blades(m,normal,d,g,rho,a,beta,gamma,facet,aperture,seam,lip,s)
def gauge(p,where,r,colors,stops):
    paint=sk.Paint(pm(WH))
    paint.setShader(sk.GradientShader.MakeRadial(tuple(pair(where)),r,colors,stops))
    p.c.drawPaint(paint)
def ink(v,t,c,z):
    time=S(t,c.begin,c.begin+.245)
    dry=1.-S(t,c.dark,187.342)
    if dry<.0001:return
    glim=event(t,c.begin,.725)
    sh=1.-S(t,c.end-.003,c.end+.187)
    k=time*dry
    gap=z.gap
    crescent=S(seat-z.rho,.0,49.)
    k0=1.-S(t,187.047,187.336)
    star=unit(radians(halo.THETA+halo.orbit(t))*c.side)
    pin,blossom,_=halo.blossom(t)
    pin=(pin-halo.CEN)
    if c.side<0:pin=pin.conjugate()
    for j in range(8):
        angle=j*PITCH
        roll=unit(-angle)
        n=z.n*unit(angle)
        # The motion of the sun on the outside of the shroud is also
        # registered in the steel. No extra stars are introduced.
        starward=max(.0,(z.line.conjugate()*star*roll).real/seat)
        beam=starward**16
        sky=.54+.46*(n*unit(radians(74.))).real
        struck=.715+.37*sky+.182*beam
        with v.at(.0,.0,1.,degrees(angle)):
            with v.at():
                v.clipshape(z.facet)
                # Distance from each tilted leaf's leading arc is the
                # varnish ramp. Use the adjacent foil for the contact shadow.
                bal=radius+216.
                atm=min(1.,struck*c.lamp)
                gauge(v,z.m,bal,[tint(col,sat(op*dry))for col,op in
                      [(0xff97baff,.523*atm),(0xff5083c8,.483*atm),(0xff294d85,.579*atm),
                       (0xff192f5b,.744*atm),(0xff0e1c3d,.722)]],
                      [radius/bal,(radius+16.)/bal,(radius+57.)/bal,(radius+133.)/bal,1.])
                if crescent>.0001:
                    w=16.+21.*crescent
                    shadow=.816*dry*c.shade*crescent
                    gauge(v,z.m*unit(-PITCH),radius,[tint(0xff06112a,u*shadow)for u in (.0,.142,.711,.99)],
                        [1.-w/radius,1.-.48*w/radius,1.-.1*w/radius,1.])
                gleam=(z.line*unit(-.061))
                if k*beam*c.flick>.001:
                    pool(v,*pair(gleam),116.,116.,0xffffd990,k*.397*c.flick*beam)
                if t<c.end+.173 and k>.0:
                    pool(v,*pair(pin*roll),blossom*2.6,blossom*2.6,0xffffcb73,
                         c.flick*.148*k*sh*S(t,c.begin+.136,c.end-.109))
    with v.at():
        v.clipshape(z.window,True)
        strength=c.seat*(.264+.736*time)*dry
        gauge(v,0j,seat,[tint(0xff070f25,alpha*strength)for alpha in (.0,.058,.27,.605,.763)],
            [.0,.841,.943,.981,1.])
    for j in range(8):
        angle=j*PITCH
        key=unit(-angle)
        sun=max(0.,(z.line.conjugate()*star*key).real/seat)**12
        tilt=.68+.32*(z.n*unit(angle+radians(88.))).real
        with v.at(.0,.0,1.,degrees(angle)):
            if z.gamma>z.beta:
                q=crescent*(.464*k+.355*glim+.083*k0*time)*c.edge
                v.path(z.seam,mix(0xff82b2ea,C,.46*tilt+.308*sun),2.91*c.thickness,q*(.786+.214*tilt))
            v.path(z.lip,mix(0xff9aaddd,0xffffe9b2,.228+.582*sun),
                   c.thickness*2.9,c.rim*(.614+.386*tilt)*S(seat-z.gap,1.,68.)*dry)
def render(v,t,x,y,r,c):
    if t<=c.begin or t>=187.342:return before(v,t,x,y,r)
    assert abs(r-seat)<.001
    m,normal,_=pose(t,c)
    z=paths(m,normal)
    # The plate itself is never reflected even when the stop is viewed
    # from the back. It passes through the real curved central aperture.
    with v.at():
        v.disc(0.,0.,r)
        if z is not None:
            path=sk.Path(z.window)
            if c.side<0:path.transform(sk.Matrix.Scale(1.,-1.))
            v.clipshape(path)
        if z is None or t<c.end+.032:
            with v.at(-x,-y):halo.exposure(v,t)
    if z is not None:
        with v.at(.0,.0,1.,.0,float(c.side)):
            v.disc(.0,.0,r)
            ink(v,t,c,z)
def install(cfg=None):
    global before,setting
    if not globals().get('before'):before=halo.aperture
    setting=cfg or Treatment()
    halo.aperture=lambda v,t,x,y,r:render(v,t,x,y,r,setting)
