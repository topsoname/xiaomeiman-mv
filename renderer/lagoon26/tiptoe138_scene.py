"""A walking visitor on the quay, window sill and sand.
Append to each delivery reel. The three already timed walks keep the
same two or three supporting paws, print marks, head and tail.
No changes to the other gait in the music-line shot.
"""
from dataclasses import replace
from functools import wraps
from math import cos, sin, pi, radians
import sys

from scipy.interpolate import CubicSpline
import gait
from paper import S

# Unloaded part of one step, from last push to next placement.
# Along the path of the toe, height, pad pitch and wrist pitch.
U=[0., .072, .155, .239, .341, .44, .55, .675, .804, .93, 1.]
FORE=CubicSpline(U,[
    [0., .12, .82, 2.51, 2.02, .21, -.66, .08, .63, .11, 0.],
    [0., .01, -.26, -.63, -1.78, -2.7, -2.21, -.58, .69, .165, 0.],
    [0., 4.7, 17., 31., 47., 52., 34., 12., 6., .92, 0.],
    [0., 1., 4., 7.5, 14., 21., 17., 7., 2., .15, 0.]
],axis=1,bc_type='clamped')
HIND=CubicSpline(U,[
    [0., -.12, -1.5, -3.8, -3.97, -3.2, -1.3, -.25, .32, .14, 0.],
    [0., .04, .34, -.13, -.75, -1.29, -.93, -.21, .08, .08, 0.],
    [0., 2., 8., 18., 21., 18., 12., 7., 3., .36, 0.],
    [0., 1., 3., 6., 11., 15., 16., 9., 4., .6, 0.]
],axis=1,bc_type='clamped')

def axis(angle):
    a=radians(angle)
    return complex(cos(a),sin(a))

def xy(z):
    return z.real,z.imag

def swing(r,p,phase,start,end,under):
    if p.planted or p.lift<=.05:
        return p
    first=.589 if p.front else .612
    since=(p.phase-first)%1.
    # Gate entire swings. Leave the still peep, first partial step and
    # last incomplete stride of the sill in the original exposure.
    if since>=.411 or not start < phase-since < end:
        return p
    u=since/.411
    if p.front:
        x,lift,tip,hinge=FORE(u+.028*sin(pi*u)**2)
        x,lift,tip,hinge=x*.44,lift*2.23,tip*.986,hinge*.88
        links=(40.,43.,-1.)
    else:
        x,lift,tip,hinge=HIND(u+.031*sin(pi*u)**2)
        x,lift,tip,hinge=x*.875,lift*1.18,tip*.71,hinge*1.25
        links=(39.,48.,1.)

    # Let the wrist lead the toes at pickup. At full reach the foot
    # is already opening, with an undisturbed heel-to-pad length.
    k=S(p.lift,.05,1.41)
    turn=p.tilt+k*float(tip)
    before,after=axis(p.tilt),axis(turn)
    A=complex(*p.pad)
    B=complex(*p.wrist)
    C=A+11.*(before-after)+k*complex(x,-lift)
    D=C+(B-A)*axis(k*float(hinge))
    joint=gait.triangle(p.root,xy(D),*links)

    # Project the ball of a moving foot to the existing soft underpaint.
    # The sand painter already adds its own angle offset to that mark.
    drift=(C-A+7.*(after-before)).real
    if under:
        drift-=under*8.63*(sin(radians(2.74*turn))-sin(radians(2.74*p.tilt)))
    mark=(p.contact[0]+drift*r.zoom,p.contact[1])
    gap=-C.imag-8.5-max(0.,10.3*after.imag)
    shade=p.lift+k*(gap-p.lift)
    return replace(p,joint=joint,wrist=xy(D),pad=xy(C),tilt=turn,
                   lift=max(0.,shade),contact=mark)

def attach(module,fn,first,last,start,end):
    source=sys.modules.get(module)
    if source is None:
        return
    prior=getattr(source,fn)
    if getattr(prior,'_tiptoe138',False):
        return

    @wraps(prior)
    def timing(t,*args,**kwargs):
        shot=prior(t,*args,**kwargs)
        if not first < t*60. < last:
            return shot
        r,q,*rest=shot
        if r.gait or r.theta:
            return shot
        under=source.style.under if module=='noon21_bask' else 0.
        paws=tuple(swing(r,p,q,start,end,under) for p in r.paws)
        return replace(r,paws=paws),q,*rest

    timing._tiptoe138=True
    setattr(source,fn,timing)

def install():
    attach('seawall28','rig',255.4,431.,-.17,3.35)
    attach('windowcat','cue',1200.4,1382.9,1.33,5.35)
    attach('noon21_bask','rig',4614.,4735.,.33,3.63)
