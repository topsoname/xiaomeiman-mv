"""Waiting to cross. The four cat shoes decelerate independently.
Length coordinates in the plane of the sea wall. Film time is in seconds.
"""
from dataclasses import replace
from paper import *
import gait
PACE=201.
SPEED=404.
BRAKE=24.852
DECEL=.338
PAUSE=BRAKE+DECEL
REST=.374
ENDS=(-86.,97.,-54.,57.)
def q(t):return (t-BRAKE)*SPEED/PACE+REST-DECEL*SPEED*.5/PACE
def drive(t):
 k=sat((t-BRAKE)/DECEL)
 x=SPEED*(min(0.,t-BRAKE)+DECEL*(k-k**3+.5*k**4-.5))
 # Squeeze and release precede the long, still look up.
 x+=2.67*event(t,BRAKE+.123,.457)
 return x
def stance(t,foot):
 phase=q(t)
 h=(foot//2)*.5+(foot%2)*.251
 dt=BRAKE+(h-(REST-DECEL*SPEED*.5/PACE))*PACE/SPEED
 last=dt
 # A paw that lands before the torso has slowed must also reach the
 # penultimate print; shorten the last stride from its actual take-off.
 u=(t-last)*SPEED/PACE
 return last,u,u>=0.
def rig(t,g=.0):
 phase=q(t)
 x=drive(t)
 time=(x/PACE+REST)
 lifts=S(t,25.157,25.525)+.037*event(t,25.412,.291)
 squash=event(t,24.994,.364)
 # Slightly displaced speed. Distant pair begins its last swing earlier.
 fixed=gait.pose(x,g,1.,time,PACE,look=.25-.26*squash+1.68*lifts)
 out=[]
 for i,src in enumerate(fixed.paws):
  when,u,stop=stance(t,i)
  raw=sat(1.+u/.388)
  left=(79. if src.front else -68.)
  last_old=(q(when)-1.-REST)*PACE+left+.306*PACE
  ph=(phase-(i//2)*.5-(i%2)*.251)%1.
  # The foundation speed is q; only the body is allowed to overshoot.
  px,air,planted,ang,off=gait.foot(ph,src.front,False,PACE)
  wx=(phase-REST)*PACE+left+px
  if stop:
   wx=ENDS[i];planted=True;off=air=ang=.0
  elif raw>0.:
   omega=sc(raw)
   wx=lerp(last_old,ENDS[i],omega)
   air*=.56+.44*min(1.,abs(ENDS[i]-last_old)/PACE)
  dx=wx-x
  c=cos(radians(ang));s=sin(radians(ang))
  pad=(dx+8.5*s,-air-8.5*c)
  rx,ry=fixed.chest if src.front else fixed.rear
  if src.front:
   a=rx,ry+2.2
   wrist=pad[0]-6.-6.*sin(tau*off)-(dx-left)*.13,pad[1]-14.+6.*sin(pi*off)
   joint=gait.triangle(a,wrist,40.,43.,-1.)
  else:
   a=rx+4.2,ry
   wrist=pad[0]-11.-10.*sin(pi*off)-(dx-left)*.18,pad[1]-20.+3.*sin(pi*off)
   joint=gait.triangle(a,wrist,39.,48.,1.)
  out.append(replace(src,pad=pad,wrist=wrist,root=a,joint=joint,tilt=ang,planted=planted,lift=air,contact=(wx,g)))
 hx,hy=fixed.head
 # Neck and shoulder settle after the palms. Keep all soles anchored.
 he=(hx+1.51*squash-7.2*lifts,hy+4.84*squash-2.33*lifts)
 fixed=replace(fixed,paws=tuple(out),head=he,turn=fixed.turn-6.11*lifts)
 return fixed,time+.143*S(t,25.03,25.93)
def performance(p,t):
 r,ph=rig(t)
 with p.at(.0,.0,-1.,.0,1.):
  p.depth=-1.3
  p.oval(r.origin[0]+6.,2.6,262.,13.6,D,.31)
  for j,foot in enumerate(r.paws):
   h=S(foot.lift,25.,.0)
   p.oval(foot.contact[0]+5.,1.4,51.-4.*h,9.3,D,.16+.38*h)
  p.depth=.0
  gait.draw(p,r,ph,N,R,1.)
 return r
