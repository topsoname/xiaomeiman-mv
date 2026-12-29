"""Black visitor on the waterline. A small gallop through the swell.
Append after the current cut of each Tuck/Downbeat/Reedwake reel.
Clock, spine, tail, water surface and planted stamps are never moved.
Only a free paw swings. The same rig is reflected by the existing shader.
"""
from dataclasses import replace
from functools import wraps
from math import cos,sin,radians
import numpy as np
from scipy.interpolate import CubicSpline

import gait
import noon13_stride as stride

S=stride.ramp
bell=stride.bell

def axis(angle):
    a=radians(angle)
    return complex(cos(a),sin(a))

def xy(z):
    return (float(z.real),float(z.imag))

def card(t,points):
    return CubicSpline(t,np.transpose(points),axis=0,bc_type='clamped')

# Toe travel along tangent, rise away from the water, paw pitch and
# ankle pitch. Pair the forelegs as one gathering arc with different
# takeoff times, preserving the existing contact phase of each paw.
FORE=card([.238,.325,.443,.527,.635,.728,.808,.891,.979],[
 [0.,1.6,6.5,6.,7.6,10.3,11.7,5.3,0.],
 [0.,-.7,-3.,-4.,-1.,6.,6.1,1.94,0.],
 [0.,17.,36.,35.,21.,20.,21.,9.,0.],
 [0.,5.,11.,13.,8.,-10.,-13.,-5.,0.]])

# Rear feet uncurl just after kick-off. The two sides have separate
# exposure drawings. A shared return arc damps the knee as the heel
# folds, without nudging the adjacent paw off its contact mark.
KEYS=[.239,.293,.365,.451,.515,.602,.682,.747,.799,.86]
NEAR=card(KEYS,[
 [0,-1.1,-14.2,-34.3,-37.,-28.9,-10.2,-2.,-.31,0.],
 [0,.2,1.8,2.7,2.17,-1.77,-3.6,-1.95,-.48,0.],
 [0,8,49.,100.,104.,64.,16.,3.,1.2,0.],
 [0,10,34.,65.,76.,61.,27.,6.,1.31,0.]])
FAR=card(KEYS,[
 [0,-1.1,-10.7,-22.4,-29.,-27.,-19.5,-11.,-4.,0.],
 [0,.1,-2.64,-7.9,-11.8,-9.9,-7.1,-4.63,-1.96,0.],
 [0,7.,38.,73.,86.,84.,51.,21.,6.,0.],
 [0,8.,18.,43.,56.,61.,52.,31.,8.,0.]])
GATHER=card(KEYS,[
 [0,-1.02,-12.8,-34.,-41.,-36.8,-25.8,-13.4,-4.81,0.],
 [0,.2,1.2,2.7,2.48,-1.6,-8.54,-6.17,-2.1,0.],
 [0,8,41.,95.,109.,100.,59.,28.,8.,0.],
 [0,8,28.,59.,79.,89.,78.,38.,9.,0.]])

def descriptors(p):
    q=p.phase
    if p.planted:
        return
    far=not p.side
    if p.front:
        if not .238<q<.979:
            return
        x,z,pitch,hinge=FORE(q)
        x*=.846*(.887 if far else 1.)
        z*=1.22
        pitch*=.978
        hinge*=.962
        if far:
            s=bell(q,.401,.661,.981)
            z-=5.5*s
            x-=4.*s
        else:
            s=bell(q,.438,.736,.942)
            z+=2.87*s
            x+=1.9*s
        # Open a little space between the two forepaws at their pass.
        if far:
            z-=3.324*bell(q,.56,.745,.868)
        else:
            z+=4.*bell(q,.524,.693,.812)
        pitch*=1.-.15*bell(q,.295,.447,.642)
        tuck=bell(q,.589,.801,.977)
    else:
        if not .239<q<.86:
            return
        t=q+(.107 if far else .1)*.093*bell(q,.399,.625,.86)
        x,z,pitch,hinge=(FAR if far else NEAR)(t)
        dock=GATHER(q)
        if far:
            x*=.643
            z*=.854
            dock*=np.array([.82,1.,.80,.85])
        else:
            x*=.971
        w=.91*bell(q,.43,.657,.847)
        x,z,pitch,hinge=(1.-w)*np.array([x,z,pitch,hinge])+w*dock
        if far:
            coming=bell(q,.324,.447,.557)
            x+=9.*coming
            z-=3.*coming
            pitch-=5.*coming
        flow=1.-.16*bell(q,.441,.67,.788)
        x*=flow
        pitch*=flow
        tuck=0.
    return x,z,pitch,hinge,tuck

def cast(m,r,p,k):
    # Keep even the final part of a pixel under the original contact pad.
    if p.lift<=.34:
        return p
    spec=descriptors(p)
    if spec is None:
        return p
    free=k*S(p.lift,.34,2.88)
    x,z,pitch,hinge=(float(f)*free for f in spec[:4])
    tuck=k*spec[-1]
    # Solve from the toe, not the ankle. Directly rotating the paw
    # about the heel traces a visible backward skid on the water.
    fore=complex(*p.pad)
    ankle=complex(*p.wrist)
    angle=p.tilt+pitch
    gain=complex(x,-z)
    pad=fore+11.*(axis(p.tilt)-axis(angle))+gain
    wrist=pad-(fore-ankle)*axis(hinge)
    root=(p.root[0]+5.6*tuck,p.root[1]+1.7*tuck)
    link=(40.,43.,-1.) if p.front else (39.,48.,1.)
    joint=gait.triangle(root,xy(wrist),*link)

    # Send the shadow to the projected mark and compensate for the
    # change of sea level under that mark. The original contact at
    # touchdown is untouched, including the wake and the two splashes.
    travel=gain*r.zoom*axis(r.theta)
    oldx,oldy=p.contact
    cx=oldx+travel.real
    cy=m.rail(cx)
    height=p.lift+(cy-oldy-travel.imag)/r.zoom
    return replace(p,root=root,joint=joint,pad=xy(pad),wrist=xy(wrist),
                   tilt=angle,lift=max(0.,height),contact=(cx,cy))

def draw(m,r):
    frame=m.t*60.
    k=S(frame,6090.35,6095.60)*S(frame,6264.52,6260.11)
    if not k:
        return r
    return replace(r,paws=tuple(cast(m,r,p,k) for p in r.paws))

def install():
    run=stride.sprint
    if getattr(run,'_pounce136',False):
        return

    @wraps(run)
    def sprint(m):
        r,q=run(m)
        return draw(m,r),q

    sprint._pounce136=True
    stride.sprint=sprint
