"""#338 Q. One push-off, a staggered hock release and a trailing tail.

Append to the V63 Frost70_07, Porcelain01, Ember68_01, Ember68_02 reels.
The moving cat alone passes through this rig. Both still exposure routines
and every live sample from the moment of contact retain their own poses.
"""
from functools import lru_cache, wraps
from math import radians
import cv2
import numpy as np
import petalcatch as cat
import flutter6_pose as pose
import motion
from paper import sk, sampler
from indicate import xy

START = 4230.6
GAP = 4.
END = START + 16. * GAP

def sm(x,a,b):
    u=np.clip((x-a)/(b-a),0.,1.)
    return u*u*(3.-2.*u)

def pulse(f,a,m,b):
    return sm(f,a,m)*sm(f,b,m)

def keys(f):
    # +rotation in this source view sweeps a paw down towards the belly.
    def q(a,b,c,df=0.):
        return pulse(f-df,a,b,c)
    def track(amount,a,b,c,push,d=0.):
        return amount*q(a,b,c,d)+push*q(4228.,4246.,4261.,d*.48)
    # Shank, hock, toes. The near hock releases about nine frames first.
    near=[track(-3.1,4242.,4260.,4284.,1.6),track(-11.8,4242.,4260.,4284.,7.1,4.1),track(-4.2,4242.,4260.,4284.,4.2,8.3)]
    far=[track(1.35,4251.,4268.,4289.,-.6),track(6.4,4251.,4268.,4289.,-1.5,5.3),track(2.3,4251.,4268.,4289.,-2.,8.8)]
    tail=[3.35*q(4229.,4254.,4282.), 4.4*q(4229.,4254.,4282.,5.5),-5.*q(4229.,4254.,4282.,10.)]
    return near,far,tail

def inv(p,c,degrees,gate):
    # Integrate a backwards rotation only on the bone's side of its joint.
    # Midpoint integration lets the paw rotate as one around the hock.
    if abs(degrees)<.00001:return p
    steps=max(4,int(abs(degrees)*.8))
    dt=-radians(degrees)/steps
    for _ in range(steps):
        delta=p-c
        sweep=dt*gate(p.real,p.imag)
        mid=p+.5j*sweep*delta
        ang=dt*gate(mid.real,mid.imag)
        p=c+delta*(np.cos(ang)+1j*np.sin(ang))
    return p

def ankle(z,near,far):
    # The separation fans out from the original overlap, with the same
    # skin, contact shadow and taper on each side of the leg as it bends.
    def rear(x,y):
        delta=np.maximum(0.,x-810.)
        return sm(y,955.+.466*delta,976.+.71*delta)
    def front(x,y):return (1.-rear(x,y))*sm(y+.43*(x-850.),796.,852.)
    n0,n1,n2=near
    f0,f1,f2=far
    z=inv(z,736+856j,n0,lambda x,y:sm(x-.12*(y-880.),779.,938.)*front(x,y))
    z=inv(z,916+898j,n1,lambda x,y:sm(x+.29*(y-900.),836.,989.)*front(x,y))
    z=inv(z,1012+957j,n2,lambda x,y:sm(x+.62*(y-951.),950.,1060.)*front(x,y))
    z=inv(z,662+918j,f0,lambda x,y:sm(y+.16*(x-760.),929.,1078.)*sm(x,609.,763.)*rear(x,y))
    z=inv(z,772+990j,f1,lambda x,y:sm(y+.15*(x-780.),991.,1090.)*rear(x,y))
    z=inv(z,863+1090j,f2,lambda x,y:sm(y+.68*(x-851.),1038.,1149.)*rear(x,y))
    return z

def tip(z,angles):
    # Follow the open air between both scarf ends and the arc of the tail.
    def free(x,y):
        lo=822.+131.*sm(y,372.,459.)+33.*sm(y,501.,555.)-166.*sm(y,576.,669.)
        return sm(x,lo,lo+55.)
    z=inv(z,936+692j,angles[0],lambda x,y:free(x,y)*sm(y,757.,574.))
    z=inv(z,1104+558j,angles[1],lambda x,y:free(x,y)*sm(y,668.,454.))
    z=inv(z,1101+425j,angles[2],lambda x,y:free(x,y)*sm(y,548.,380.))
    return z

def smooth_weight(u):
    x=abs(u)
    if x>=2.:return 0.
    if x>=1.:return (2.-x)**3/6.
    return 2./3.-x*x*(1.-.5*x)

def kernel(j):
    return lambda t:smooth_weight((t*60.-START)/GAP-j)

def old(f):
    return np.asarray(f.maps),list(f.keyed)

def compose(f,maps,t,end,start):
    # Evaluate the existing flutter6 ankle motion at the moved coordinates.
    # The lattice is combined first, so only the original ink is sampled.
    data,tracks=maps
    wt=np.array([k(t)for k in tracks],np.float32)
    v=np.einsum('i,ihwd->hwd',wt,data)
    x,y,w,h=f.rect
    rows,cols=f.x.shape
    coord=np.stack(((end.real-x+.5)*(cols/w)-.5, (end.imag-y+.5)*(rows/h)-.5),axis=-1).astype(np.float32)
    sample=cv2.remap(v,coord,None,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    dx,dy=np.moveaxis(v-sample,-1,0)
    return start-end+dx+1j*dy

def add(r):
    pose.follow(r)
    fields={f.rect[:2]:f for f in r.fields}
    hind,tail=fields[474,725],fields[828,216]
    legs=np.asarray(hind.x,dtype=float)+1j*hind.y
    end=np.asarray(tail.x,dtype=float)+1j*tail.y
    stock=old(hind)
    # Uniform cubic B-spline weights have zero speed and acceleration at
    # the endpoints. No periodic term or second kick on the way down.
    for j in range(2,15):
        control=kernel(j)
        n=START+GAP*j
        near,far,angles=keys(n)
        arch=ankle(legs,near,far)
        delta=compose(hind,stock,n/60.,arch,legs)
        # Limit the joints to their own silhouettes and sampling margins.
        delta *= sm(hind.x,589.,643.)
        hind.pose(control,delta.real,delta.imag)
        delta=end-tip(end,angles)
        # Reserve the lower red ribbon and its two-cell bicubic sampling halo.
        # Its active cutoff lies in open air between the tail and the scarf.
        delta[(tail.x<986.) & (tail.y>549.) & (tail.y<614.)]=0.
        delta *= sm(tail.y,260.,313.)
        tail.pose(control,delta.real,delta.imag)

@lru_cache(1)
def actor():
    r=motion._Rig('jump',add)
    r.name='flutter6_reach'
    return r


def install():
    original=cat.reach
    if getattr(original,'_pounce338',False):
        return

    @wraps(original)
    def reach(v):
        if not START<v.t*60.<END:
            return original(v)
        # Same centre of mass, roll, cel, lids and pressing paw as pose.live.
        z,h,a=pose.pounce(v.t)
        with v.at(*xy(z),-1.,a,1.):
            v.c.translate(-.5*h,-.5*h)
            actor().render(v.c,v.t,pose.surface(v.t),h,h,sk.Paint(AntiAlias=True),
                           sampler('linear'),True)

    reach._pounce338=True
    cat.reach=reach
