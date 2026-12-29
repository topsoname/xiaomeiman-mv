"""The same quay visitor on a moving crest. World marks are independent of zoom."""
from paper import *
import gait
from dataclasses import replace
from breezy import breath
from seawalk26 import loose,reply

def presence(t):
 return S(t,101.388,101.56)*(1.-S(t,103.929,104.388))

def follow(t):
 # Look past the next rise, then anticipate the red flower on the open vowel.
 return (.403*breath(t,101.574,101.808,102.04)
     +.691*breath(t,102.245,102.663,103.054)
     +1.08*breath(t,103.12,103.607,104.038))

def speed(u):
 return (u-1.429)/.412+.445

def volume(t):
 return .63+(.056+.071*S(t,102.009,102.645))*presence(t)

def retarget(r,p,root,rail):
 # A changing size would slide the feet by up to 9 design units.
 # Transfer each sole back to its own mark in the filmed world and
 # solve the upper and lower leg again in the moving tangent plane.
 dx=(.63-r.zoom)*(79. if p.front else -68.)
 x,y=p.contact
 dy=rail(x+dx)-y
 a=radians(r.theta)
 sn,cs=sin(a),cos(a)
 u=(dx*cs+dy*sn)/r.zoom
 w=(dy*cs-dx*sn)/r.zoom
 slope=lambda x:degrees(atan2(rail(x+1.)-rail(x-1.),2.))
 shift=slope(x+dx)-slope(x)
 rot=p.tilt+shift
 pad=p.pad[0]+u+8.5*(sin(radians(rot))-sin(radians(p.tilt))),p.pad[1]+w-8.5*(cos(radians(rot))-cos(radians(p.tilt)))
 wx,wy=p.wrist
 wrist=wx+u,wy+w
 delta=r.chest if p.front else r.rear
 anchor=tuple(base+b-h for base,b,h in zip(p.root,root,delta))
 joint=gait.triangle(anchor,wrist,*((40.,43.,-1.) if p.front else (39.,48.,1.)))
 return replace(p,root=anchor,joint=joint,wrist=wrist,pad=pad,contact=(x+dx,y+dy),tilt=rot)

def sprint(m):
 t=m.t;u=m.u;k=presence(t)
 if k<.00001:return gait.score_pose(u,m.rail)
 x=-168.+735.*u
 z=volume(t)
 q=speed(u)
 watch=follow(t)
 # Two longer bounds. The shoulder goes up a moment before the pelvis.
 spring=(exp(-((q-.445)/.34)**2)+exp(-((q-2.445)/.34)**2))
 lift=(18.+6.41*k)*spring
 ang=degrees(atan2(m.rail(x+1.)-m.rail(x-1.),2.))
 r=gait.pose(x,m.rail(x),z,q,735.*.412/z,True,m.rail,ang,lift,watch)
 rear=breath(q%1.,.0,.108,.263)
 front=breath(q%1.,.617,.808,.964)
 tuck=cos(tau*(q-.438))
 pelvis=(r.rear[0]-2.54*k*tuck,r.rear[1]+k*(5.71*rear-2.71*front))
 chest=(r.chest[0]+3.87*k*tuck,r.chest[1]+k*(4.81*front+1.8*rear))
 head=(r.head[0]+k*(3.8*tuck+1.4*watch),r.head[1]+k*(2.92*front-2.3*watch-2.78*spring))
 paws=tuple(retarget(r,p,chest if p.front else pelvis,m.rail)for p in r.paws)
 tip=pelvis[0]-24.,pelvis[1]-12.-1.56*front*k
 return replace(r,rear=pelvis,chest=chest,head=head,tip=tip,paws=paws,
     turn=r.turn-k*(.392*ang+3.62*watch+2.77*spring)),q

def ink(v,r,q):
 t=v.t;k=presence(t)
 if k<.00001:return gait.draw(v,r,q)
 # One quick blink as the head dips after the accented bound.
 shut=breath(t,103.011,103.069,103.148)
 gaze=1.-shut
 # The ear turns first. Reuse the quayside listen with the light in
 # the eye coinciding with the last suspended pose above the ground.
 focus=Paper(v.c,6.062+1.114*(t-103.72),v.k)
 gait.draw(v,r,q,N,R,gaze,face=lambda a,b:reply(focus,b,k))
 loose(v,r,q,k)
