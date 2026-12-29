"""Test sail clearance in the eye of the camera. Alter only the bend,
preserving fabric length, width, depth, roll and the loop at the neck."""
import numpy as np, longing

def ease(s, a, b):
    q=np.clip((s-a)/(b-a),0.,1.)
    return q*q*q*(10.+q*(-15.+6.*q))

def gust(i,s,x=3.6,y=2.6,delay=8.,start=.143,stop=.518,soft=.62,beata=12426.,beatb=12618.,ra=37.,rb=40.,shape=3):
    u=i-delay*(s-.61)
    t=np.maximum(0.,1.-((u-beata)/ra)**2)**shape*x+np.maximum(0.,1.-((u-beatb)/rb)**2)**shape*y
    return np.deg2rad(ease(s,start,stop)*(1.-soft*ease(s,.741,1.))*t)

def hem(v,f,r):
    h,b,c=v
    # Solve for the width vector in the same displaced projection as the
    # moving lens. The final knot in the curve is a point, not a span.
    a=h-447.j; d=b-447.j
    xy=c[:,0]+1j*(c[:,1]-447.)
    depth=f-c[:,2]
    wz=np.zeros(len(c))
    wz[:-1]=((2.*f*xy[:-1]-(a+d)[:-1]*depth[:-1])/(a-d)[:-1]).real
    wxy=((d-a)*depth-(d+a)*wz)*(.5/f)
    # Integrate exact length segments in 3D. Rotate the paired width by the
    # same increment as the local tangent; leave the original twist intact.
    xy+=np.r_[0.j,np.cumsum(np.diff(xy)*np.expm1(.5j*(r[1:]+r[:-1])))]
    wxy*=np.exp(1.j*r)
    p=c.copy();p[:,0]=xy.real;p[:,1]=xy.imag+447.
    return (xy-wxy)*f/(depth+wz)+447.j,(xy+wxy)*f/(depth-wz)+447.j,p

def install_design(**pars):
    base=longing.flowing
    def crane(frame):
        v=base(frame)
        i=frame.g.t*60.
        if not (12384.<i<12473. or 12564.<i<12671.):return v
        s=np.linspace(0.,1.,len(v[0]))
        r=gust(i,s,**pars)
        if not np.any(r):return v
        ans=hem(v,longing.camera.__self__.z,r)
        if hasattr(frame,'_shore10_cloth'):frame._shore10_shape=ans
        return ans
    longing.flowing=crane

def install():
    if getattr(longing.flowing,'_sail53',False):return
    install_design(x=3.7,y=2.9,delay=7.,beata=12428.,beatb=12620.,ra=39.,rb=42.,shape=3,start=.128,stop=.492,soft=.67)
    longing.flowing._sail53=True
