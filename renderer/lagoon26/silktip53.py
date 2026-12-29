"""One short pleat in front, resting clear of the skirt as in the clock
portrait. The hand still passes in front of the cloth. Both the ink and
the contact shade use the same curve and the same anchor at the bow."""
import longing
from math import exp,sqrt

def motion(t,q,lean=-3.2,bias=196.75,windscale=1.):
    l,w1,r,w2,x,y=q[1]
    h,y1,j,y2,b,d=q[2]
    # Keep the slight drag of the palm on the hanging pleat when the
    # hands separate. Then only the more damped component of the wind
    # already felt by the loose end reaches the front panel.
    wind=longing.air(t-.076)-.36
    z=t-205.407
    held=exp(-z*z/.054)
    fall=exp(-((z-.217)/.222)**2)
    dx=lean+windscale*(4.71*wind[3]+.864*wind[2]+.52*fall-1.56*held)
    chord=bias+1.21*wind[2]-1.51*wind[4]+.62*fall-.59*held
    dy=sqrt(chord**2-(x+dx)**2)-y
    p=(l+.28*dx,w1+.1*dy,r+.59*dx,w2+.62*dy,x+dx,y+dy)
    v=(h+dx,y1+.78*dy,j+.22*dx,y2+.21*dy,b,d)
    return [q[0],p,v,q[3]]

def install():
    base=longing.cloth
    if getattr(base,'_pleat53',False):return
    def turn(v,q,thickness=2.74):
        if 202.36<v.t<=214.225 and thickness==2.91 and len(q)==4 and q[0]==(-12.,12.):
            q=motion(v.t,q)
        return base(v,q,thickness)
    turn._pleat53=True
    longing.cloth=turn
