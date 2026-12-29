"""Silkfold, after oa_scene + lead6_hem. Hold the dark ink to the first crease.

Only the release of this pair changes. The incoming score, red lettering,
cloth, projected boat and the new line at screen left all use their own cues.
"""
from functools import wraps
from math import atan2, degrees, cos, sin, sqrt
import numpy as np
import canvasail as sheet
import linen
from paper import Q, S, N, sk, glyph

# The flap has travelled 180*a degrees. A little stagger leaves a single
# moving accent and clears the new line before its first bright stroke.
RELEASE=((.0,.240),(.075,.335))

def _turn(v,a,xy,theta,alpha):
    """Carry the left side of the first glyph round the sheet's real hinge."""
    p,ox,oy,_=glyph(Q['dsheet'][0][0],'m900')
    u=209./256.*np.array([cos(theta),sin(theta)])
    w=np.array([-u[1],u[0]])
    xy=xy-ox*u-oy*w
    ink=sk.Path(p)
    ink.transform(sk.Matrix.MakeAll(u[0],w[0],xy[0],u[1],w[1],xy[1],0.,0.,1.))

    # Split the mark on the flat continuation of the central panel.
    # Its spine stays in screen coordinates while the outer rim turns.
    top,base,rim=a.map([sheet.LIP,sheet.LIP,0.],[-1.,1.,-1.],1)
    across=rim-top
    mask=sk.Path()
    mask.moveTo(*top)
    mask.lineTo(*base)
    mask.lineTo(*(base+across))
    mask.lineTo(*rim)
    mask.close()
    left=sk.Op(ink,mask,sk.PathOp.kIntersect_PathOp)
    right=sk.Op(ink,mask,sk.PathOp.kDifference_PathOp)

    # x' = x + distance_to_hinge(x) / panel_width * displacement_of_rim.
    # The hinge is fixed at every point. Unite before drawing to keep a
    # translucent antialias seam from crossing the same stem twice.
    normal=np.array([base[1]-top[1],top[0]-base[0]])
    offset=a.map(.0,-1.,0)-rim
    skew=np.outer(offset,normal)/np.dot(across,normal)
    shift=-skew@top
    left.transform(sk.Matrix.MakeAll(
        1.+skew[0,0],skew[0,1],shift[0],
        skew[1,0],1.+skew[1,1],shift[1],0.,0.,1.))
    combined=sk.Op(left,right,sk.PathOp.kUnion_PathOp)
    v.path(combined,N,a=alpha)

def _pair(v,a):
    angle=sqrt(a.a)
    for i,(hold,done) in enumerate(RELEASE):
        alpha=1.-S(angle,hold,sqrt(done))
        if alpha<.001:continue
        f=.164+i*.224
        q=a.map(f,0.)
        dx,dy=a.map(f+.041,0.)-a.map(f-.041,0.)
        tilt=.791*degrees(atan2(dy,dx))
        if i==0 and a.a>.0004:
            _turn(v,a,q,np.radians(tilt),alpha)
        else:
            with v.at(*q,r=tilt):
                v.sing('dsheet',0,0,209,N,'m900',1.,i,i+1,
                       how='flip',lead=(.131,.166)[i],a=alpha)

class _Remaining:
    """Pass through the original score without touching its painter."""
    def __init__(self,v):self.v=v
    def __getattr__(self,name):return getattr(self.v,name)
    def sing(self,key,x,y,sz,c,style,gap,start,*args,**kwargs):
        if key=='dsheet' and start<2:return
        return self.v.sing(key,x,y,sz,c,style,gap,start,*args,**kwargs)

def install():
    prior=linen.typeface
    if getattr(prior,'_shore31',False):return
    @wraps(prior)
    def print_ink(v,A,t,fold=0.):
        if not 9450.<v.t*60.<9466. or not isinstance(A,sheet.Sheet):
            return prior(v,A,t,fold)
        _pair(v,A)
        return prior(_Remaining(v),A,t,fold)
    print_ink._shore31=True
    linen.typeface=print_ink
