"""A scarlet star, its reflection on the sea and the rings it leaves behind."""
from graphics import *
F=1570.
CONTACT=2.53
ORIGIN=(824.,748.)

def starcoords(u):
 p=res(u,.47,CONTACT)
 arc=shape((1650,-120),(1360,-20,748,92,*ORIGIN))
 q=p**1.27
 pos=sk.PathMeasure(arc,False)
 x,y=pos.getPosTan(q*pos.getLength())[0]
 return p,arc,q,pos,x,y

def streak(v,u,c,a,x,y):
 # A star and its reflection meet at one point on the water. It is
 # broken into fine bands by the same simple horizontal marks as the moon.
 f=1.-S(u,2.50,2.645)
 if f<=0 or y<256:return
 z=f*(.62+.38*S(y,352,666))
 x,y=reflection(x,y,ORIGIN[1])
 for i in range(-5,6):
  g=1.-abs(i)/6.
  yy=y+i*10*z
  xx=x+13*z*sin(7.6*u+1.2*i)*abs(i)*.31
  width=(13+45*g*g)*z*g
  v.bar(xx,yy,width,0,C if i==0 else c,.9+4.6*g,z*a*(.49+.36*g))
def crossing(v,u,xm,ym,r):
 if .47<u<2.84:
  p,arc,q,pos,x,y=starcoords(u)
  tail=sat((u-.76)/1.966)**1.27
  a=1-S(u,2.515,2.655)
  z=34.+11.*event(u,1.14,.898)
  def ink(c,core):
   v.trace(arc,q,c,3.22,.94*(1.-S(u,2.52,2.73)),tail)
   v.star(x,y,z*a,c,a,-18+34*p,1.54)
   v.star(x,y,z*a*.49,core,a,-18+34*p,1.54)
   v.dot(x,y,6.8*a,core,a)
   for j in range(8):
    k=q-.019-.016*j
    if k<=0:continue
    X,Y=pos.getPosTan(k*pos.getLength())[0]
    v.dot(X+cos(j*3)*14,Y+sin(j*1.8)*12,(1-j/9)*4.08,c,a)
  streak(v,u,P,a,x,y)
  with v.at():
   v.disc(xm,ym,r,True)
   ink(P,C)
  with v.at():
   v.disc(xm,ym,r)
   ink(R,P)

def reflection(x,y,h):
 # Invert the point in the water plane at the current depth.
 return x,2*h-y
def ripple(horizon,origin,r,theta,rail=None):
 # The screen point (cx,cy) is in the ground plane. Choose one focal
 # length as the depth unit at this point, so r is in design pixels.
 cx,cy=origin
 depth=r*np.sin(theta)
 axis=960. if rail is None else rail.center
 focal=F if rail is None else rail.F
 k=1./np.maximum(.067,1.+depth/focal)
 return np.array((axis+(cx-axis+r*np.cos(theta))*k,
                  horizon+(cy-horizon)*k)).T
def circles(v,u,horizon,origin=ORIGIN,rail=None):
 dt=u-CONTACT
 if not .0<dt<1.19:return
 w=0. if rail is None else rail.travel
 for j in range(3):
  t=dt-.099*j
  if t<=0:continue
  radius=1148*t
  phi=j*.44+.46*t
  strength=(1.-S(t,.14+.229*w,.749+.23*w))*(1.-.15*j)*S(t,0,.07)
  for a,b,z in ((0,1.49,1.),(1.64,3.52,.55),(3.63,5.61,1.),(5.64,6.284,.8)):
   theta=np.linspace(a+phi,b+phi,max(8,round((68+24*w)*(b-a))))
   q=ripple(horizon,origin,radius,theta,rail)
   v.poly(q,C if j!=1 else P,3.54-1.16*S(t,0,.75)+w*(1.65 if j==1 else 2.2),z*strength)
 # Lift a tiny breath of water after the light first touches the surface.
 x,y=origin
 for i in range(11):
  t=dt-(.009+.008*i)
  if t<=0:continue
  duration=.237+.085*cos(i*4.)+.059*sin(i*8.5)
  l=t/duration
  if l>=1.:continue
  a=5.*i+.46
  spread=(61.+51.*sin(i*13.41))
  r=spread*l
  X,Y=ripple(horizon,origin,r,a,rail)
  z=4.*l*(1.-l)
  Y-=z*(40.+28*cos(i*3.14+.5))
  v.dot(X,Y,(2.9+.97*sin(i*4.7))*z,C if i%3 else P)
