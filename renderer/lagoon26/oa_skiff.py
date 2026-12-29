"""Paper, displaced water, and the lane of dim broken light behind it."""
from paper import *
from relay import pool,ray,tint,wavelet
from oa_breach import ribbon,pump
import brine,skiff,foreshore
IVORY=0xfffde6bd
LIGHT=0xff89bce8
EDGE=0xff1b3c75
INDIGO=0xff1b325e
DEEP=0xff1b284a
FOAM=0xffd9effc
def life(t):return S(t,157.312,157.965)*(1.-S(t,160.286,161.613))
def inside(h,v):
 # Paper away from the light. The inner standing seam converges with
 # the fold at the prow and passes behind the mast and passenger.
 a=life(v.t)
 if a<.002:return
 A=np.asarray(h.left)
 B=np.asarray(h.right)
 H=np.asarray(h.H)
 F=np.asarray(h.F)
 seam=(F+H)*.5
 h.polygon(v,[A,H,lerp(H,B,.691),lerp(seam,B,.431)],0xff30538d,0,.461*a)
 h.polygon(v,[A,lerp(A,seam,.173),seam,lerp(F,seam,.139)],0xff314e86,0,.337*a)
 h.polygon(v,[lerp(A,seam,.073),seam,lerp(seam,B,.82)],LIGHT,1.863*h.z,.482*a)
 h.polygon(v,[lerp(A,H,.14),H,lerp(H,B,.53)],0xffe9efff,2.28*h.z,.667*a)
def outside(h,v):
 a=life(v.t)
 if a<.002:return
 A=np.asarray(h.left);B=np.asarray(h.right)
 f=np.asarray(h.F)
 lo=np.asarray(h.lo);hi=np.asarray(h.hi)
 k=h.z
 # A sliver of the paper's thickness on the near edge and a narrow
 # occlusion shadow along the diagonal return on the sunward plane.
 P=lerp(f,B,.34)
 q=lerp(lo,hi,.953)
 h.polygon(v,[f,P,hi,q],0xffffbb79,0,.117*a)
 h.polygon(v,[lerp(f,hi,.251),hi,q],0xffeead71,0,.239*a)
 h.polygon(v,[lerp(A,lo,.262),lo,lerp(lo,hi,.857)],0xff7fabe3,0,.32*a)
 z=lerp(f,lo,.111)
 h.polygon(v,[A,z,lerp(f,hi,.543),f],0xffe1f2fb,0,.491*a)
 h.polygon(v,[A,lerp(A,f,.83)],WH,3.03*k,.79*a)
 h.polygon(v,[P,B],C,3.1*k,.87*a)
def crossline(h):
 # Solve the two intersections of the real folded hull with the same
 # projected surface used by the occlusion mask and paper reflection.
 p=h.sea(np.linspace(-562.,562.,137))
 x,y=p.T
 hull=h.project([h.left,h.lo,h.hi,h.right,h.F])
 def split(U,V):
  a,b=U;dx,dy=V-U
  q=.5
  for _ in range(4):
   z=a+dx*q
   q=(np.interp(z,x,y)-b)/dy
  return a+dx*q
 return p,split(hull[0],hull[1]),split(hull[3],hull[2])
def foam(v,h,p,x0,side,a):
 t=h.u;z=h.z
 x,y=p.T
 # The shoulder washes against the paper just as the outward corner dips.
 rise=.5+.5*sin(4.0317*(t-1.233)+side*.886+.38)
 pressure=a*(.423+.573*rise)
 def surface(dx):
  return np.interp(x0+z*dx*side,x,y)
 def point(dx,m=0.):return x0+z*dx*side,float(surface(dx))+m*z
 r=.71+.734*rise
 with v.at():
  b=[point(-132.,1.4),(*point(-53.,-1.4),*point(-38.,-3.1),*point(-16.,-9.1*r)),
     (*point(-18.,-4.35*r),*point(-6.,-3.18*r),*point(.4,-13.9*r)),
     (*point(2.4,-7.4*r),*point(7.8,-2.4),*point(24.,-6.81*r)),
     (*point(19.,-.1),*point(30.,2.6),*point(95.,5.1)),
     (*point(37.,4.5),*point(-38.,9.1),*point(-132.,1.4)),()]
  v.curve(b,FOAM,a=.886*a)
  v.curve(b[:5],C,2.6*z,.964*a)
  for i in range(5):
   k=(.947*t+.193*i+.13*sin(i*1.689)+.173*side)%1.
   g=sin(pi*k)**.681
   dx=(119.+37.*sin(i*2.172))*k-5.
   height=-(10.8+12.*rise+3.66*sin(i*3.922))*4.*k*(1.-k)
   x1,y1=point(dx,height+4.)
   q=g*(3.33+1.37*cos(i*3.14))*z
   angle=degrees(atan2(4.*(k-.5),side))
   with v.at(x1,y1,1.,angle):
    v.oval(.0,.0,q*2.53,q*1.63,C,pressure*.953)
  for i in range(4):
   k=(.663*t+.254*i+.118*side)%1.
   g=sin(pi*k)**1.63
   mid=(137.+37.*sin(i*2.39))*k-49.
   width=53.+57.*g
   aa=np.linspace(-1.,1.,28)
   X=x0+z*side*(mid+aa*width)
   Y=np.interp(X,x,y)+z*(11.+15.*i+2.63*np.sin(aa*pi+4.34*t)+6.*k)
   ribbon(v,X,Y,(1.-aa**2)**1.23*z*(3.26+4.*g),FOAM if i%3==0 else LIGHT,.862*a*g)
def wake(v,h):
 t=h.u;z=h.z;a=life(v.t)
 if a<.002 or h.x-z*687.>1988.:return
 p,x1,x2=crossline(h)
 X,Y=p.T
 with v.at():
  # The reflected mast breaks into progressively shorter, cooler facets.
  v.clipshape(polygon([*p,(X[-1],1560.),(X[0],1560.)]))
  ctr=(x1+x2)*.5; cy=float(np.interp(ctr,X,Y))
  theta=degrees(atan2(np.interp(x2,X,Y)-np.interp(x1,X,Y),x2-x1))
  with v.at(ctr,cy,1.,theta):
   pool(v,.0,13.*z,(x2-x1)*.714,77.*z,INDIGO,.606*a)
   pool(v,.0,.0,(x2-x1)*.624,21.*z,DEEP,.707*a)
  k=np.linspace(-1.,1.,81)
  x=ctr+k*(x2-x1)*.617
  y=np.interp(x,X,Y)
  ribbon(v,x,y,z*(12.6+5.18*np.sin(2.17*k+t*5.31))*(1.-k*k),EDGE,.728*a)
  near=1.-S(v.t,159.664,160.438)
  if near>.015:
   for j in range(16):
    q=j/16.
    f=.019+q*.71
    b=(.5+.47*cos(t*3.27+j*1.814))
    xa=h.reflect([[16.,69.-588.*f,.0]])[0,0]
    xk=xa+z*((26.+64.*q)*sin(3.71*j-1.17*t)+17.*cos(3.14*t+j))
    yk=float(np.interp(xk,X,Y))+z*(34.+197.*q+5.*sin(j*8.165+t*2.712))
    wavelet(v,xk,yk,z*(11.+19.*b),z*(2.+4.1*b),C if j%3 else P,b*.669*a*near)
  for j in range(7):
   d=j/7.
   ph=4.5*j+3.816*t
   g=.5+.497*sin(ph)
   width=z*(29.+57.*g)
   dx=ctr+(d-.431)*(x2-x1)+z*26.*sin(.832*ph)
   f=np.linspace(-1.,1.,23)
   x=dx+width*f
   y=np.interp(x,X,Y)+z*(4.+3.*(j%4)+2.34*cos(.68*ph)+1.564*np.sin(f*2.38+ph))
   ribbon(v,x,y,(1.-f*f)**1.089*z*(2.76+2.19*g),LIGHT if j%3 else C,.721*a*g)
 foam(v,h,p,x1,-1.,a)
 foam(v,h,p,x2,1.,a)
def install():
 if getattr(skiff,'_oa_hull',False):return
 skiff._oa_hull=True
 outer=skiff.Skiff.outside
 inner=skiff.Skiff.inside
 trail=brine.ribbon
 def hold(h,v):
  inner(h,v)
  if 157.311<v.t<161.614:inside(h,v)
 def bow(h,v):
  outer(h,v)
  if 157.311<v.t<161.614:outside(h,v)
 def glide(v,h):
  trail(v,h)
  if 157.311<v.t<161.614:wake(v,h)
 skiff.Skiff.inside=hold
 skiff.Skiff.outside=bow
 brine.ribbon=glide
