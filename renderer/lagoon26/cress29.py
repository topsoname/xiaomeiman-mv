"""A held breath in the open hands of the last drawing.
The animated hand keeps the original MCPs, lengths, handoff and wrist target.
A soft half arc separates the index as the wrist rotates into the sun.
"""
import nautical as coat,whitesail as sail
from suncurve import camera,arc,unit
from paper import S,sat,event,lerp,sk,pm
from handlight import xy,direction,INK,pairwise,smooth4
from paper import shape
from dataclasses import dataclass,replace
from scipy.ndimage import gaussian_filter1d
from math import sqrt,atan2,pi,exp,sin,cos
import numpy as np
@dataclass(frozen=True)
class Gesture:
 # a small amount of anticipatory separation on the turn
 lift:float=7.54
 tip:float=4.38
 index:float=.41
 group:float=1.34
 swing:float=1.5
 ip:float=1.66
 thumb:float=3.3
 fan:float=.96
 air:float=1.
 release:float=.558
 settle:float=.764
 openonly:float=.0
 rise:float=.0
 tone:float=.0
 arch:float=.0
 turn:float=.0
 bend:float=.0
 elbow:float=15.9
 point:float=.47
 shade:float=.0
 stroke:float=.0
def call(t,s,d):
 lead=t+.025*s
 follow=lead-d
 return (S(follow,206.018,206.589),event(follow,206.076,.912),
         event(follow,206.584,1.073),
         event(follow,207.361,1.622)+.747*event(follow,209.903,1.945),
         event(follow,209.064,.945)+.628*event(follow,212.873,.936))
def splay(a,c,j):
 t=a.g.t
 u,r,fall,settle,rise=call(t,a.s,.04*j)
 # Start with an outline, open, and let the fingertips fall separately.
 h=(u+.144*r+.138*fall-c.release*.497*settle+.174*rise)
 if j==0:
  return (1.,.13,-1.6),(-.61,.12,1.17),c.thumb*(u*.843+.547*r-.25*settle+.148*rise)
 if j==1:
  hold=S(t+.071*a.s,207.208,208.115)
  # Ease the hand as the breath leaves the chest. No periodic finger wave.
  h*=1.-hold*c.openonly
  h+=c.rise*u*(.75*settle+.283*hold-.43*fall-.29*rise)
  w=c.lift*h
  ip=c.tip*(r*.967+fall*.651+settle*c.settle+u*c.arch)
  return np.array((1.04,.92,.323))*w+np.array((.41,-.58,-.67))*ip, np.array((-.88,.54,1.3))*ip+np.array((.184,-.737,.014))*c.index*w+np.array((-.6,.27,.93))*c.bend*u,1.
 if j==2:
  return np.array((-.19,-.51,-.12)),np.array((-.57,-1.,.7)),c.group*(.62*u+r-.764*settle)
 if j==3:
  return np.array((.23,.36,.2)),np.array((-.923,-.4,.88)),c.swing*(.72*u+.44*fall-.698*settle)
 return np.array((-.173,-.232,-.18)),np.array((-.55,.718,1.05)),c.ip*(u-.47*r+.922*settle+.571*rise)
def pose(a,bones,p):
 new=bones.copy()
 W=np.stack([a.long,a.rad,a.palm])*a.mirror[None,:]
 for j,chain in enumerate(bones):
  az,el,w=splay(a,p,j)
  if abs(w)<1.e-6:continue
  d=np.diff(chain,axis=0)
  q=d@W.T
  azimuth=np.arctan2(q[:,1],q[:,0])+np.deg2rad(np.asarray(az)*w)
  alt=np.arctan2(q[:,2],np.hypot(q[:,0],q[:,1]))+np.deg2rad(np.asarray(el)*w)
  d1=np.stack((np.cos(alt)*np.cos(azimuth),np.cos(alt)*np.sin(azimuth),np.sin(alt)),axis=1)@W
  d1*=np.linalg.norm(d,axis=1,keepdims=True)
  new[j,1:]=chain[:1]+np.cumsum(d1,axis=0)
 return new
def crease(a,curve,p):
 # The existing ink is an arc-length sampled contour. Blend the adjoining
 # muscle silhouettes only at the elbow. Keep the point of the ulna.
 gain=S(a.g.t,206.326,206.881)
 if gain<=0. or p.elbow<1.:return curve
 if curve.countPoints()+1!=curve.countVerbs() or not curve.isLastContourClosed():return curve
 pts=curve.getPoints(curve.countPoints())
 z=np.array([complex(i.x(),i.y()) for i in pts])
 e=camera(a.elbow)
 seg=z-e
 u=camera(a.wrist)-camera(a.root)
 u/=abs(u)
 d=seg/(u*1j*a.s)
 r=abs(seg)
 m=np.clip((98.-r)/46.,0.,1.)
 m*=m*(3.-2.*m)
 broad=gaussian_filter1d(z,p.elbow/2.873,mode='wrap',truncate=2.855)
 # Blend less on the underside than at the crook of the elbow.
 h=np.clip((d.real+17.)/35.,0.,1.)
 f=(seg/direction(camera(a.wrist)-e)).real
 # Join the unsmoothed forearm where it comes back into the top layer.
 cut=np.clip((44.-f)/24.,0.,1.)
 m*=cut*cut*(3.-2.*cut)
 keep=gain*m*(1.+(p.point-1.)*h)
 v=z+(broad-z)*keep
 return sk.Path().addPoly([sk.Point(s.real,s.imag) for s in v],True)
class DryPen:
 """Paint the upper contour of the index only once. The inside of the 
 thumb-index web used to carry a short unconnected repeat of this line."""
 def __init__(self,v,strength):self.v=v;self.weight=1.-strength
 def __getattr__(self,key):return getattr(self.v,key)
 def curve(self,q,c,sw=0,a=1.):
  if c!=INK:return self.v.curve(q,c,sw,a)
  if sw and len(q)==9:
   self.v.curve(q[:-2],c,sw,a)
   q=[q[-3][-2:],*q[-2:]]
  self.v.curve(q,c,sw,self.weight*a)
class Cuff:
 """Protect the navy contour under the edge of the cuff."""
 def __init__(self,v,line):self.v=v;self.line=line
 def __getattr__(self,k):return getattr(self.v,k)
 def path(self,p,c,sw=0,a=1.):
  if c!=0xffffd9bf:return self.v.path(p,c,sw,a)
  ink=sk.Path()
  pm(INK,1.,3.052).getFillPath(self.line,ink)
  with self.v.at():
   self.v.clipshape(ink,True)
   self.v.path(p,c,sw,a)
def facet(f,depth):
 # A taper, carried around the distal pad by its actual local tangent.
 r=f.r[-1]
 ax,n=f.axis[-1],f.side[-1]
 y=f.high
 h=f.side
 base=lerp(y[0],y[1],.286)
 x=[base,y[1]-h[1]*.503*depth,y[2]-h[2]*depth*.95,y[3]-h[3]*depth]
 rail=[base,y[1]+h[1]*.38,y[2]+h[2]*.38,y[3]+h[3]*.38]
 return shape(xy(base),*smooth4(*rail),*f.edgetip[:1],
        pairwise(f.tip+r*n*.341,x[-1]+ax*.568*r,x[-1]),
        *smooth4(*x[::-1]),())
def tone(d,v,setting):
 arm=d.a
 t=arm.g.t
 w=setting.shade*S(t,206.496,207.062)
 if w<=0.:return
 full=sk.Path(d.full)
 # One flat reflection of the sun, strongest only on the turning edge.
 sign=arm.s
 full.offset(-2.39*sign,-7.42)
 layer=sk.Paint(pm(0xffffcfb4,w))
 layer.setBlendMode(sk.BlendMode.kMultiply)
 with v.at():
  v.clipshape(full,True)
  if setting.tone:
   for f in d.d[1:4]:v.clipshape(f.path,True)
  v.c.drawPath(d.full,layer)
 if setting.tone:
  for j in (1,2,3):
   f=d.d[j]
   with v.at():
    v.clipshape(f.path)
    for nxt in d.d[j+1:]:v.clipshape(nxt.path,True)
    v.c.drawPath(facet(f,setting.tone),layer)
def setup(p):
 global setting
 setting=p
 if getattr(coat,'_cress',False):return
 coat._cress=True
 class Arm(coat.Arm):
  def fingers(self):
   b=super().fingers()
   return b if self.g.t<=206.018-.025 else pose(self,b,setting)
 class Drawing(sail.Eased):
  def __init__(self,a):
   super().__init__(a)
   if a.g.t>206.326:
    self.full=crease(a,self.full,setting)
    wet=setting.stroke*S(a.t,206.432,206.718)
    if wet:
     head=self.d[1];draw=head.line
     head.line=lambda v:draw(DryPen(v,wet))
  def ink(self,v):
   super().ink(v)
   tone(self,v,setting)
 class Tunic(coat.Sleeve):
  def under(self,v):
   super().under(Cuff(v,self.limb.full) if setting.tone else v)
 coat.Arm=Arm
 coat.Sleeve=Tunic
 sail.Eased=Drawing
def install():setup(Gesture())
