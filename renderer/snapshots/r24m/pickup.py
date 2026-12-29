"""The dark oval at the end of the tail is the first notehead on the page."""
from paper import *
import dazzle
from melody import Note,Score,SPACE,staff,drawnote
from acting_curves import Curve as K
TX=K(100.906,1137.57,100.96,1137.31,101.,1136.71,101.04,1135.83,101.08,1134.64,
     101.12,1133.18,101.16,1131.45,101.2,1129.56,101.24,1127.71,101.28,1125.79)
TY=K(100.906,378.13,100.96,382.37,101.,385.59,101.04,388.84,101.08,391.84,
     101.12,394.66,101.16,397.04,101.2,398.96,101.24,400.38,101.28,401.33)
TA=K(100.94,-43.17,101.,-44.14,101.04,-43.89,101.08,-44.85,101.12,-44.47,
     101.16,-44.73,101.2,-44.97,101.24,-44.79,101.28,-45.69)
TURN=K(101.083,-21.7,101.228,-16.,101.473,24.,101.572,17.,101.689,-5.,101.795,1.,101.965,0.)
SIZE=K(101.101,1.,101.243,1.45,101.388,1.51,101.556,1.24,101.690,1.087,101.767,.992,101.891,1.)
# Send the paper into the tip on the ascending arc. Length units are screen pixels.
page=K(100.895,2510.,100.956,2230.,100.998,1904.,101.055,1526.,101.125,1133.2,
       101.178,856.,101.232,629.,101.28,404.,101.363,-48.,101.49,-638.)
AX=K(101.168,0.,101.2,.014,101.285,.132,101.397,.38,101.551,.796,101.642,.953,101.725,1.)
AY=K(101.168,0.,101.288,-.206,101.363,-.124,101.536,.46,101.676,.951,101.731,1.014,101.815,.992,101.89,1.)
def note(m):
    t=m.t; n=m.note(0)
    x=lerp(TX(t),n.x,AX(t))
    y=lerp(TY(t),n.y,AY(t))
    k=S(t,101.166,101.512)
    q=S(t,101.58,101.764)
    a=lerp(TURN(t),n.rise,q)
    w=lerp(72.9,67.,k)
    h=lerp(61.62,43.,k)
    z=SIZE(max(101.101,t-.067*(1.-S(t,101.169,101.354))))*lerp(1.,n.scale,S(t,101.59,101.76))
    asc=S(t,101.146,101.296)
    open2=S(t,101.193,101.373)
    return Note(x,y,w,h,lerp(TA(t),a-23.,k),a,z,N,2),asc,open2
SLOPE=K(101.198,.65,101.314,-.01,101.49,-.44,101.648,-.27,101.752,.065)
def unspool(v,m,n):
    t=m.t
    if t>=101.689:
        m.lines(v);return
    if t<101.216:return
    # The lower thread must be laid down before a paw touches it.
    if t>101.336:
        root=lerp(1944.,-7.,S(t,101.337,101.556))
        width=1948.-root
        if width>5.:
            v.poly([(x,m.rail(x)) for x in np.arange(root,1952.,12.)],N,3.)
    nudge=S(t,101.21,101.381)
    f=S(t,101.474,101.688)
    fan=S(t,101.241,101.497)
    stretch=S(t,101.532,101.691)
    slope=SLOPE(t)
    end=lerp(n.x+22.,1944.,S(t,101.204,101.434))
    start=lerp(n.x,-7.,stretch)
    seq=[]
    for x in np.linspace(start,end,1+ceil((end-start)/10.)):
        local=S(x,start,start+273.)
        s=x-start
        w=exp(-s/281.)
        fin=m.center(x)
        accent=76.*sin(s/232.+.66)*local
        y=n.y+s*slope*w+accent
        k=lerp(S(s,0.,579.)*S(t,101.287,101.59),1.,f)
        base=lerp(y,fin,k)
        gap=SPACE*(lerp(local*fan,1.,f))
        seq.append((x,base,gap))
    for j in range(-2,3):
        v.poly([(x,b+j*h) for x,b,h in seq],N if j!=2 else R,
            4 if j!=2 else 8.,nudge if j==2 else nudge*fan)

def glint(v,t):
    if not 100.956<t<101.336:return
    small=event(t,100.956,.275)
    x,y=TX(t),TY(t)
    # The glint is on the printed oval, then leaves with the rising note.
    v.star(x-6.+10.*S(t,100.98,101.219),y-2.-8.*S(t,100.98,101.219),
           17.4*small,C,1,39.*(t-101.09),1.22)
def paperedge(v,t):
    x=page(t)
    # Radius is deliberately broad, so the face is gone in a few frames.
    edge=[(x+.13*(y-395)+.000814*(y-395)**2,y) for y in range(-24,1145,8)]
    v.clipshape(polygon(edge+[(1940.,1136.),(1940.,-31.)]))
def reprise(v):
    t=v.t
    if t<100.895:
        dazzle.take(v);return
    if t>=101.891:
        staff(v);return
    m=Score(t)
    n,opening,flag=note(m)
    wipe=t<101.522
    if wipe:dazzle.take(v)
    with v.at():
        if wipe:paperedge(v,t)
        v.all(C)
        unspool(v,m,n)
        m.front(v,False)
        if t>=101.068:drawnote(v,n,opening,flag,S(t,101.17,101.29))
    glint(v,t)
