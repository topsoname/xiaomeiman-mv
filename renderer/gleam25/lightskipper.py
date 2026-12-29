"""Crossover ferry built on the folded hull from the last two photographs.
Move foam in coordinates attached to the water surface, then expose the lights."""
from paper import *
from lampboat import Board
from relay import ray,pool,wavelet
from math import pi
PALM=0xffffd475
ATLANTIC=0xff10224a
FOAM=0xffc9e6ff
def swell(x,u):
 return 1.583*sin(.035*x+4.4*u)+1.34*cos(.055*x+5.1*u)
def mirror(v,x,u,wide,color,level,depth,height,phase):
 count=26 if wide>48. else 12
 strokes=[]
 for i in range(count+1):
  f=i/count
  p=x+wide*(2.*f-1.)
  a=phase+f*10.88+u*5.83
  r=height*sin(pi*f)**.61*(.403+.59*(.5+.5*cos(.931*a)))
  px=p+2.4*sin(a+.57)
  plane=swell(px,u)
  y=plane+depth+1.68*cos(a)
  strokes.append((px,y,r))
 v.poly([(a,b-c)for a,b,c in strokes]+[(a,b+c)for a,b,c in strokes[::-1]],color,0.,level,True)
def trailing(v,u):
 for i in range(3):
  p=[]
  for j in range(29):
   f=j/28.
   k=f**.781
   x=-58.-(161.-19.*i)*k
   a=(4.+i*.54)*u-f*9.+2.63*i
   y=swell(x,u)+1.35+(-1.+i)*k*(5.6+6.7*k)+2.58*sin(a)*k
   w=(1.43+2.82*sin(a+.31)**2)*sin(pi*f)**.76
   p.append((x,y,w))
  v.poly([(a,b-c)for a,b,c in p]+[(a,b+c)for a,b,c in p[::-1]],FOAM if i%2==0 else C,0.,.74 if i!=1 else .884,True)
 for j in range(12):
  f=(u*(.646+.153*cos(j*7.31))+j*.543)%1.
  k=sin(pi*f)
  x=-63.-147.*f
  y=(12.8*f+1.366)*sin(3.854*j)+swell(x,u)+sin(6.*f+j)*4.33
  wavelet(v,x,y,9.*k+2.9,4.+k,C if j%3==0 else L,.678*k)
def draw(v,u,day=False):
 # Slight starboard yaw as the boat follows the coast. Resolve the displaced
 # waterline and the two levels of cabin windows with the board's own projection.
 t=192.291+u
 roll=2.48*cos(4.72*u+.163)-.814*sin(1.782*u)
 yaw=21.-17.4*S(u,.0,3.4)
 b=Board(191.38+.45*u if day else t,yaw,7.21+.775*cos(3.1*u))
 sn,cs=sin(radians(roll)),cos(radians(roll))
 def pos(x0,y0,d):
  x,y=b.pt(x0,y0,d)
  return cs*x-sn*y,cs*y+sn*x+1.26
 for j,(x,y,w,h,col,l) in enumerate(((-4.,6.,87.,6.7,ATLANTIC,.735),(-2.,9.,74.,5.3,FOAM,.47),
       (-2.,13.,70.,3.66,R,.58),(2.,17.,69.,4.9,FOAM,.48),(4.,22.,54.,3.86,L,.427))):
  mirror(v,x,u,w,col,l,y,h,j*.76)
 if not day:
  for row,n,x,y,z in ((0,8,-58.5,-44.,18.),(1,4,-16.2,-66.,14.)):
   for j in range(n):
    alpha=S(t,192.543+.061*(n-j)-.026*row,192.682+.061*(n-j)-.026*row)
    if alpha<=.001:continue
    xx,yy=pos(x+(15.1 if not row else 15.5)*j,y,z)
    dy=-.605*yy
    pool(v,xx,dy,19.,16.,PALM,.206*alpha)
    for i in range(3):
     k=1.71*j+i*2.493+u*(4.116+.15*i)
     a=xx+(2.+1.2*i)*sin(k)
     w=9.4+3.8*cos(k+.114)
     z0=(.72+.255*sin(k))*(.91-i*.218)
     wavelet(v,a,dy+4.93*i+1.7*cos(k)+swell(a,u),w,5.2,PALM,alpha*z0)
 trailing(v,u)
 line=[(x,swell(x,u)) for x in range(-118,123,5)]
 with v.at():
  v.clipshape(polygon([(-118.,-161.),*line,(122.,-161.)]))
  with v.at(0.,1.26,1.,roll):b.draw(v)
 bottom=[(x,y)for x,y in line if -64.<x<65.]
 v.poly(bottom,ATLANTIC,3.19)
 x,y=pos(24.,-123.,0.)
 k=event(u,.178,.834)
 if not day:
  pool(v,x,y,17.,17.,P,(.33+.211*k)*S(u,.16,.31))
  ray(v,x,y,12.92*k,k,-8.)
 # The bow meets the tide. Its foam rolls aft before leaving the surface.
 bow=73.3*cos(radians(yaw))
 with v.at(bow,swell(bow,u)):
  height=5.4+2.52*sin(5.34*u)
  v.curve([(-54.,1.),(-24.,-1.,-12.,1.,-6.,-1.3),(2.,-2.,6.,-height,11.,-height*.68),
          (18.,-height*.54,11.,1.5,5.3,2.13),(-3.,4.2,-17.,1.,-54.,1.),()],C,a=.94)
  for j in range(3):
   f=(1.311*u+j*.341)%1.
   v.dot(5.+12.*f,-4.-4.*f*(1.-f)*(6.37+j*3.54),2.13+j*.21,C,sin(pi*f)**1.3)
def liner(v,q,drawflat):
 draw(v,q.u)
