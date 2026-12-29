"""Black cat crossing, V4. Install after score6_scene and shot-specific patches.

Retain the established runner, its path, planted marks and two long bounds.
Use one support arc across the shoulders and hips. Let the forepaw fold
at the wrist while the rear foot swings through. Production dependencies
are loaded from the existing reel, including the opening black cat's eyes.
"""
from dataclasses import replace
from math import sin, cos, radians, degrees, atan2, pi, hypot
import gait
import score6_cat as old
import score6_wake as wake
import score6_scene as scene
from paper import N, R, S, Paper
import anchorcat28 as pier

def ramp(p,a,b):
 x=max(.0,min(1.,(p-a)/(b-a)))
 return x*x*(3.-2.*x)

def bell(x,a,b,c):
 return ramp(x,a,b)*(1.-ramp(x,b,c))

def envelope(t):
 # Let both hind feet pass the rump before returning to the cut.
 return ramp(t,101.43,101.648)*(1.-ramp(t,104.302,104.372))

def support(m,r,q,k):
 x,y=r.origin
 u=w=0.;height=0.
 for d in (21.,32.,43.,54.,65.,76.,87.):
  b=m.rail(x+d);c=m.rail(x-d)
  height+=b+c
  u+=d*(b-c)
  w+=2.*d*d
 a=degrees(atan2(u,w))
 # The gathered spine lifts a fraction before the hind pads come down.
 arch=k*max(.0,cos((q-.939)*2.*pi))**3
 hy=-4.76*arch;sy=-2.08*arch
 def rise(p,dy):return p[0],p[1]+dy
 paws=tuple(replace(p,root=rise(p.root,sy if p.front else hy))for p in r.paws)
 return replace(r,origin=(x,y+.62*k*(height/14.-y)),theta=r.theta+k*(a-r.theta),turn=r.turn+.392*k*(r.theta-a),
    rear=rise(r.rear,hy),chest=rise(r.chest,sy),tip=rise(r.tip,hy),
    head=rise(r.head,-1.635*arch),tension=r.tension-.57*arch,paws=paws)

def bat(p,r):
 q=p.phase
 # A gentle forelimb release and a later rear set make the gathered
 # footfall legible. The hips keep their old tempo and all planted paw
 # marks remain fixed. The extended flight is unchanged.
 h0=.237 if p.front else .234
 u=max(0.,(q-h0)/(1.-h0))
 sweep=sin(pi*u)
 if p.front:
  x=(19.6-4.6*p.side)*sin(2.*pi*u)**2*sweep**.38+2.38*sweep*sweep
  x+=(8.78+2.49*p.side)*(u/.154)**2*((1.-u)/.846)**11
  a=10.7*bell(q,.213,.308,.454)-3.*bell(q,.586,.783,.971)
  v=max(.0,(q-.205)/.795)
  h=sin(pi*v)**1.57*(1.+.14*sin(2.*pi*v))*39.3
  h+=2.73*bell(q,.306,.377,.467)+3.1*bell(q,.205,.252,.334)+2.2*(1-p.side)*bell(q,.231,.321,.420)
  h+=5.72*bell(q,.594,.775,.978)+2.57*p.side*bell(q,.590,.756,.948)
 else:
  x=-(29.5+10.*p.side+6.7*cos(pi*u))*(4.*u*(1.-u))**2
  x-=7.42*(u/.833)**10*((1.-u)/.167)**2
  x+=(4.43-10.71*p.side)*bell(q,.247,.438,.647)-3.1*p.side*bell(q,.68,.877,.999)
  a=23.2*bell(q,.184,.389,.611)
  v=max(.0,((q if q>.032 else q+1.)-.234)/.798)
  h=max(0.,sin(pi*v))**1.58*(1.-.065*sin(2.*pi*v))*28.93
  h+=2.06*bell(q,.277,.418,.616)
  h+=(1.85-3.25*p.side)*bell(q,.265,.43,.631)+3.35*p.side*bell(q,.674,.858,.978)+3.61*p.side*bell(q,.739,.898,.998)
  h+=3.28*bell(q if q<.5 else q-1.,-.087,-.021,.032)
 # Accompany the shoulder on its high arc, with time for the wrist
 # to take the load instead of snapping down on the last frame.
 h+=r.height*ramp(u,0.,.223)*ramp(1.-u,.0,.228)
 return x,h-p.lift,a

def solve(m,r,s,p,k,correction=None):
 x,z,tilt=bat(p,r)
 x*=k
 if correction is not None:
  x+=correction[0];z+=correction[1]
 c,sn=cos(radians(s.theta)),sin(radians(s.theta))
 wx=p.contact[0]+s.zoom*c*x
 wy=m.rail(wx)
 a=degrees(atan2(m.rail(wx+1.)-m.rail(wx-1.),2.))
 oa=degrees(atan2(m.rail(p.contact[0]+1.)-m.rail(p.contact[0]-1.),2.))
 rot=p.tilt+r.theta-oa+k*tilt
 sole=a-s.theta
 tilt0=rot+sole
 lift=max(.0,p.lift+k*z)
 dx=(wx-s.origin[0])/s.zoom
 dy=(wy-s.origin[1])/s.zoom
 lx=dx*c+dy*sn
 ly=dy*c-dx*sn-lift
 hinge=k*12.8*ramp(rot,0.,5.)
 b=radians(sole);a=radians(tilt0)
 px=lx+hinge*(cos(b)-cos(a))+8.5*sin(a)
 py=ly+hinge*(sin(b)-sin(a))-8.5*cos(a)
 ux=p.wrist[0]-p.pad[0]-.148*x
 uy=p.wrist[1]-p.pad[1]
 length=hypot(ux,uy)
 amount=1.+.46*k*((14.62 if p.front else 24.7)/length-1.)
 wrist=(px+ux*amount,py+uy*amount)
 if correction is None and p.front and not p.planted and lift>.0:
  ex=wrist[0]-p.root[0];ey=wrist[1]-p.root[1]
  L=hypot(ex,ey)
  if L>78.:
   over=L-78.
   tip=(over*over/8. if over<4. else over-2.)*.725
   rate=tip/L
   return solve(m,r,s,p,k,(-ex*rate*k,ey*rate))
 lengths=(40.,43.,-1.) if p.front else (39.,48.,1.)
 joint=gait.triangle(p.root,wrist,*lengths)
 return replace(p,wrist=wrist,pad=(px,py),joint=joint,tilt=tilt0,lift=lift,contact=(wx,wy),planted=p.planted and lift<.001)

def adjust(m,r,q):
 k=envelope(m.t)
 if not k:return r
 s=support(m,r,q,k)
 return replace(s,paws=tuple(solve(m,r,s,p,k) for p in s.paws))

def sprint(m):
 r,q=m.runner()
 return adjust(m,r,q),q

def ground(v,m,r,q):
 d=envelope(v.t)
 if d<=0:return wake.ground(v,m,r,q)
 k=old.presence(v.t)
 for p in r.paws:
  f=k*(1.-S(p.lift,1.-.81*d,25.-5.14*d))
  core=1.-d*S(p.lift,.02,5.89)
  press=bell(p.phase,.004 if p.front else .025,.106,.205 if p.front else .234)
  if f<.02:continue
  x,y=p.contact
  if x<-30. or x>1950.:continue
  a=degrees(atan2(m.rail(x+2.)-m.rail(x-2.),4.))
  with v.at(x,y,1.,a):
   v.oval(2.+3.61*d,3.71-1.43*d,46.8-12.*f-6.33*d,7.31-1.06*d,N,f*(.136+.013*d))
   v.oval(3.8+1.93*d,1.72-.33*d,28.7-(9.01+.64*press)*d,5.7-1.64*d,N,(.293+d*(.048+.053*press))*f*f*core)

def ink(v,r,q):
 t=v.t
 if not (101.43<t<104.372):return old.ink(v,r,q)
 k=old.presence(t)
 focus=Paper(v.c,6.062+1.114*(t-103.72),v.k)
 gaze=1.-old.breath(t,103.011,103.069,103.148)
 gait.draw(v,r,q,N,R,gaze,face=lambda a,b:pier.eye(focus,b,k,pier.lift))
 old.loose(v,r,q,k)

def install():
 f=scene.Stage.cat
 if getattr(f,'_noon13_stride',False):return
 def cat(m,v):
  if envelope(m.t)<=.0:return f(m,v)
  r,q=sprint(m)
  ground(v,m,r,q)
  ink(v,r,q)
 cat._noon13_stride=True
 scene.Stage.cat=cat
