"""Meet the painted chin under the turn and carry the same neckline
into the lens. Attach after the acting layers on the existing reels.
All positions are in the dancer's original cel units.
"""
import blouse as b
import numpy as np
from girasole import function
from pivot import Dance, rock, delta, S
from stagebody import project, Rxyz, smooth, vec
from math import radians,cos,pi

def jaw(s,xyz,yaw):
    # The bottom of the two cubic strokes in the rotating jaw. Keep a single
    # little wedge of bounce on the other surface, tucked below that anchor.
    a=abs(yaw)
    x=function((0,25,55,84,100,104,95,88))(a)*(1. if yaw>=0. else -1.)
    y=function((134,134,130,122,112,103,94,83))(a)-.5
    ca=cos(radians(a))
    z=32.+86.*(1.-smooth(np.hypot((x+4.)/170.,(y+5.)/170.),0.,1.3))
    m=Rxyz(.66*s.lean,0,.89*rock(s.t)-6.71*ca)
    tip=project(s.skull+vec(0,6.-1.78*ca,0)+m@vec(x,y,z)*1.01)
    k=project(xyz)
    axis=project(s.throat)[0]
    p=k[...,0]
    u=p-(.63*axis+.37*tip[0]-4.)
    r=np.hypot(u,6.)-6.
    brim=tip[1]+16.9-.34*r+.108*(p-tip[0])
    shadow=1.-smooth(k[...,1]-brim,-2.3,2.3)
    return b.lerp3(b.rgb(b.BONE),b.rgb(0xfff2c6a9),.72*shadow)

def relief(s,x,t):
    from stagebody import FOCAL,AX,AY
    # The line already belongs to the jaw plane. The throat has its own
    # lining, set back just enough that both cels cannot ink the same edge.
    peak=9.+10.*S(-delta(s.torso),-8.,25.)
    y=(x-s.throat)@s.chest[:,1]
    bowl=smooth(y,-86.,-42.)*smooth(y,4.,-18.)
    drop=t*peak*bowl*smooth(x[...,2]-s.throat[2],-4,21)
    pin=vec(AX,AY,FOCAL)
    return x+(x-pin)*(drop/(FOCAL-x[...,2]))[...,None]

class Yoke:
    def __init__(self,w):
        self.w=w
        self.s=w.s

    def fabric(self,V,col,g,pen):
        s=self.s
        yaw=delta(s.head)
        amount=1.-S(abs(yaw),29.,78.)
        if amount<=0.:return self.w.fabric(V,col,g,pen)
        # The sternum and central front seam stay still. Round off only
        # the two flanks where the post joins the slope of the shoulders.
        p=(V-s.throat)@s.chest
        y=p[...,1]
        d=np.sin(np.linspace(-pi,pi,V.shape[1]))[None,:]
        upper=smooth(y,-73.,-40.)*smooth(y,9.,-16.)
        u=np.clip((y+28.)/26.5,0.,1.)
        c=(1.-np.sqrt(1.-.942*u*u))/.759168
        width=17.*c*smooth(y,25.,1.)
        # The collar sits closer to the base on the side opposite the lean.
        bias=smooth(((s.skull-s.throat)@s.chest)[0],-6.,-42.)
        shift=8.*(.55+.45*bias)*smooth(y,-85.,-47.)*smooth(y,9.,-16.)
        slack=.91+.09*d+.11*bias
        v=p.copy()
        v[...,0]+=amount*((width*slack-1.5*upper)*d-shift)
        x=s.throat+v@s.chest.T
        x=relief(s,x,amount)
        mix=.88*(1.-S(abs(yaw),24.,40.))
        if mix>0:col=col+(jaw(s,x,yaw)-col)*mix
        return self.w.fabric(x,col,g,pen)

def install():
    previous=b.neckline
    if getattr(previous,'_tidepool106',False):
        return

    def neckline(w):
        if isinstance(w.s,Dance) and 10770.<(w.s.t+179.52)*60.<10944.:
            return previous(Yoke(w))
        return previous(w)

    neckline._tidepool106=True
    b.neckline=neckline
