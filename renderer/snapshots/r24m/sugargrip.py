"""Grip seen from the index side of the palm.
Opposed thumb and index are solved against the live outline of the cloud.
All dimensions here are projected units on the ink plane.
"""
from cottoncloud import *
from math import acos
from types import SimpleNamespace
from acting_curves import Curve as K
from indicate import keys

def vec2(a,b):return np.array((a,b))
def unit(a):return np.array((cos(radians(a)),sin(radians(a))))
def norm(x):return x/max(1e-9,float(np.linalg.norm(x)))
def perp(u,s=1.):return s*np.array([u[1],-u[0]])
def bend(a,b,l1,l2,l3,tip,side):
 d=b-l3*unit(tip)
 gap=d-a
 r=np.linalg.norm(gap)
 theta=atan2(gap[1],gap[0])
 beta=acos(min(1,max(-1,(l1*l1+r*r-l2*l2)/(2.*r*l1))))
 phi=theta-side*beta
 return np.array([a,a+l1*unit(degrees(phi)),d,b])
def projected(v):
 return (v[:2]-(0.,-202.))/(1.-v[2]/4800.)+(0.,-202.)
def pose(t):
 pre=1.-S(t,.016,.61)
 off=S(t,1.309,1.571)
 squeeze=event(t,.868,.497)
 grip=S(t,.694,1.152)
 k=S(t,.647,1.142)
 # Opposed pads. The index is nearer to the lens and crosses in front.
 p=outline(t)
 a=touch(p,-1,padheight(t,-1),33.,33.+25*squeeze)
 b=touch(p,1,padheight(t,1),43.,28.+15*squeeze)
 a+=(-12*pre-41*off,-37.*pre-12*off)
 b+=(11*pre+40*off,-21.*pre-31*off)
 lean=57.-4.*grip
 roll=radians(-26.)
 n=unit(lean)
 y=np.r_[unit(90.+lean),0.]
 x=np.r_[n*sin(roll),cos(roll)]
 z=np.cross(y,x)
 wrist=np.array((234.+3*grip,-483.,-126.))
 index=projected(wrist+135.*x+402.*y-20*z)
 thumb=projected(wrist+88*x+100*y+119*z)
 I=bend(index,a,197.,120.,79.,79.-33*grip+8.*pre+18.*off,-1)
 T=bend(thumb,b,186.,118.,96.,108.+28.*grip-6.*pre-14.*off,1)
 # Outer knuckles recede. Keep independent delays and a shorter little
 # finger. A curled fingertip travels up towards the hollow in the palm.
 curled=[]
 for j,(u,v,w0,l,m,h) in enumerate(((42.,412.,-38.,211.,127.,79.),
                               (-45.,392.,-30.,195.,115.,75.),
                               (-129.,342.,-12.,163.,91.,61.))):
  q=grip-off*(.72-.14*j)
  d=event(t,.314-.041*j,.616)-event(t,1.222+.061*j,.437)
  r0=49.+5.*j+5*q+6*d-7*pre
  r1=134.+4.*j+13*q+6*d-14*pre
  r2=191.+4.*j+16.*q+11*d-27*pre
  def ray(angle):return cos(radians(angle))*y+sin(radians(angle))*z
  start=wrist+u*x+v*y+w0*z
  path=np.cumsum([start,l*ray(r0),m*ray(r1),h*ray(r2)],axis=0)
  curled.append(np.stack(list(map(projected,path))))
 # Fast approach, brief hold at contact, quick release with a trailing wrist.
 lift=keys(t,((-.26,-1024.,0.),(.026,-642.,1642.),(.267,-227.,1195.),(.528,-14.,346.),
              (.663,0.,0.),(1.324,0.,0.),(1.427,-77.,-1435.),(1.755,-823.,-1671.),(2.07,-1074.,0.)))
 dx=51*pre+80*off*off-6*event(t,.287,.308)
 return SimpleNamespace(i=I,j=T,others=curled,origin=(dx,lift),p=grip,k=squeeze,t=t)

def cubic(a,b,c):return (*a,*b,*c)
def skin(v,pts,c=C,w=7.,closed=True):
 p=shape(*(pts+[()] if closed else pts))
 v.path(p,c)
 if w:v.path(p,N,w)
def line(v,pts,w=4.,c=N):v.curve(pts,c,w)
def shade(v,pts,c=N):v.curve(pts+[()],c)

def pad(chain,side=1):
 # The exterior knuckles are rounded across two short tangent segments.
 # On the soft side the crease falls a little behind the knuckle.
 base,first,second,tip=chain
 u,w,y=map(norm,np.diff(chain,axis=0))
 d=perp(u,side);g=perp(w,side);h=perp(y,side)
 isthumb=side>0
 b1,b2,b3,b4=(71.,53.,41.,37.) if isthumb else (43.,36.,31.,27.6)
 a=base+d*b1
 c1=first+norm(d+g)*b2*(1.+.106*(1.-u@w))
 c2=second+norm(g+h)*b3*(1.+.093*(1.-w@y))
 c3=tip+h*(b4*.82)+y*(b4*.54)
 outside=[tuple(a),cubic(a+u*61-d*7.,c1-u*57.-d*6.,c1-u*19.),
          cubic(c1-u*5.,c1+w*9.,c1+w*23.),
          cubic(c1+w*41.-g*4.,c2-w*37.+g*1.1,c2-w*15.),
          cubic(c2-w*4.3,c2+y*4.,c2+y*12),
          cubic(c2+y*33.-h*3.,tip+h*b4,c3)]
 c4=tip-h*b4+y*(.17*b4)
 c5=second-norm(g+h)*(b3*.846)
 c6=first-norm(d+g)*(b2*.97)
 c7=base-d*b1
 inside=[cubic(c3+y*.63*b4-h*.42*b4,c4+y*1.01*b4,c4),
       cubic(c4-y*19.-h*6.,c5+y*35.-h*6.,c5+y*10.),
       cubic(c5+y*4.,c5-w*6.,c5-w*16.),
       cubic(c5-w*41.-g*3.,c6+w*47.-g*5.,c6+w*16.),
       cubic(c6+w*5.,c6-u*6.,c6-u*12.),
       cubic(c6-u*39.,c7+u*77.+d*9.,c7)]
 return outside+inside
def folded(v,F,i):
 # Only the proximal knuckles face the light. Tips curl out of view.
 P=F.others[i]
 dx=(P[1,0]+172.-i*67)*.34
 dy=(P[1,1]+100.)*.51
 cx=-144.+i*61+dx
 cy=-179.+(4. if i==1 else -2. if i==0 else -13.)+dy
 size=(1.,.946,.815)[i]
 with v.at(cx,cy,size,-10+i*4.+(F.p-.25)*11.+2.5*dx/21):
  offset=[0.,3.,-10.][i]
  l=[(22,-162),(-10,-101,-34,-65,-45,-17),
       (-52,1,-50,16,-36,31),(-26,43,6,64+offset,18,66+offset),
       (39,69+offset,51,57+offset,52,42+offset),
       (54,23+offset,38,7,32,-10)]
  r=[(32,-10),(46,-43,65,-66,76,-108)]
  field=l+r[1:]+[(87,-165),(30,-184)]
  skin(v,field,C,0)
  with v.at():
   v.clipshape(shape(*field,()))
   shade(v,[(23,-137),(-11,-25,-40,19,-1,36),(21,49,46,41,40,1),
       (103,-54),(103,147),(-65,106),(-73,-180)],mix(C,X,.62))
  if i==0:line(v,[(-14,-79),(-28,-49,-36,-46,-45,-17)]+l[2:],6.3)
  else:line(v,[(-45,-17)]+l[2:],6.15)
  line(v,r,6.2)
  shade(v,[(73,-109),(78,-120,80,-128,81,-136),(82,-128,82,-115,79,-107)])
  shade(v,[(5,9),(13,-6,21,-11,34,-14),(30,-11,14,-3,5,9)])
  if i!=1:shade(v,[(-34,17),(-18,32,-15,21,-7,39),(-18,36,-28,30,-34,17)])
def wrist(F):
 I=pad(F.i,-1);T=pad(F.j)
 A=np.array(T[1][-2:])
 d=norm(F.j[1]-F.j[0])
 left=[(372,-988),(210,-619,180,-613,69,-524),(-61,-420,-82,-429,*I[0])]
 right=[(762,-955),(458,-612,389,-605,326,-526),
        (258,-443,*(A-86*d),*A)]
 return left,right,I,T
def fore(v,F):
 left,right,I,T=wrist(F)
 rim=right+T[2:9]
 # A nearly straight inside edge rises into the web of the thumb.
 x0=np.array(T[8][-2:]);x1=np.array(T[-1][-2:])
 d2=norm(F.j[2]-F.j[1]);d1=norm(F.j[1]-F.j[0])
 rim.extend([cubic(x0-64*d2,x1+73*d1,x1)])
 a=np.array(T[-1][-2:])
 d=norm(F.j[1]-F.j[0])
 web=[cubic(a-51*d,a-52*d-vec2(42.,-6.),vec2(40.,-273.)),
      (4,-242,-36,-205,-76,-177),(-136,-215,-157,-246,-161,-283)]
 outside=rim+web+[tuple(I[0]),(-82,-429,-61,-420,69,-524),(180,-613,210,-619,372,-988)]
 skin(v,outside,C,0)
 line(v,rim+web,7.1)
 for i in (2,1,0):folded(v,F,i)
 line(v,left,7.1)
 shade(v,[(252,-538),(204,-507,178,-462),(191,-478,245,-520,252,-538)])
 shade(v,[(103,-347),(129,-374,156,-379,173,-378),
         (145,-373,131,-360,103,-347)])
 y=norm(F.j[3]-F.j[2])
 n=perp(y)
 a=F.j[2]
 shade(v,[tuple(a-21*n),cubic(a-n*17-y*8,a+n*6-y*9,a+n*16),cubic(a+n*8-y*4,a-n*12-y*4,a-21*n)])
def finger(v,f):
 I=pad(f.i,-1)
 end=I[-1][-2:]
 a,b,c,d=f.i
 p=I+[(-55,-322),(-17,-390),(-72,-387)]
 skin(v,p,C,0)
 left=wrist(f)[0]
 line(v,[left[1][-2:],left[2]]+I[1:],7.1)
 q=norm(c-b)
 n=perp(q,-1)
 line(v,[tuple(b+n*24),cubic(b+n*21+q*8,b+n*7+q*5,b+q*13-n*12)],3.7)
 n=perp(norm(d-c),-1)
 line(v,[tuple(c+n*17),(*tuple(c+n*3),*tuple(c-n*11+q*6))],3.6)
 # The distal nail turns away from the viewer.
 y=norm(d-c)
 n=perp(y,-1)
 A=d+17*n
 shade(v,[tuple(A+14.*y),cubic(A-n*14+y*9,A-n*13-y*22,A+n*6-y*34),
       cubic(A-n*19-y*25,A-n*13+y*14,A+y*14)])
