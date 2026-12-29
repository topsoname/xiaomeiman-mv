"""The two thumbs embrace the frame. Landmarks follow two linked bones
in each hand, projected through the same camera as the line art."""
from paper import *
from acting_curves import Curve
INK=0xff142546
CREAM=0xfffdf2e2
class Bend:
 def __init__(self,root,knuckle,pad,opening,curl=0.,tilt=0.):
  self.root=np.array(root,float)
  self.joint=np.array(knuckle,float)
  self.tip=np.array(pad,float)
  vector=self.joint-self.root
  self.length=np.linalg.norm(vector)
  self.axis=vector/self.length
  self.pad=(self.tip-self.joint)
  self.pad/=np.linalg.norm(self.pad)
  self.upper=self.turn(opening,tilt,self.axis)
  self.lower=self.turn(opening+curl,tilt*1.26,self.pad)
 @staticmethod
 def turn(deg,tilt,axis):
  # Rotate the two endpoints in the plane of the palm and out of it.
  t=radians(deg)
  mat=np.array([[cos(t),-sin(t)],[sin(t),cos(t)]])
  return mat@(np.eye(2)-(1.-cos(radians(tilt)))*np.outer(axis,axis))
 def p(self,x,y):
  initial=np.array([x,y])
  v=initial-self.root
  u=initial-self.joint
  m=self.root+self.upper@v
  b=self.root+self.upper@(self.joint-self.root)+self.lower@u
  f=S(float(np.dot(u,self.axis)),-18.,23.)
  g=S(float(np.dot(v,self.axis)),0.,38.)
  return tuple((1-g)*initial+g*(m*(1-f)+b*f))
 def path(self,ops):
  out=[]
  for row in ops:
   x=[]
   for i in range(0,len(row),2):x+=self.p(row[i],row[i+1])
   out.append(tuple(x))
  return out
def right(a=0.,c=0.,p=0.):return Bend((799,352),(782,415),(779,472),-a,c,p)
def left(a=0.,c=0.,p=0.):return Bend((440,599),(519,593),(576,596),a,c,p)
def over(v):
 # Restore the lock of hair behind the thumb, preserving the flying
 # strand at the temple and the tip of the upper lash.
 v.curve([(756,339),(771,339,791,344,832,344),(832,348,805,375,805,418),
     (801,459,802,495,778,487),(764,478,760.5,453,764.5,427),
     (771,392,787,346,756,339),()],INK)
def above(v,arm):
 over(v)
 rim=arm.path([(751.3,335.79),
     (770.45,339.71,777.55,348.2,774.77,371.),
     (773.,399.,764.,423.,764.,447.),
     (764.,465.,771.,481.,780.,485.),
     (786.,487.3,790.9,484.,791.7,478.),
     (795.8,414.,798.,380.5,838.71,342.2)])
 v.curve(rim+[(835,332),(785,329.1),(751.3,335.79),()],CREAM)
 v.curve(rim,INK,2.46)
def beneath(v):
 # Continue the silhouette from the cheek to the chin underneath the
 # other thumb. Hair, the reflected line in it, then the face.
 v.curve([(434,555),(450,564,469,572,485,559),
     (513,574),(526,573),(557,572),(590,575,592,602,582,608),
     (542,613),(516,612),(471,621),(441,635),(418,642),(428,583),()],INK)
 v.curve([(521.9,564.7),(523.4,574.,521.5,579.,519.,582.5),
      (529.,594.,553.4,610.8,570.3,616.8),(594.,619.),
      (595.,592.),(577.,574.3),(540,566),(521.9,564.7),()],CREAM)
def below(v,arm):
 beneath(v)
 rim=arm.path([(433.82,555.4),(445.,582.,463,582.,501,578.2),
    (537,574.8,569.,575.9,585.,588.7),
    (594,596.2,590.,607.6,575.5,608.),
    (540,608.7,489.,606.6,456.,623.4),
    (438.,634.1,430.,643.12,416.,648.83)])
 v.curve(rim+[(412,633),(415,598),(429,585,433,567,433.82,555.4),()],CREAM)
 v.curve(rim,INK,2.84)

# Pause on the shape, open the frame slightly to look around, then bring
# the corners closer. Times are in song seconds. The tips trail each joint.
high=Curve(52.21,.63,52.405,.74,52.609,.292,52.83,.35,53.193,.912,
           53.27,1.,53.56,.034,53.698,.013,53.871,.406,54.012,.508,
           54.25,.0,54.384,.092,54.583,.082,54.914,.533,55.34,.625)
low=Curve(52.21,.924,52.454,.944,52.754,.257,52.999,.299,53.283,.84,
          53.402,.891,53.602,.085,53.767,.019,53.96,.547,54.089,.501,
          54.218,.04,54.31,.072,54.61,.019,55.021,.351,55.34,.442)
def pose(t):
 a=high(t);b=low(t)
 return right(1.3+10.75*a,1.92+4.16*high(t-.071),7.5+8.6*a),left(2.3+5.48*b,.27-10.64*low(t-.074),7.+18.6*b)
def hands(canvas,t):
 a,b=pose(t)
 paper=Paper(canvas,t)
 above(paper,a)
 below(paper,b)
