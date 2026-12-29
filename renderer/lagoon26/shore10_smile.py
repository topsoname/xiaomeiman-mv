"""A held breath becomes a closed-eye smile.
The ink is the original end portrait throughout. Small variations in cheek
pressure are applied under the existing skull transform, inside the cheeks
and the two arcs of the mouth. The temple and hairline are free to move."""
from functools import lru_cache
import numpy as np
import endface as face
from stagebody import smooth
from paper import S
from acting_curves import Curve
START,STOP=204.52,214.2

# Pressure before release; let the smile develop over the span of the arms.
AIR=Curve(204.52,0.,204.887,-.094,205.264,-.031,205.917,.236,
          206.395,.362,206.774,.616,207.23,.892,207.569,1.,
          208.244,.793,208.87,.754,209.49,.821,210.138,.921,
          210.832,.785,211.513,.678,212.314,.754,212.934,.87,
          213.479,.814,214.35,.768)
# The arms reach their widest point; a second smile travels inward.
HELD=Curve(204.52,0.,205.313,.0,205.97,.083,206.58,.264,
          207.136,.661,207.533,1.,208.474,.523,209.53,.761,
          210.331,.911,211.946,.683,213.111,.824,214.338,.773)
# An early response to opening, with a longer and quieter resolve.
BEFORE=Curve(204.52,0.,204.867,-.076,205.338,.087,205.96,.398,
          206.31,.74,206.94,1.,207.733,.861,208.88,.708,
          210.142,.865,211.58,.686,212.817,.829,214.384,.77)

def bar(x,a,b,c,d):
 return smooth(x,a,b)*smooth(x,d,c)
def arch(u):
 p=np.maximum(1.-u*u,.0)
 return p*p*(2.-p)

class Relief:
 def __init__(self,x,y):
  # Shallow skull-relative volumes. Keep the crease over the dark lashes
  # on the same surface to avoid flicker between two nearly parallel lines.
  planes=[]
  for side,x0,y0,slope,rx in ((-1,801.,296.,.37,40.),(1,947.,267.,.045,41.)):
   x1=x-x0
   z=y-y0+slope*x1
   u=x1/rx
   m=bar(z,-25.5,-9.8,13.1,34.)*bar(x1,-54.,-34.,32.,52.)
   # Feather just inside each canthus. The loose fringe stays clear.
   if side<0:
    m*=smooth(x-765.-.86*(y-310.),-1.,14.6)*smooth(x-.28*(y-290.),853.,829.)
   else:
    m*=smooth(988.-x+.32*(y-270.),.0,15.)*smooth(x-.38*(y-274.),896.,915.)
   m*=smooth(abs(x1),42.,31.)
   middle=arch(u*.984)
   ux=-1.18*m*u
   uy=-m*(.996+4.23*middle-.394*u*side)
   fade=-.184 if side<0 else -.05
   # Outside corner turns around the crease rather than sliding sideways.
   plane=np.stack((ux-fade*uy,uy+fade*ux,.94*m),axis=-1)
   planes.append(plane)
  # Gentle volume beneath the oblique coral brush marks.
  blush=face.loc(x,y,818.,324.,29.,19.)*bar(x,776.,803.,836.,854.)*bar(y,291.,312.,331.,347.)
  blush+=face.loc(x,y,951.,300.,31.,20.)*bar(x,906.,934.,961.,980.)*bar(y,266.,287.,308.,324.)
  puff=np.stack((blush*np.tanh((x-882.)/53.)*.683,-3.2*blush,2.91*blush),axis=-1)
  planes.append(puff)
  # Preserve the central ink break. Never touch the nose or the underside
  # of the lower jaw, even at the peak.
  q=x-895.1
  u=q/29.43
  u=np.sign(u)*(np.minimum(np.abs(u),.835)+.251*np.tanh(np.maximum(.0,np.abs(u)-.835)/.251))
  start=331.1-11.53*smooth(abs(u),.43,.921)
  m=bar(x,831.,863.,925.,955.)*bar(y+.195*q,start,345.,365.,398.)*smooth(y,397.,377.)
  smile=np.stack((2.41*m*u,m*(1.1-5.22*u*u-.412*u),-1.11*m*(np.hypot(.081,u)-.081)),axis=-1)
  planes.append(smile)
  # Pull the fine ends a little closer as the two corners rise. Their
  # spacing and the stroke are still governed by the painted texture.
  cross=2.12*np.tanh(4.8*u)*np.exp(-2.08*u*u)
  planes.append(np.stack((-m*cross,m*(.996*u+.195*cross),.0*u),axis=-1))
  weights=np.stack(planes,axis=0).astype(np.float64)
  keep=np.max(np.abs(weights),axis=(0,2))>.00015
  self.visible=keep
  self.parts=weights[:,keep,:].reshape(len(planes),-1)
 def move(self,g,p,channel):
  d=(channel@self.parts).reshape(-1,3)
  p[self.visible]+=d@g.head.r.T
  return p
@lru_cache(3)
def region(head):
 return Relief(head.x,head.y)

def signals(t,version):
 curve=(AIR,AIR,AIR,HELD,BEFORE,AIR,AIR,HELD,BEFORE,HELD)[version]
 strength=(0.,.577,1.,1.148,1.066,1.381,1.,1.,1.,.805)[version]
 eyes=1 if version!=5 else 1.084
 # The nearer corner, cheek, far corner and mouth have different lags.
 # The breath itself is already present in the original torso.
 z=strength*S(t,START,204.684)
 a=curve(t+.052)
 b=curve(t+.013)
 c=curve(t-.019)
 d=curve(t-.101)
 return z*np.array([a*eyes,b*eyes,c,d,d if version>=6 else 0.])
def wire(controls):
 previous=face.Head.place
 def rest(self,g):
  p=previous(self,g)
  t=g.t
  v=controls[0]
  if not v or not START<t<STOP:return p
  return region(self).move(g,p,signals(t,v))
 face.Head.place=rest
