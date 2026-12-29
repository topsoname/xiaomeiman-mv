"""The contour of the last curled fingertip belongs to the silhouetted
palm at every inclination of the grasp."""
from paper import *
import sugargrip as hand
from indicate import turn,xy
def digit(F,i=2):
 P=F.others[i]
 dx=(P[1,0]+172.-i*67)*.34
 dy=(P[1,1]+100.)*.51
 cx=-144.+i*61+dx
 cy=-179.+(4. if i==1 else -2. if i==0 else -13.)+dy
 size=(1.,.946,.815)[i]
 return complex(cx,cy),size*turn(-10+i*4.+(F.p-.25)*11.+2.5*dx/21.)
def folded(v,F,i):
 z,r=digit(F,i)
 theta=degrees(atan2(r.imag,r.real))
 with v.at(*xy(z),abs(r),theta):
  offset=[0.,3.,-10.][i]
  l=[(22,-162),(-10,-101,-34,-65,-45,-17),
       (-52,1,-50,16,-36,31),(-26,43,6,64+offset,18,66+offset),
       (39,69+offset,51,57+offset,52,42+offset),
       (54,23+offset,38,7,32,-10)]
  r=[(32,-10),(46,-43,65,-66,76,-108)]
  # Close entirely inside the palm, including during the squeeze.
  field=l+r[1:]+[(29,-161)]
  hand.skin(v,field,C,0)
  with v.at():
   v.clipshape(shape(*field,()))
   hand.shade(v,[(14,-126),(-26,-23,-47,18,-3,38),
       (14,51,43,48,43,12),(48,28,41,54,26,64),
       (-13,54,-72,28,-52,-11),(-26,-63,5,-115,14,-126)],mix(C,X,.72))
  if i==0:hand.line(v,[(-14,-79),(-28,-49,-36,-46,-45,-17)]+l[2:],6.3)
  else:hand.line(v,[(-45,-17)]+l[2:],6.15)
  hand.line(v,r,6.2)
  hand.shade(v,[(5,9),(13,-6,21,-11,34,-14),(30,-11,14,-3,5,9)])
  if i!=1:hand.shade(v,[(-34,17),(-18,32,-15,21,-7,39),(-18,36,-28,30,-34,17)])
def fore(v,F):
 if not 35.918<=v.t<37.751:return previous(v,F)
 left,right,I,T=hand.wrist(F)
 rim=right+T[2:9]
 x0=np.array(T[8][-2:]);x1=np.array(T[-1][-2:])
 d2=hand.norm(F.j[2]-F.j[1]);d1=hand.norm(F.j[1]-F.j[0])
 rim.append(hand.cubic(x0-64*d2,x1+73*d1,x1))
 # Share a tangent between the last finger and the inside of the palm.
 # This is also the visible edge of the aperture above the cloud.
 p,r=digit(F)
 joint=np.array(xy(p+r*complex(76.,-108.)))
 tangent=hand.norm(np.array(xy(r*complex(11.,-42.))))
 c1=x1-60.*d1;c2=joint+77.*tangent
 web=[hand.cubic(c1,c2,joint)]
 support=[hand.cubic(joint-42.*tangent,hand.vec2(-51.,-163.),hand.vec2(-94.,-168.)),
          (-136,-215,-157,-246,-161,-283)]
 outside=rim+web+support+[tuple(I[0]),(-82,-429,-61,-420,69,-524),(180,-613,210,-619,372,-988)]
 hand.skin(v,outside,C,0)
 hand.line(v,rim+web,7.1)
 for i in (2,1,0):folded(v,F,i)
 hand.line(v,left,7.1)
 hand.shade(v,[(252,-538),(204,-507,178,-462),(191,-478,245,-520,252,-538)])
 centre=(x1+3.*c1+3.*c2+joint)/8.
 with v.at(*(centre+(-12.,-17.))):
  hand.shade(v,[(-29.,7.),(-12.,-6.,4.,-12.,26.,-10.),
    (11.,-9.,-4.,-3.,-29.,7.)])
 y=hand.norm(F.j[3]-F.j[2]);n=hand.perp(y);a=F.j[2]
 hand.shade(v,[tuple(a-21*n),hand.cubic(a-n*17-y*8,a+n*7-y*11,a+n*16),
       hand.cubic(a+n*8-y*4,a-n*15-y*4,a-21*n)])
def install():
 if getattr(hand,'_inset',False):return
 global previous
 previous=hand.fore
 hand.fore=fore
 hand._inset=True
