"""Let the reflected sun break up a little in front of the passing boat."""
from paper import *
import harborsigns28 as port
import seafold as sea, accordions as sheet
import firstferry57 as rise
from lampboat import Board,waveflag
import numpy as np
pick=2
class Sea:
    def __init__(self,view,t):
        self.v=view
        o=sheet.left(t)
        # Re-express the station points in the flat water layer.
        old=sea.weight
        try:
            sea.weight=rise.afloat
            x,y,z,yaw,pitch,a=sea.rock(t)
        finally:sea.weight=old
        b=Board(t,yaw,pitch)
        m=sea.turn(a)*z/o.size
        u=complex(x-o.x,y-o.y)/o.size
        p=[*[(x,y-112.,h)for x,y,h in waveflag(t)[::4]],
                  (24.,-123.,0.),(24.,-99.,0.),(24.,-83.,0.),
                  (-48.,-94.,0.),(43.,-78.,0.),(58.,-56.,18.),(94.,-34.,0.)]
        self.s=m
        centers=[u+m*complex(*b.pt(*k))for k in p]
        if t<191.476:
            def layer(k,h=0.):
                R=o.faces*(1.-k)+np.eye(3)*k
                P=o.O+h*k*o.normal
                return np.column_stack([R[:,0],R[:,1],P])
            inv=np.linalg.inv(layer(S(t,191.248,191.476)))
            M=inv@layer(rise.direction(t),-2.92*(1.-S(t,191.22,191.318)))
            def adjust(q):
                r=M@np.array([q.real+rise.lateral(t),q.imag,1.])
                return complex(r[0],r[1])/r[2]
            centers=[adjust(c)for c in centers]
        self.points=[(q.real,q.imag,h*abs(m)) for q,h in zip(centers,[9.]*5+[3.,4.,4.,9.,6.,6.,4.])]
        self.gate=S(t,191.23,191.293)*(1.-S(t,191.9,192.08))
    def __getattr__(self,n):return getattr(self.v,n)
    def mod(self,x,y,r):
        # Measure the distance to a horizontal ellipse including its tips.
        dist=min((max(0.,abs(x-u)-r)**2+1.61*(y-w)**2)**.5-j for u,w,j in self.points)
        gain=[0.,.63,.91,1.][pick]
        return 1.-self.gate*gain*(1.-S(dist,3.,32. if pick<3 else 54.))
    def oval(self,x,y,w,h,c,a=1.,sw=0.):
        q=self.mod(x,y,.5*w)
        self.v.oval(x,y,w*(.71+.29*q),h,c,a*q,sw)
    def star(self,x,y,r,c,a,*args):
        q=self.mod(x,y,.29*r)
        self.v.star(x,y,r*q**.45,c,a*q,*args)
def install():
    prev=port.orig.glint
    if getattr(prev,'_day57',False):return
    def glints(v,t,cx,j):
        if pick and not j and 191.23<t<192.08:
            v=Sea(v,t)
        return prev(v,t,cx,j)
    glints._day57=True
    port.orig.glint=glints
