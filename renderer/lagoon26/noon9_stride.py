"""A flat, level walking rig with a clear pass between ipsilateral paws.
Pure geometry, independent of the shot and of its wall-clock time.
"""
from dataclasses import replace
from math import sin,cos,radians,pi,tau
from paper import sc,sat
import gait as g

# Fraction of one full stride. The contact centres stay on their marks.
SWING=.023

def _recovery(p,x,y,z,stride):
 # The hind arc now extends beyond the phase wrap. Use an unwrapped
 # phase so neither the planted position nor its velocity will pop.
 q=p.phase
 if not p.front and q<SWING:q+=1.
 first=.612-(SWING if p.front else .0)
 if q<=first:return p
 u=sat((q-first)/(.388+SWING))
 shift=stride*(.306-q+sc(u))
 _,lift,plant,tilt,_=g.foot(.612+.388*u,p.front,False,stride)
 dx=(79. if p.front else -68.)+shift
 a=radians(tilt)
 cx=dx+8.5*sin(a);cy=-lift-8.5*cos(a)
 if p.front:
  wrist=(cx-6.-6.*sin(u*tau)-shift*.13,cy-14.+6.*sin(pi*u))
  joint=g.triangle(p.root,wrist,40.,43.,-1)
 else:
  wrist=(cx-11.-10.*sin(pi*u)-shift*.18,cy-20.+3.*sin(pi*u))
  joint=g.triangle(p.root,wrist,39.,48.,1)
 return replace(p,joint=joint,wrist=wrist,pad=(cx,cy),tilt=tilt,planted=plant,lift=lift,contact=(x+dx*z,y))

def clearance(rig,stride=232.):
 """Apply once to the result of gait.pose on a horizontal walk.
 Use this same result for the contact shadow and the actor.
 """
 if rig.gait or rig.theta:return rig
 return replace(rig,paws=tuple(_recovery(p,*rig.origin,rig.zoom,stride) for p in rig.paws))
