"""Cut the paper hull with the photographed water plane. Catch only narrow
horizontal strips of its reflected faces on the sunlit facets below it.
"""
from night import *
import skiff
import canvasail as silk
import daytide as dawn
from h_sail import sea_line
def ribbon(v,h):
 t=h.u
 q=h.z
 for side in (-1.,1.):
  for j in range(5):
   k=(t*(.66-.019*j)+.207*j+(0. if side>0 else .161))%1.
   power=(sin(pi*k)**1.55)
   x=(183.+135.*k)*side+39.*k
   level=-113.-22*j-36.*k
   r=(32.+92.*k)*power
   u=np.linspace(x-r,x+r,15)
   trace=h.sea(u,level)
   trace[:,1]+=q*(5.*k+2.*sin(t*3.5+j))
   v.poly(trace,C if j in (0,3)else L,(2.9+2.2*power)*q,(.43+.44*power)*power)
  x=np.linspace(136.,344.,21)*side
  y=h.sea(x,-96.)
  y[:,1]+=q*(6.8+3.*cos(t*4.+side))*np.sin(np.linspace(0.,pi,21))
  v.poly(y,SB,3.45*q,.74)
def mirrored(v,h,front):
 x,y,r=h.x,h.y,h.z
 p=front
 wet=polygon([*p,(p[-1,0],1520.),(p[0,0],1520.)])
 with v.at():
  v.clipshape(wet)
  low=np.min(p[:,1])
  seed=sk.Path()
  for j in range(19):
   t=h.u
   a=2.94*t+j*7.12
   k=h.z*(2.+j*9.56+2.84*sin(a))
   b=2.5+5.9*(1.-j/19.)*(.63+.37*sin(7.71*j+3*t))
   for n in range(4):
    pos=x+r*((n-1.5)*237.+92.*sin(1.713*t+7.9*j+2.99*n)+41.*sin(4.13*t+1.81*j))
    span=(.5+.5*sin(a+4.21*n+1.71*j+t))*(1.1-j*.02)
    width=r*(50.+68.*span)
    level=low+k+r*(2.76*sin(t*3.1-j+2.45*n)+1.5*cos(a))
    seed.addRoundRect(sk.Rect.MakeLTRB(pos-width,level,pos+width,level+r*b),.4*r*b,.4*r*b)
  with v.at():
   v.clipshape(seed)
   v.c.translate(h.z*(13.*sin(3.7*h.u)-11.),0)
   v.poly(h.reflect([h.left,h.lo,h.hi,h.right,h.F]),L,0,.32)
   v.poly(h.reflect([h.left,h.lo,h.hi,h.F]),U,0,.19)
   v.poly(h.reflect([h.F,h.hi,h.right]),C,0,.248)
  mid=h.sea(np.linspace(-231,232,63),-94.)
  v.poly(mid,SB,15.*h.z,.297)
def vessel(v,h):
 # Keep the hidden part of the paper hull out of the surface reflection.
 if h.x-660.*h.z>1950.:return
 p=h.sea(np.linspace(-562.,562.,137))
 rim=polygon([*p,(p[-1,0]+500.,p[-1,1]),(2988.,-90.),(-483.,-90.),(p[0,0]-1000.,p[0,1])])
 with v.at():
  v.clipshape(rim)
  h.print(v)
 mirrored(v,h,p)
 ribbon(v,h)
def ocean(v,h):
 t=h.u
 a=h.glow
 v.all(D)
 stars(v,t,81,178,C,21,1.,((104,178,1376,687),))
 if a>0.:nimbus(v,1394.,398.,272.*a,0xffffdf98)
 sea_line(v,t,h.horizon)
 vessel(v,h)
def lift(v):
 if v.t>=159.616:
  from foreshore import waterlights
  waterlights(v)
  return
 u=v.t-skiff.SHEET
 if u<-.984:
  dawn.cross(v)
  return
 h=skiff.Skiff(u)
 ocean(v,h)
 a=silk.Sheet(u,h.boat)
 silk.paint(v,a)
 if u>-.11:
  v.sing('dwarm',326,358,119,C,'m700',1.21,0,3,how='rise',lead=.122)
  v.sing('dwarm',504,564,222,P,'m900',1.07,3,5,how='bloom',lead=.20)
  if u>1.079:carry(v,a)
def handoff(a,version=0):
 # Take the tiny glint off the embroidery. The same stitch will become
 # a tassel on the first of the two paper lights.
 x,y,r,tilt,b=silk.dye(a)
 start=complex(x,y)+complex(cos(radians(tilt)),sin(radians(tilt)))*complex(-45,-25)*r/34.
 u=a.u
 p=res(u,1.079,1.649)
 q=sc(p)
 path=lerp(start,783.+445j,q)
 peak=(90.,141.,168.,75.)[version]
 path+=complex(-15.,-peak)*(16.*p*p*(1.-p)*(1.-p))
 d=lerp(10.*r/34.,32.,q)+11.*event(u,1.516,.259)
 angle=lerp(tilt,105.+43.*(u-1.649),q)
 return path,d,angle,p
def carry(v,a,version=1):
 p,r,theta,t=handoff(a,version)
 trace=event(t,.095,.862)
 if trace>.001:
  pts=[]
  for u in np.linspace(a.u-.106*trace,a.u,10):
   q=handoff(silk.Sheet(u,skiff.Skiff(u).boat),version)[0]
   pts.append((q.real,q.imag))
  v.poly(pts,P,3.27*trace,.7*trace)
 # Catch the red thread when silhouetted against cream and sunlight.
 tint=event(t,.01,.406)
 v.star(p.real,p.imag,r+6.7*tint,mix(P,R,.89*tint),1.,theta)
