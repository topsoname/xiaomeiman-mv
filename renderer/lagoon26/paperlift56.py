"""Let the subject cross a visibly tangible corner of the print. The loose
blade stays in shot space; only the paper drifts away from it."""
from breeze6_stage import *
from math import radians,cos,sin
import numpy as np
import breeze6_draft as draft
pick=7
settings={
 7:(-.91,14.7,-12.6,-83.,37.,214.,3751.5,3766.4,3758.7,3767.1,.94),
 8:(-.46,15.3,-11.7,-94.,39.,215.,3751.5,3766.,3758.3,3767.7,.923),
 9:(-1.06,12.2,-10.6,-92.,38.,226.,3751.5,3766.9,3759.9,3768.4,.902),
 4:(-2.38,12.7,-9.,-81.,39.,136.,3751.45,3766.4,3759.3,3767.8,.87),
 5:(-.81,15.3,-13.,-86.,34.,227.,3751.1,3765.6,3758.8,3767.8,.92),
 6:(1.21,13.,-10.,-109.,67.,185.,3751.1,3766.4,3759.6,3769.1,.943),
 1:(2.38,-13.7,13.,-92.,28.,119.,3750.7,3767.4,3762.1,3768.4,.82),
 2:(3.05,-7.8,7.,-143.,47.,93.,3751.,3766.,3760.3,3767.1,.96),
 3:(2.64,-14.3,11.,-89.,32.,116.,3751.7,3769.,3764.,3770.2,.84)
}
def R(x,y,z):
    a,b,c=radians(x),radians(y),radians(z)
    A=np.array([[1,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])
    B=np.array([[cos(b),0,sin(b)],[0,1,0],[-sin(b),0,cos(b)]])
    C=np.array([[cos(c),-sin(c),0],[sin(c),cos(c),0],[0,0,1]])
    return C@B@A
def shift(x,y):
    return np.array([[1.,0.,x],[0.,1.,y],[0.,0.,1.]])
def mapping(n,j):
    spin,yaw,pitch,dx,dy,dz,a,b,_,_,_=settings[j]
    phase=S(n,a,b)
    # A virtual 52 mm lens. Slightly out of parallel with the paper
    # when the operator follows the blade towards the upper right.
    z=2600.
    m=R(phase*pitch,phase*yaw,phase*spin)
    M=np.array([[m[0,0],m[0,1],dx*phase],[m[1,0],m[1,1],dy*phase],
               [m[2,0]/z,m[2,1]/z,1.+dz*phase/z]])
    P=shift(525.,496.)@M@shift(-525.,-496.)
    return P/P[2,2]
def pose(t):
    if t<draft.FIX:
        q,w,a,h=pup.spot(pup.exposure(t-printday.T0))
        return 525.+496.j+(q-383.-481.j)*turn(-4.72)*(767./926.), w*767./926.,a-4.72,h
    return draft.pilot(t)
def apply(z,a):
    x,y,w=a@np.array([z.real,z.imag,1.])
    return (x+1j*y)/w
def difference(t,j):
    z,w,a,h=pose(t)
    b=np.linalg.inv(mapping(t*60.,j))
    return [((apply(z+k*w*turn(a),b)-525.-496j)*turn(4.72)/(767./720.)-402.+402j) for k in (.50-.02j*h,.0,-.73+.10j*h)]
def corner(v,t):
    if pick==0 or t*60.<3749.1:return prior(v,t)
    n=60.*t
    if n>3771:return
    spin,yaw,pitch,dx,dy,dz,a,b,c,d,alpha=settings[pick]
    p=mapping(n,pick)
    # Hold the upper-right porcelain rim for the crossing. Clear the
    # bottom half and the left before the next line of lettering.
    whole=(1.-S(n,c,d))*((1.-S(n,3750.5,3760.))*(1.-alpha)+alpha)
    if whole<=.0005:return
    with window(v,-251.,-69.,1318.,1341.,whole):
        with v.at():
            v.c.concat(sk.Matrix(p.tolist()))
            printday.paper(v,t-printday.T0,True)
        # Lead the point and let air show between stem and paper.
        q=S(n,3751.,3765.2)
        inside0=breath(n,3752.,3758.2,3766.2)
        if pick>=7:
            cast(v,t,pick,p)
        elif inside0>.0:
            with v.at():
                gate=[xy(apply(525.+496.j+(x+1j*y)*turn(-4.72)*(767./720.),p)) for x,y in [(-401.,-401.),(401.,-401.),(401.,481.),(-401.,481.)]]
                v.clipshape(polygon(gate))
                center,w,theta,h=pose(t)
                v.c.saveLayer(None,sk.Paint(ImageFilter=sk.ImageFilters.Blur(1.9+4.3*q,1.9+4.3*q),Alphaf=.177*inside0,AntiAlias=True))
                pup.leaf(v,*xy(center-15.*q+22.j*q),w,theta,h,N,0)
                v.end()
        if pick>=4:
            screen(v,n,pick)
            return
        # Diagonal sun wash, only on the paper.
        p0=525.+496.j
        d0=.824-.567j
        v0=lerp(-764.,792.,S(n,3745.6,3768.2))
        start=p0+d0*v0
        gradient(v,start-d0*615.,start,[0x00ffffff,tint(C,.08),WH],[.0,.31,1.],sk.BlendMode.kDstIn)
end0=K(3749.,-511.,3751.,-221.,3755.,72.,3759.,326.,3762.,467.,3766.,613.,3770.,756.)
def screen(v,n,i):
    near=S(n,3749.1,3756.8)
    u=n/60.
    bias={4:-28.,5:5.,6:26.,7:6.,8:-6.,9:8.}[i]
    top=lerp(lerp(-746.,1592.,S(u,62.414,62.756)),end0(n)+bias,near)
    direction=.855-.519j
    offset=525.+496.j+top*direction
    width0=lerp(1286.,490.-52.*S(n,3757.,3763.)-1.2*bias,near)
    base=.198*(1.-near)
    marks=[base,lerp(.198+.214*.802,.095,near),lerp(.198+.695*.802,.796,near),1.]
    gradient(v,offset-direction*width0,offset,[tint(C,a)for a in marks],[.0,.214,.695,1.],sk.BlendMode.kDstIn)
    # Clear the left upper quadrant before any new letter can appear.
    leave=S(n,3757.,3761.4)
    if leave>0.:
        p=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
        p.setShader(sk.GradientShader.MakeLinear([(494.,34.),(728.,63.)],[tint(C,1.-leave),WH],[.0,1.]))
        v.c.drawPaint(p)
def air(v,t):
    if pick<=3:return breeze(v,t)
    if pick>=7:return airfold(v,t,pick)
    n=t*60.
    if n<=3753.3 or n>=3777.58:return
    z,w,a,h=pose(t)
    target=z+turn(a)*w*(-.73+.1j*h)
    q=apply(757.+357.j,mapping(n,pick))
    h0=S(n,3754.,3765.)
    q=lerp(q,644.+448.j,.33*h0)-10.j
    d=target-q
    free=target-11.*d/max(abs(d),.1)
    end=lerp(q,free,S(n,3753.3,3763.1))
    tangent=turn(-44.-23.*S(n,3759.,3769.))
    if pick==4:
        r=shape(xy(q),(*xy(q+d*.244+13.),*xy(free-tangent*abs(d)*.33),*xy(free)))
    elif pick==5:
        r=shape(xy(q),(*xy(q+.257*d+37.),*xy(free-.43*abs(d)*tangent-17.),*xy(free)))
    else:
        r=shape(xy(q),(*xy(q+59.-18.j),*xy(free-56.+29.j),*xy(free)))
    a0=breath(n,3753.3,3761.8,3777.58)
    head=S(n,3753.3,3763.1)
    tail=S(n,3761.,3777.9)
    v.trace(r,head,C,4.93,a0*.97,tail)
def shadow(n,i):
    spin,yaw,pitch,dx,dy,dz,a,b,*rest=settings[i]
    phase=S(n,a,b)
    # A light reaching the paper from above screen left: the same
    # azimuth as both original half-shadows of the white border.
    norm=R(pitch*phase,yaw*phase,spin*phase)[:,2]
    offset=np.array([dx,dy,dz])*phase
    beam=np.array([.283,.211,1.])
    plane=np.eye(3);plane[2,:]=0.
    heights=(np.array([.0,.0,norm@offset])-norm@plane)/(norm@beam)
    scene=plane+np.outer(beam,heights)
    P=scene.copy();P[2]/=2600.;P[2,2]+=1.
    P=shift(525.,496.)@P@shift(-525.,-496.)
    return P/P[2,2],heights
def cast(v,t,i,p):
    n=60.*t
    if n<=3751.5 or n>=3765.75:return
    ray,coef=shadow(n,i)
    center,w,theta,h=pose(t)
    height=coef@np.array([center.real-525.,center.imag-496.,1.])
    if height<.001:return
    a=.239*S(height,.05,14.)*(1.-S(height,20.,141.))
    if a<.001:return
    gate=[xy(apply(525.+496.j+(x+1j*y)*turn(-4.72)*(767./720.),p))for x,y in [(-401.,-401.),(401.,-401.),(401.,483.),(-401.,483.)]]
    with v.at():
        v.clipshape(polygon(gate))
        sig=.87+.058*height
        v.c.saveLayer(None,sk.Paint(ImageFilter=sk.ImageFilters.Blur(sig,sig),Alphaf=a,AntiAlias=True))
        v.c.concat(sk.Matrix(ray.tolist()))
        pup.leaf(v,*xy(center),w,theta,h,N,0)
        v.end()
def ribbon(v,cur,lo,hi,width,op):
    if hi-lo<=.001 or op<.003:return
    x=np.linspace(.0,1.,31)
    u=lo+(hi-lo)*x
    a,b,c,d=cur
    pt=(1.-u)**3*a+3.*u*(1.-u)**2*b+3.*u**2*(1.-u)*c+u**3*d
    vec=np.gradient(pt)
    width*=np.maximum(.0,np.sin(pi*x))**.814
    off=.5j*width*vec/np.maximum(.0001,abs(vec))
    line=np.r_[pt+off,(pt-off)[::-1]]
    v.poly(np.c_[line.real,line.imag],C,.0,op,True)
def airfold(v,t,i):
    n=t*60.
    if n<=3753.1 or n>=3777.2:return
    p=mapping(n,i)
    z,w,a,h=pose(t)
    chime=apply(759.+357.j,p)
    b0=S(n,3756.,3764.5)
    pen=lerp(chime+5.-20.j,657.+411.j,b0*.68)
    tail=z+turn(a)*w*(-.73+.1j*h)
    # A tapered line of wind runs toward the lifted stem and stops
    # short, leaving air between the marks as the paper recedes.
    direction=tail-pen
    span=max(1.,abs(direction))
    end=tail-(18.+6.*b0)*direction/span
    ampl=breath(n,3753.1,3760.9,3777.2)
    close=S(n,3753.1,3763.6)
    start=S(n,3760.,3778.)
    bend=(.27 if i==7 else (.44 if i==8 else .32))*span
    r=[pen,pen+direction*.318+bend*(.835+.11j),end-direction*.405-bend*(.571+.193j),end]
    ribbon(v,r,start,close,6.43,.984*ampl)
    if i==9:
        r=[l+8.+9.j for l in r]
        ribbon(v,r,min(1.,start+.04),close*.886,3.15,.662*ampl)
def install():
    global prior,breeze
    if draft.print_ is corner:return
    prior=draft.print_
    breeze=draft.gust
    draft.gust=air
    draft.print_=corner
