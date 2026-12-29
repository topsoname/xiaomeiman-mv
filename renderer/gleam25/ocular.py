"""Repeat the morning reflection on the cornea. Both views share the sun's azimuth,
so the trail follows the waterline instead of sliding across a moving eye."""
from paper import *
from relay import pool,tint
import afterglow, rested
level=2

def shallow(v,b,dawn):
 t=b.t
 if not level:return
 if dawn:
  strength=S(t,155.102,155.336)*(1.-S(t,155.567,155.712))
  phase=t-155.01
 else:
  strength=S(t,.73,1.05)*(1.-S(t,2.029,2.214))
  phase=t-.77
 if strength<=.001:return
 k=strength*(.58 if level==1 else 1. if level==2 else 1.46)
 x,y,r=b.sun()
 hx,hy=b.point(x,0.)
 sx,sy=b.point(x,y)
 tilt=b.azimuth(x,0.)
 with v.at(hx,hy,1.,tilt):
  pool(v,0.,-10.,127.,85.,0xffff9842,.32*k)
  pool(v,.0,-1.65,84.,13.,0xffffc05f,.605*k)
  pool(v,.0,.0,46.,3.11,C,.87*k)
 # The light on the sea is behind the hull. Compress into a bright spine along the swell.
 with v.at():
  v.clipshape(polygon([*b.contour(0.,-305.,305.,119),(300.,300.),(-300.,300.)]))
  with v.at(hx,hy,1.,tilt):
   pool(v,0.,8.,64.,133.,0xffffbd66,.284*k)
   pool(v,0.,22.,33.,114.,P,.164*k)
  for i in range(9):
   a=2.*phase+i*1.73
   m=cos(a*1.714+1.16)
   left=x+(23.-i*.86)*sin(a)
   up=4.+i*11.84+1.584*cos(3.387*phase+i*.91)
   w=14.8-1.083*i+cos(3.*phase+.635*i)*3.826
   v.poly(b.contour(up,left-w,left+w,13),P,3.4-1.45*i/9.,k*(.68+.27*m))
 # Cool edge reflection on the shaded side of the lens.
 with v.at():
  v.disc(.0,.0,201.3)
  pool(v,-166.,24.,73.,151.,0xff6fc5ff,.217*k)
  pool(v,177.,-71.,54.,141.,0xffb3e1ff,.147*k)
  g=sk.Paint(pm(WH))
  g.setShader(sk.GradientShader.MakeRadial((.0,.0),202.,[tint(U,.0),tint(U,.014*k),tint(0xff86ceff,.11*k),tint(U,.038*k)],[.0,.775,.96,1.]))
  v.c.drawCircle(0.,0.,202.,g)

def fleck(v,b,dawn):
 if not level:return
 t=b.t
 if dawn:
  sx,sy=b.point(119.,-149.)
  z=S(t,155.148,155.31)
  h=event(t,155.353,.447)
  r=z*(32.+10.*h);angle=7.+31.*(1.-z);stretch=1.18
  s=S(t,155.174,155.311)*(1.-S(t,155.55,155.712))
 else:
  sx,sy,r=b.glints()[2]
  h=event(t,1.507,.567)
  angle=t*8.-10.;stretch=1.
  s=S(t,.823,1.129)*(1.-S(t,2.013,2.206))
 if s<.001 or r<.93:return
 k=s*(.608 if level==1 else 1. if level==2 else 1.41)
 pool(v,sx,sy,1.89*r,1.72*r,P,k*(.156+.191*h))
 v.star(sx,sy,r*(1.067+.09*h),P,.79*k,angle,stretch)

def window(v,t,x):
 # First view (behind the carriage glass) has not been curved yet. Keep the line
 # of light in the same place through the first blink.
 if not level or not 49.56<v.t<50.521:return
 k=S(v.t,49.639,49.966)*(1.-S(v.t,50.196,50.339))
 if k<=.001:return
 pool(v,x,81.,124.,75.,0xffff9842,.246*k)
 pool(v,x,89.,83.,13.,0xffffc05f,.555*k)
 pool(v,x,90.,46.,3.11,C,.847*k)
 pool(v,x,109.,49.,109.,0xffffbd66,.186*k)
 for i in range(9):
  y=96.+i*11.39
  dx=15.9*sin(2.*t+i*1.73)
  w=13.-.99*i+2.75*cos(3.09*t+i*.66)
  v.line(x+dx-w,y,x+dx+w,y,P,2.981-1.08*i/9.,k*(.573+.23*sin(i*2.)))
def install():
 if getattr(rested,'_mirrored',False):return
 rested._mirrored=True
 take=rested.eye.ripples
 def verge(v,t,place,sky,light):
  window(v,t,place)
  take(v,t,place,sky,light)
 rested.eye.ripples=verge
 def wrap(prev,dawn,fn):
  def wrapped(self,v):
   fn(v,self,dawn)
   prev(self,v)
  return wrapped
 A=afterglow.Bay
 B=rested.Daylight
 B.stripes=wrap(B.stripes,False,shallow)
 B.shines=wrap(B.shines,False,fleck)
 A.stripes=wrap(A.stripes,True,shallow)
 A.shine=wrap(A.shine,True,fleck)
