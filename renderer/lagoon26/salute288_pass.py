"""A held V relaxes into a lowered hand before the smile turns to closed eyes.

Append after the existing coda113_promise sign on IrisInk64_03, IrisInk64_04
and Clover58_04. Only the near arm changes time. The portrait, cuff, hair
and frame retain their original exposure, including each subframe.
"""
from math import cos, sin, pi, radians
import slantstep as stage


def _ease(f,a,b):
    return stage.sc((f-a)/(b-a))


def _relax(path,f):
    # cuffed26.lift_hand authors one outline, with the two fingertip caps
    # drawn as cubics between quadratic sides. Re-pose the original points
    # after its finger acting, keeping the web, thumb and palm anchors.
    verbs=tuple(map(int,path.getVerbs()))
    if path.countPoints()!=40 or verbs[4:13]!=(2,2,4,2,2,2,4,2,2):
        raise RuntimeError('Expected the cuffed26 V outline')
    z=[complex(p.x(),p.y()) for p in path.getPoints(40)]
    close=_ease(f,11345.3,11358.)
    bend=16.1*_ease(f,11348.,11366.)
    # The two fingers adduct about separate knuckles. The more upright
    # finger then turns towards the palm, shortening in projection.
    knuckles=((10,16,.5*(z[9]+z[16]),3.7,.08),
              (19,26,.5*z[18]+.25*(z[25]+z[26]),-3.65,1.))
    for lo,hi,origin,deg,flex in knuckles:
        theta=radians(deg*close)
        rot=complex(cos(theta),sin(theta))
        for i in range(lo,hi):
            w=1. if lo<i<hi-1 else .57
            z[i]=origin+rot*(z[i]-origin)+1j*bend*w*flex

    # Follow each distal axis halfway with the cap. Meet the shaft with
    # matching tangents instead of pinching the pads as the hand bends.
    for i in (11,20):
        j=i+3
        out=z[i]-z[i-1]
        back=z[j]-z[j+1]
        axis=out/abs(out)+back/abs(back)
        half=.5j*abs(z[j]-z[i])*axis/abs(axis)
        centre=.5*(z[i]+z[j])
        z[i]+=close*.48*(centre-half-z[i])
        z[j]+=close*.48*(centre+half-z[j])
        for k,d in ((i,1),(j,-1)):
            tangent=z[k]-z[k-d]
            length=abs(z[k+d]-z[k])
            z[k+d]+=close*(z[k]+tangent*(length/abs(tangent))-z[k+d])

    ops=[]
    points=iter(z)
    for verb in verbs:
        n=(1,1,2,0,3,0)[verb]
        row=[]
        for _ in range(n):
            p=next(points)
            row.extend((p.real,p.imag))
        ops.append(row)
    return stage.shape(*ops)


class _Palm:
    """Fill and ink the same silhouette, leave all coda113 detail alone."""
    def __init__(self,v,f):
        self.v=v
        self.f=f
        self.raw=self.shape=None
    def __getattr__(self,key):
        return getattr(self.v,key)
    def path(self,p,*args,**kw):
        if self.raw is None:
            self.raw=p
            self.shape=_relax(p,self.f)
        return self.v.path(self.shape if p is self.raw else p,*args,**kw)


def install():
    previous=stage.broad
    if getattr(previous,'_salute288',False):
        return
    if not getattr(stage.sign,'_coda113',False):
        raise RuntimeError('Install salute288_pass after coda113_promise')

    def broad(v,t):
        f=60.*t
        if not 11345.3<f<11377.5:
            return previous(v,t)
        # A short finger lead, then one continuous arc. Let the wrist
        # follow through below the frame. Both pads clear on the same beat.
        h=stage.res(f,11348.5,11378.45)
        u=stage.sc(h)+.715*h*h*(1.-h)**2
        bank=sin(pi*h)**1.6
        reach=13.+24.*_ease(f,11357.4,11364.9)
        fold=.54*_ease(f,11347.8,11367.)+.46*_ease(f,11359.,11376.)
        x=299.+82.*u-reach*bank*bank
        y=833.+653.*u
        with v.at(x,y,1.-.061*bank,17.5*u-3.65*bank):
            v.c.translate(-299.,-833.)
            stage.sign(_Palm(v,f),fold)

    broad._salute288=True
    stage.broad=broad
