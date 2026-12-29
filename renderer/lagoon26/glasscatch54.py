"""The two focusing accents live in the faceplate plane, clear of the
rangefinder pip, index finger and thumb; no glow cast on the hand."""
from paper import S, mix
from glass_view import LIGHT
import numpy as np
import glass_view as lens,daybox,dayblouse
original=lens.glass
choice=7
def trims(f,j):
    k=1.-S(f,847.32,873.24)
    r=73.2
    if j==1:
        return ((r+1.68*k,164.+8.5*k,203.9-5.8*k,1.42,.0,LIGHT,.84),
                (r+1.68*k,-3.85+8.*k,30.+4.8*k,1.42,.0,LIGHT,.84))
    if j==2:
        return ((r+.53*k,162.4+9.78*k,204.3-9.*k,1.88,.72,mix(LIGHT,0xffffd79e,k),.85),
                (r+.53*k,-3.65+10.*k,30.8+3.26*k,1.86,.72,0xffdae8ff,.795))
    if j==3:
        return ((r-.93,165.5+7.*k,201.8-3.*k,1.63,.53,0xffc9deff,.625),
                (r-.93,-4.3+7.1*k,30.55-3.*k,1.63,.53,0xffc9deff,.625))
    if j==5:
        return ((69.05+1.36*k,161.+11.*k,204.8-7.8*k,1.58,.64,mix(LIGHT,0xffffd599,k),.778),
                (69.05+1.36*k,-6.4+10.*k,30.6+2.6*k,1.61,.64,0xffcfddf3,.71))
    if j==6:
        # Centerline at a narrow strip engraved into the body ring.
        return ((68.5,155.+9.*k,204.6-5.8*k,1.37,.67,mix(LIGHT,0xffffd59e,k),.86),
                (68.5,-7.2+14.*k,32.-1.*k,1.37,.67,0xffbfd7fa,.84))
    if j==7:
        # A warm left and a cool right. Leave a printable channel of navy.
        return ((69.93+1.32*k,160.4+11.2*k,204.4-7.38*k,1.73,.694,mix(LIGHT,0xffffd69b,k),.814),
                (69.93+1.32*k,-6.15+10.36*k,31.45+2.58*k,1.725,.694,0xffd4e2fa,.758))
    return ()
def trace(q,opt):
    r,a,b,w,taper,c,amp=opt
    n=54
    u=np.linspace(.0,1.,n)
    a=np.deg2rad(a+(b-a)*u)
    hw=.5*w*(1.-taper*(1.-np.sin(np.pi*u)**.657))
    x=np.cos(a);y=np.sin(a)
    lens=daybox.Plate(q.box,432.)
    dist=np.r_[r+hw,(r-hw)[::-1]]
    xyz=lens.form(635.+dist*np.r_[x,x[::-1]],759.8+dist*np.r_[y,y[::-1]])
    return dayblouse.project(xyz)
def cast(v,q,j):
    t=q.t
    f=t*60.
    if not j or f<=844.92 or f>=929.5:return original(v,q)
    a=S(f,844.92,857.16)*(1.-S(f,906.,923.))
    if a<=0.:return
    for opt in trims(f,j):
        v.poly(trace(q,opt),opt[5],.0,a*opt[6],True)
def glass(v,q):
    return cast(v,q,choice)
def install():
    lens.glass=glass
