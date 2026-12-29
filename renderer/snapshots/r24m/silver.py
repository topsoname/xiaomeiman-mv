"""Match a turning photograph to the card between her thumb and forefinger.
The front of a photograph is in scene coordinates. The back faces the viewer
with its own orientation. A thin edge survives a perfectly side-on view.
"""
from paper import *
STOCK=[(-402,-448),(402,-448),(402,448),(-402,448)]
def grip(t):
 # Measured at full resolution. Top, left and right edges cross the thumb.
 # Continue the wrist's actual change of angle through the wipe.
 dt=t-94.883
 return [(1229.32-.5*dt,553.61-22*dt),(1385.31+7*dt,583.95-29*dt),
         (1284.10+25*dt,812.83-21*dt),(1132.1+16*dt,781.23+3.4*dt)]
def perspective(x,y,z,roll,yaw,tilt,t,follow=False):
 if follow:
  k=ease(res(t,94.286,94.826))
  x=lerp(x,1257.7+12.1*(t-94.883),k)
  y=lerp(y,682.9-17.2*(t-94.883),k)
  z=lerp(z,.279,k)
  roll=lerp(roll,11.1,k)
  yaw=lerp(yaw,133.04,k)
  tilt=lerp(tilt,-15.9,k)
 a=radians(yaw);b=radians(tilt);r=radians(roll)
 c,s=cos(a),sin(a)
 st,ct=sin(b),cos(b)
 sr,cr=sin(r),cos(r)
 f=1560
 coords=[]
 for X,Y in STOCK:
  w=z/(1+(-s*X+c*st*Y)*z/f)
  u,v=(c*X+s*st*Y)*w,ct*Y*w
  coords.append((x+cr*u-sr*v,y+sr*u+cr*v))
 back=c*ct<0
 if back:
  # Read the reverse from the correct side. In the last frames the tilted
  # object goes under the wipe, exactly behind the two hand-drawn fingers.
  coords=[coords[1],coords[0],coords[3],coords[2]]
  if follow and t>94.69:
   k=S(t,94.69,94.831)
   coords=[(lerp(a,p,k),lerp(b,q,k)) for (a,b),(p,q) in zip(coords,grip(t))]
 return coords,back,abs(c*ct)
def posemat(points):
 # Closed form homography from [0,1]^2 to the destination, then to the print.
 (x,y),(a,b),(c,d),(e,f)=points
 dx1,dx2=a-c,e-c
 dy1,dy2=b-d,f-d
 dx3,dy3=x-a+c-e,y-b+d-f
 den=dx1*dy2-dx2*dy1
 if abs(den)<.04:return None
 u=(dx3*dy2-dx2*dy3)/den
 w=(dy3*dx1-dx3*dy1)/den
 return sk.Matrix.MakeAll(a-x+u*a,e-x+w*e,x,b-y+u*b,f-y+w*f,y,u,w,1)
def draw(v,i,x,y,z,roll,yaw,tilt,t,border,shadow,follow,front):
 if z<=.005:return
 pts,reverse,facing=perspective(x,y,z,roll,yaw,tilt,v.t,follow)
 # Account for the table transform as well as the card itself. The card
 # to the left of print 07 has a negative centre in local coordinates.
 xs,ys=zip(*pts)
 if v.c.quickReject(sk.Rect.MakeLTRB(min(xs)-14.,min(ys)-14.,max(xs)+14.,max(ys)+14.)):return
 M=posemat(pts)
 thickness=1-S(facing,.002,.15)
 if thickness>0:
  path=polygon(pts);path.close()
  v.path(path,N,max(1.6,6.2*z)*thickness)
  v.path(path,C,max(.74,2.1*z)*thickness)
 if M is None or not facing>.0017:return
 with v.at():
  v.c.concat(M);v.c.scale(1/804,1/896);v.c.translate(402,448)
  if reverse:
   # Same unmarked navy backing as the print in the close-up.
   v.sq(0,0,804,896,C,4)
   v.sq(0,0,804,896,N,4,1,5+4.8*S(v.t,94.49,94.84)*float(follow))
   settle=S(v.t,94.55,94.808)*float(follow)
   v.sq(2.8*settle,-32+5*settle,695-38*settle,730-27*settle,mix(N,0xFF142443,settle))
  else:
   front(v,i,t,border=border,back=False,shadow=shadow)
