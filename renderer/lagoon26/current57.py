"""The ferry and its reflection are printed together at the first turn."""
from paper import *
import crosswake as cw, seafold as sf
pick=2
def day(v,t,brd,x,y,z,theta):
 # Project the real hull and the two rows of lit windows. The keel is the mirror plane;
 # displacement varies with water height, never with a screen-space thumbprint.
 k=lerp((.62 if pick==2 else .826),1.,S(t,191.233,191.639))
 if k<=.001:return
 with v.at():
  if t>=191.395:v.clipshape(cw.waterclip(t))
  ang=radians(theta);sn,cs=sin(ang),cos(ang)
  def xy(x0,y0,d):
   u,v=brd.pt(x0,y0,d)
   return x+z*(cs*u-sn*v),y+z*(cs*v+sn*u)
  for j,(dy,w,h,shift,col) in enumerate(((4.,83.,8.,-4.,0xff11264d),(9.,67.,5.,3.,0xff687dbc),(13.,58.,4.8,6.,R),(17.,52.,5.8,1.,C),(21.,49.,4.,-4.,0xff162f68))):
   A=xy(shift-w,-dy,11.)[0]
   B=xy(shift+w,-dy,11.)[0]
   if B<=A:continue
   n=18
   tube=[]
   for i in range(n+1):
    f=i/n
    u=A+(B-A)*f
    phase=1.24*(u-x)/24.-(t-192.)*6.35+.37*j
    u+=5.*z*sin(phase+.21*j)
    line=sf.surface(u,t)+z*(dy+1.62*cos(phase)+.75*sin(phase*1.79+j))
    tube.append((u,line,h*z*(.73+.27*cos(phase+1.1*j))*sin(pi*f)**.45))
   v.poly([(a,b+c*.5) for a,b,c in tube]+[(a,b-c*.5)for a,b,c in tube[::-1]],col,0.,k*(.37 if j==2 else .42 if j==0 else .24),True)
def install():
 old=cw.echo
 if getattr(old,'_early57',False):return
 def reflection(v,t,brd,x,y,z,theta):
  if pick and 191.219<t<191.639:
   return day(v,t,brd,x,y,z,theta)
  return old(v,t,brd,x,y,z,theta)
 reflection._early57=True
 cw.echo=reflection
