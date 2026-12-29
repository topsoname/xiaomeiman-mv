"""Ink the two-stage shutter using the shoulder, carpus, release and
top plate projected from the Lantern camera. The hands have a shared
ground plane even while the optical axis is being tipped toward us.
"""
from paper import *
from dataclasses import replace
import json,contextlib
import firstroll as roll,peepstage as peep,softstop26 as timing
old=roll.opening
import hashlib
projected=(Path(__file__).resolve().parent/'blender'/'Lantern02-projected.json').read_bytes()
if hashlib.sha256(projected).hexdigest()!='2bd4e8901756c74b0148ff143eb3a8203dbe9ff2ab27261726fa0dd27eb5c6ec':
 raise RuntimeError('The calibration must match the keyed aperture movement.')
data=json.loads(projected)
def xy(p):return p.real,p.imag
def exp2(a,b,t):return complex(lerp(a[0],b[0],t),lerp(a[1],b[1],t))
class Projector:
 def __init__(self,t):
  i=max(0.,min(60*t-data[0]['f'],len(data)-1.))
  f=floor(i)
  a=data[f];b=data[min(f+1,len(data)-1)];u=i-f
  self.top,self.pad,self.crown=[exp2(a[k],b[k],u)for k in ('top','pad','crown')]
  self.arm=[exp2(x,y,u)for x,y in zip(a['arm'],b['arm'])]
  o,x,y,z=[exp2(v,w,u)for v,w in zip(a['axis'],b['axis'])]
  self.o=o;self.x=(x-o)/320;self.y=(y-o)/320;self.z=(z-o)/320
  self.pitch=abs(self.y.imag)
  self.room=S(self.pitch,.0,.096)
 def p(self,x=0.,y=0.,z=0.):return self.o+x*self.x+y*self.y+z*self.z
 @contextlib.contextmanager
 def plane(self,v,x=0.,y=-66.,z=0.):
  a=self.p(x,y,z)
  with v.at():
   v.c.concat(sk.Matrix.MakeAll(self.x.real,-self.z.real,a.real,self.x.imag,-self.z.imag,a.imag,.0,.0,1.))
   yield
def rear(v,t,m):
 z=m.p(0.,80.)
 with m.plane(v,y=80.):
  v.sq(0.,-5.,648.,371.,mix(C,L,.22*m.room),37.)
  v.sq(0.,-5.,648.,371.,N,37.,1.,12.)
 if m.room>.001:
  with m.plane(v,y=8.):
   v.sq(-1.,-33.,648.,314.,C,37.)
   v.sq(-1.,-33.,648.,314.,N,37.,1.,12.)
def paint_front(v,m):
 f=m.room
 with m.plane(v):
  v.sq(0.,0.,648.,381.,C,37.)
  with v.at():
   v.clip(-324.,-190.5,648.,381.,37.)
   v.sq(215.,-136.,111.,66.,N,8.)
   v.sq(214.,-136.,88.,41.,C,2.)
   v.sq(146.,-155.,13.,28.,N,3.)
   v.sq(.0,40.,648.,249.,N)
   v.dot(-255.,-135.,20.,R)
   v.dot(-196.,-134.,12.,N)
   for j in range(4):v.sq(-261.+j*15.,33.,6.,128.,C,2.,.58)
   v.line(-282.,169.,282.,169.,L,2.,f*.5)
   v.dot(-261.,-140.,7.,C,.56*f)
   v.dot(-199.,-137.,3.,L,.77*f)
   with v.at():
    v.clip(170.,-156.,88.,40.)
    v.poly([(166,-102),(193,-162),(216,-162),(188,-102)],L,0.,.79*f,True)
    v.poly([(200,-102),(227,-162),(234,-162),(206,-102)],L,0.,.79*f,True)
  v.sq(0.,0.,648.,381.,N,37.,1.,13.)
def cylinder(v,p,diam,h,a,coat,shell,sw,r=4.):
 x,y=xy(p)
 v.box(x-.5*diam,y-.5*a,diam,h+a,shell,min(r,a*.5))
 v.oval(x,y,diam,a,coat)
 if sw>0:v.oval(x,y,diam,a,C,1.,sw)
def dials(v,m):
 f=m.room
 for x,w in [(-110.,75.),(239.,95.)]:
  q=m.p(x,0.,211.)
  h=q.imag;X=q.real;a=lerp(4.,w*m.pitch,f)
  cylinder(v,q,w,24.,a,mix(N,U,.083*f),N,1.66*f)
  if x<0:
   for j in range(5):v.line(X-28.+j*14.,h+5.+a*.42,X-28.+j*14.,h+16.+a*.42,C,2.)
  else:
   for j in range(6):v.line(X-32.+j*13.,h+5.+a*.42,X-32.+j*13.,h+16.+a*.42,C,1.8,.67*f)
def controls(v,t,m):
 f=m.room
 q=m.p(-223.,-1.,206.)
 cylinder(v,q,85.,20.,max(6.,m.pitch*85.),N,N,2.*f,6.)
 a=max(5.,m.pitch*66.)
 cylinder(v,m.top,65.,max(4.,q.imag-m.top.imag+1.),a,mix(R,P,.18*f),R,1.8*f,7.)
 v.line(q.real-32.,q.imag+1.,q.real-32.,m.top.imag,C,2.,f)
 v.line(q.real+32.,q.imag+1.,q.real+32.,m.top.imag,C,2.,f)
 if f>.0:
  # A crescent along the nearer, lower edge of the release.
  v.curve([(q.real-32.,q.imag+.36),
     (q.real-27.,q.imag+7.8,q.real+24.,q.imag+8.,q.real+32.,q.imag+.36)],C,2.7,f)
def details(v,t,m):
 a=timing.e(t,2.65,2.85,3.18)
 if a:roll.heads(v,*xy(m.crown-104.-139j),74.,R,-126.,a,8.5)
 for i in range(3):
  u=t-3.575-i*.018
  if u<=.0 or u>.392:continue
  k=S(u,.0,.083)*(1.-S(u,.141,.384))
  r=(.5-.5*cos(pi*sat(u/.387)))
  q=m.top-6j
  ang=180.+i*22.-4.
  l=(89.+r*22.);end=l+(24. if i!=1 else 47.)*k
  v.line(*pt(*xy(q),l,ang),*pt(*xy(q),end,ang),R,7.7*k,k)
def bridge(v,m,t):
 # Both pivots belong to the projected rig. Keep the upper arm behind the
 # lower cheek and let the elbow make an arc beneath the whiskers.
 shoulder,b,wrist=m.arm
 x,y=xy(m.pad)
 _,_,_,r,d,h,p,g=timing.travel(t)
 force=p/10.
 foot=y+h-p-.24+1.15*force
 sy=shoulder.imag;sx=shoulder.real
 bx,by=xy(b)
 n=lerp(y,by,.49)
 hi=lerp(n-36.,y-20.,.32)
 lo=lerp(n+31.,y+12.,.52)
 gap=max(0.,sx-x-50.)
 w=sat(gap/66.)
 off=lerp(sx,x+55.,w)
 root=m.crown.real-115.
 py=max(by+43.,y+29.,m.crown.imag+112.)
 enter=sat((root-x-41.)/30.)
 root=lerp(sx+11.,root+4.,enter)
 elbow=lerp(sy+71.,py,enter)
 span=max(root-x-r,3.)
 flick=S(t,3.027,3.26)*(1.-S(t,3.93,4.129))
 path=shape((sx+30.,sy-47.),(bx+22.,by-37.,off+24.,hi-2.,x+r-10.,y-23.5),
     (x+r-30.,y-h-5.,x-r+6.,y-h-8.,x-r+1.,y-6.),
     (x-r-4.,y+18.,x-r*.72,foot-1.,x-r*.41,foot),
     (x-r*.18,foot+1.92,x+r*.21,foot+1.76,x+r*.39,foot),
     (x+r*.67,foot-.83,x+r*.8,foot-6.,x+r*.89,y+16.),
     (x+r*.95,y+12.,x+r*.99,y+11.,x+r*1.12,y+14.5),
     (x+r+span*.48,y+13.+.22*(py-y),root-5.,elbow-21.,root,elbow),
     (root+3.,elbow+15.,sx+70.,sy+43.,sx+30.,sy-47.),())
 return path,(x,r,foot,force)
def chest(m):
 # The foreleg and the chest share this silhouette. Draw the dial in
 # front of the chest and behind the pad where they overlap.
 x,y=xy(m.crown)
 return shape((x-64.,y+34.),(x-122.,y+78.,x-117.,y+132.,x-120.,y+224.),
           (x+120.,y+224.),(x+124.,y+158.,x+101.,y+69.,x+79.,y+32.),())
def lead(v,t,m):
 b=peep.dawn(t-roll.ZERO)
 # Little lift in the whisker roots when she bears down. Only the left
 # side comes close to the projecting elbow.
 lean=S(t,3.079,3.359)*(1.-S(t,3.819,4.064))
 b=replace(b,pose=replace(b.pose,lean=13.7*lean,wind=.23+.5*lean))
 c=m.crown-.917*b.center
 body=chest(m)
 reaching=2.93<t<4.25
 if reaching:
  pad,(x,r,foot,force)=bridge(v,m,t)
  part=sk.Op(body,pad,sk.PathOp.kUnion_PathOp)
 else:part=body
 with v.at():
  v.clip(-500.,-800.,994.,m.p(0.,79.,191.).imag+795.)
  v.path(part,peep.FUR)
  with v.at():
   v.clipshape(part)
   v.oval(m.crown.real+10.,m.crown.imag+56.,274.,135.,X,.84)
  v.path(part,peep.INK,6.14)
  if reaching:
   mark=S(t,3.059,3.151)*(1.-S(t,3.983,4.092))
   for i in (-1,1):
    u=x+r*.29*i
    v.curve([(u,foot+.5),(u-i*.68,foot-2.,u+i*.44,foot-8.5,u+i*.82,foot-11.+2.3*force)],peep.INK,3.25,mark)
 with v.at():
  v.clip(-500.,-800.,994.,m.p(0.,79.,191.).imag+795.)
  with v.at(*xy(c),.917):b.face(v)
 if t>2.151:
  lip=lerp(-206.-20.*S(t,2.151,2.347),-301.,S(t,2.33,2.587))
  with v.at():
   v.clip(-500.,lip,990.,104.-lip)
   dials(v,m)
def beams(v,t,m):
 for s in (-1,1):
  f=S(t,1.826,2.84);l=286.+380.*f
  v.line(s*355.,m.o.imag,s*l,m.o.imag,N,2.95,f)
  v.dot(s*l,m.o.imag,9.1*f,R)
def brass(v,t,m):
 rear(v,t,m)
 paint_front(v,m)
 controls(v,t,m)
def machine(v,t,u,z,r):
 m=Projector(t)
 beams(v,t,m)
 a=S(t,2.216,2.419)
 if a<1.:
  with v.at(0.,-16.):roll.case(v,t,u)
 if a>0.:
  if a<1.:v.c.saveLayerAlpha(None,round(a*255))
  brass(v,t,m)
  if a<1.:v.end()
 if 2.095<t<4.305:
  lead(v,t,m)
  details(v,t,m)
 else:dials(v,m)
 with m.plane(v,y=-138.,z=-16.):
  roll.optic(v,t,u,z,r)
def opening(v,design=0):
 t=v.t
 if t<2.103:return old(v,design)
 u=t-roll.ZERO
 z,mid,theta=roll.stage(t,design)
 v.all(C)
 r=roll.sign(v,t)if t<2.236 else .0
 with v.at(960.,mid,z,theta):machine(v,t,u,z,r)
def install():
 import a_morning
 roll.opening=opening
 a_morning.first_light=opening
