"""Retrace the narrow upper hem, in the moving fabric's material coordinates."""
from functools import lru_cache, wraps
from math import atan2, degrees
import numpy as np
import fitting,spool
from paper import R,C,S,shape
from math import sin,pi

SCALE=951./1536.
@lru_cache(1)
def bindings():
    mesh=fitting.materials()[1]
    img=np.asarray(mesh.image)
    # Read the upper of the two ivory stripes, skipping dark fold steps.
    rows=[]
    for start,stop in [(151,208),(213,291),(298,428),(435,561),(572,708),(717,846)]:
        for x in np.linspace(start,stop,1+int(np.ceil((stop-start)/6))).round().astype(int):
            loc=(img[932:1152,x,1]>160)&(img[932:1152,x,3]>200)
            edges=np.nonzero(np.diff(np.r_[0,loc,0]))[0].reshape(-1,2)+932
            widths=edges[:,1]-edges[:,0]
            widths=edges[widths>=3]
            if len(widths)<2: continue
            bot=widths[-1]
            top=widths[-2]
            y=top.mean() if top[1]-top[0]<20 else bot.mean()-17
            rows.append((float(x)+.5,y))
    uv=np.array(rows)
    # Store barycentric weights once. Project the same points at each lift.
    A,B,D=mesh.coord[mesh.faces.T]
    BA=B-A;DA=D-A
    T=np.stack((BA,DA),axis=-1)
    valid=abs(np.linalg.det(T))>1e-8
    inv=np.linalg.inv(T[valid]);tri=mesh.faces[valid]
    out=[];weight=[]
    for pt in uv:
        v,w=np.einsum("ijk,ik->ji",inv,pt-A[valid])
        k=np.minimum(np.minimum(v,w),1.-v-w).argmax()
        assert min(1.-v[k]-w[k],v[k],w[k])>-.01
        out.append(tri[k]);weight.append((1.-v[k]-w[k],v[k],w[k]))
    return uv,np.asarray(out),np.asarray(weight)
def path(frame):
    mesh=fitting.materials()[1]
    uv,tri,wt=bindings()
    body=mesh.place(frame/60.-spool.START)
    v=fitting.project(body)
    xy=(v[tri]*wt[:,:,None]).sum(axis=1)
    return (xy-[512.,0.])*SCALE+[960.,75.]

def cubic(a,b,c,d,n=32):
    x=np.linspace(0.,1.,n)[:,None]
    return a*(1-x)**3+3*np.array(b)*x*(1.-x)**2+3*np.array(c)*x*x*(1.-x)+d*x*x*x
def route(f):
    hem=path(f)
    lo=hem[0];hi=hem[-1]
    # Both turns begin or end under the original measuring tapes.
    start=cubic(np.array([665.,777.]),(666.,726.),lo+(-36.,-21.),lo)
    end=cubic(hi,hi+(30.,-41.),(1272.,587.),np.array([1310.,675.]))
    pts=np.vstack((start[:-1],hem,end[1:]))
    arc=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    a,b=arc[31],arc[-32]
    if f<7065.5:
        p=max(0.,(f-7058.1)/7.4)
        s=a*(p+.35*p*(1.-p))
    elif f<7103.5:
        p=(f-7065.5)/38.
        s=a+(b-a)*(p-.046*sin(2.*pi*p))
    else:
        p=min(1.,(f-7103.5)/12.)
        s=b+(arc[-1]-b)*(.67*p+.33*p*p)+19.2*max(0.,f-7115.5)
    return pts,arc,s,a,b
def stroke(v,pts,s,x0,x1,width,color=R,alpha=1.):
    x0,x1=max(0.,x0),min(s[-1],x1)
    if x1<=x0:return
    a,b=np.searchsorted(s,[x0,x1])
    point=lambda u: [np.interp(u,s,q) for q in pts.T]
    segment=[tuple(point(x0)),*list(map(tuple,pts[a:b])),tuple(point(x1))]
    v.poly(segment,color,width,alpha)
def paint(v,f):
    pts,arc,s,a,b=route(f)
    with v.at():
        # Stay behind the inner outline of both moving tapes.
        v.disc(960.,537.,342.5)
        # Only a short length of the existing red thread follows the flower.
        # A taper lets the ivory stripe return in its wake.
        start=s-194.
        for j in range(8):
            lo=start+8.*j
            w=S(j+.75,0.,8.)
            stroke(v,pts,arc,lo,lo+8.,5.65*(.25+.75*w),R,.75+.25*w)
        stroke(v,pts,arc,start+64.,s,5.65)
        if s>=arc[-1]:return

        # The flower tilts edge-on as it goes behind the left pleat.
        # Thread alone crosses in front of the knees.
        k=(s-a)/(b-a)
        if .26<k<.735:return
        u=bindings()[0][:,0]
        p0,p1=pts[31:-31][np.searchsorted(u,[297.,716.])]
        q=(p0+[11.,-64.],p1+[-29.,-64.],p1+[81.,176.],p0+[-39.,176.])
        v.clipshape(shape(*[tuple(p) for p in q],()),True)
        d=S(k,.036,.22)*S(k,.943,.746)
        def point_at(t):
            return np.array([np.interp(t,arc,xy) for xy in pts.T])
        x,y=point_at(s)
        dx,dy=point_at(s+12.)-point_at(s-12.)
        slope=degrees(atan2(dy,dx))
        spin=88.+183.*s/arc[-1]
        with v.at(x,y,1.,slope):
            v.c.scale(1.-.17*d,1.-.56*d)
            v.flower(0.,0.,21.5,R,C,spin-slope)

def install():
    old=spool.girl
    if getattr(old,'_thread392',False):return
    @wraps(old)
    def show(v):
        old(v)
        f=v.t*60.
        if 7058.1<f<7126.5:paint(v,f)
    show._thread392=True
    spool.girl=show
