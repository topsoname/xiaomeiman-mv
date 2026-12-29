"""Hold the reflection in the water. Positions are material probes on the
same simulated sea as the sunrise. No extra drawing on the hands."""
from dataclasses import dataclass
from math import sin,cos,sqrt
from functools import wraps,lru_cache
from paper import S,C,P,WH,event
import numpy as np, morningbay as bay, sunink53
from relay import pool
from softstop26 import e

@dataclass(frozen=True)
class Drawing:
    style:int
    spread:float
    height:float
    sway:float
    ink:float
    fringe:float
    gold:float
    lean:float
    orbit:float
hand=Drawing(3,1.39,1.77,1.47,.96,.191,.42,.22,.81)

def brush(v,j,x,y,w,h,c,a,theta,roll,G):
    if a<.001 or w<.05:return
    with v.at(x,y,w*.01,theta,h*.01):
        ht=15.*sin(6.*roll+j)
        r=11.*roll
        contour=[(-50.,ht),(-28.,-2.,-20.+r,-17.,-12.+r,-25.),
            (3.+r,-41.,10.,-18.,19.,-15.),(31.,-8.,35.,-17.,50.,-11.),
            (29.,-6.,23.,17.,5.+r,32.),(-5.+r,46.,-14.,ht+3.,-50.,ht),()]
        if G.fringe>0. and j%3!=0:
            with v.at(-.56,33.,.913,.0,.636):v.curve(contour,0xff1c3f91,0.,G.fringe*a*.95)
        if G.gold>0:
            with v.at(4.,-5.,1.26,.0,1.45):v.curve(contour,0xffffbc69,0.,a*G.gold)
        v.curve(contour,c,0.,a)
        if G.style==3 and j in [1,3,6]:
            with v.at(58.,-21.,.234,0.,.53):v.curve(contour,c,0.,.764*a)

# Five near patches. The more distant two retain their own narrow points.
@lru_cache(1)
def tide():
    frames,xx,zz,step,_=sunink53.water()
    cx=[-1.19,1.48,1.31,-.26,-.48]
    base=694.*1.65
    out=[]
    for j,dy in enumerate([30.,47.,66.,90.,114.]):
        z=base/dy
        w=.18+.23*(z/31.)
        cols=np.abs(xx[0]-cx[j])<2.58*w
        rows=np.abs(zz[:,0]-z)<2.15*w
        dx=(xx[0,cols]-cx[j])[None,:];dz=(zz[rows,0]-z)[:,None]
        a=np.exp(-.5*((dx/w)**2+(dz/(.69*w))**2))
        a=a/np.sum(a)
        # Estimate both tangents on the same patch as the centre, to
        # prevent short highlights turning back on themselves.
        b=np.stack([a,a*dx/np.sum(a*dx**2),a*dz/np.sum(a*dz**2)],axis=0)
        ww=frames[:,rows,:,:][:,:,cols,:]
        p=np.einsum('dvx,tvxj->tdj',b,ww,optimize=True)
        out.append(p)
    return np.stack(out,axis=1)
def waves(t,st,sp):
    a=tide()
    f=st+sp*60.*(t-55.034)
    j=int(f);u=f-j
    assert 1<=j<len(a)-2
    b,c,d,r=a[j-1:j+3]
    return c+.5*u*((d-b)+u*((2.*b-5.*c+4.*d-r)+u*(-b+3.*c-3.*d+r)))
@dataclass(frozen=True)
class Bay:
    shape:int
    start:float
    speed:float
    gain:float
    spread:float
    taper:float
    light:float
    profile:float
design=Bay(3,195.,.96,.712,.91,1.06,.911,.63)
def probes(t,G):
    m=waves(t,G.start,G.speed)
    f=m-waves(55.034,G.start,G.speed)
    z=np.array([30.,47.,66.,90.,114.])
    # Perspective variation is progressive. Preserve the same viewing
    # angle for both ends of the small brush.
    scale=z/1.65
    side=scale*(f[:,0,0]-.043*f[:,0,1])
    rise=-scale*(f[:,0,2]+z/694.*f[:,0,1])
    x=G.gain*7.1*np.tanh(side/7.1)
    y=G.gain*6.7*np.tanh(rise/6.7)
    ang=G.gain*10.*np.tanh(-(m[:,1,2]+.052*m[:,1,1])*5.7)
    gleam=.56+.44*np.exp(-13.*(m[:,2,2]+.5*(z-34.)/694.)**2-4.*m[:,1,2]**2)
    return np.c_[x,y,ang,gleam]

def cast(v,t,sx,D):
    g=hand
    ph=probes(t,D)
    x=sx+12.+sin((t-55.13)*5.69)*7.2
    outgoing=1.-S(t,55.065,55.48)
    u=t-55.034
    opening=S(t,54.931,55.206)
    # Keep the blink and sun lined up through the two edits. Shift
    # the near reflection by less than the width of a finger outline.
    pt1=(x-5.+.65*ph[0,0],439.+.59*ph[0,1])
    pt2=(x+23.+.86*ph[2,0],475.+.8*ph[2,1])
    for j in range(7):
        q=j/6.
        k=sin(5.33*j+u*5.2)
        z=cos(3.67*j+u*5.)
        a=cos(j*13.3+t*5.77)
        xpos=x+(21.+13.*q)*sin(j*4.78)+a*3.-15.*q
        y=418.+105.*q**1.45+2.*a
        dx,dy,tilt,gleam=(0.,0.,0.,.93)if j<2 else ph[j-2]
        X=xpos+q*6.7*k*g.sway+dx
        Y=y+dy
        w=(28.+36.*q)*(.591+.27*a)
        h=2.76+1.93*q
        ink=C if j%4 else P
        alpha=.89*g.ink*gleam*D.light*S(t,54.724+.004*j,54.85+.012*j)*outgoing
        if j==2:
            X=pt1[0]+1.95*k
            Y=pt1[1]+.96*z
            w*=1.28
        if j==3:
            # Leave a pocket around the two points. No third star.
            X=pt2[0]+13.*z
            Y=453.2+dy*.692
            alpha*=1.-.71*event(t,54.736,.627)
            w*=.87
        if j==4:
            X=pt2[0]-4.38+6.1*k
            Y=pt2[1]+.42*z
            w=33.+10.*z
            alpha*=.841
        if j==5:
            X=x+4.3+5.7*k+dx-12.*opening
            Y+=6.3-3.8*opening
            w*=.826+.134*opening
            alpha*=.56+.42*opening
        w*=g.spread*D.spread
        h*=g.height*D.taper
        if j==4:
            left=944.3-113.*S(t,54.966,55.176)
            b=.5*w-X+left
            d=.5*(b+sqrt(b*b+13.))
            X+=.5*d
            w-=d
        if j>=5:alpha*=1.-.235*opening
        slope=tilt+.57*g.sway*(2.13*k+2.67*z)
        brush(v,j,X,Y,w,h,ink,alpha,slope,.83*z,g)
    for i,(X,Y,r,a,when) in enumerate([(*pt1,25.1,-6.,54.751),(*pt2,14.2,12.,54.822)]):
        wave=ph[i*2]
        theta=a+D.profile*wave[2]
        size=r*event(t,when,.587)
        v.star(X,Y,size*.959,P if i==0 else C,1.,theta,1.118)
        if not i:v.star(X,Y,size*.78,C,1.,theta,1.118)
    k=e(t,54.789,55.035,55.227)
    if k>.0001:
        pool(v,*pt1,41.,26.,0xffffda82,.517*k)
        pool(v,*pt1,15.,46.,WH,.613*k)

def attach(prior,G):
    @wraps(prior)
    def reflected(v,t,sx):
        if not 54.73<t<55.48:return prior(v,t,sx)
        return cast(v,t,sx,G)
    return reflected
def install():
    if getattr(bay.morning_glints,'_solstice54',False):return
    bay.morning_glints=attach(bay.morning_glints,design)
    bay.morning_glints._solstice54=True
