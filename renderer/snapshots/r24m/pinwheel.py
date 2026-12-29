"""The travelling flower finds its twin on the cat's ear."""
from pounce import *
import kitlook
from catline import paw,arm
from windflower import corner

MEET=1.241
FREE=1.431
EVER=1.828
PRESS=K(MEET,0.,TAP,1.,FREE,0.)
def plate(t):
 from voyage import card_pose
 return card_pose(t,t/3.10)
def projection(card,z):
 return complex(*card.point(*xy(z)))
def projected_axes(card,z):
 # Two differential basis vectors in screen coordinates.
 return ((projection(card,z+2.)-projection(card,z-2.))*.25,
         (projection(card,z+2.j)-projection(card,z-2.j))*.25)
def area_scale(card,z):
 a,b=projected_axes(card,z)
 return sqrt(abs((b*a.conjugate()).imag))
def pressure(u):
 return PRESS(u)
def angle(t):
 return keys(t,((0.,19.,48.),(.546,42.,18.),(1.052,58.,39.),
                (MEET,72.,62.),(TAP,77.5,56.),(FREE,83.,54.),
                (1.612,123.,274.),(PIN,144.,69.),(EVER,149.,0.)))
def digit(q,card):
 # The inner high toe. Project the supporting radius too, so the
 # flower follows the pad as the print turns.
 b,s,a,k=paw(q,0,arm(q,0))
 center=b+turn(a+21.-90.)*14.2*s
 norm=turn(angle(q.t)-18.)
 radius=8.956*s
 A,B=projected_axes(card,center)
 normal=-unit(complex((A*norm.conjugate()).real,(B*norm.conjugate()).real))
 return projection(card,center+normal*radius)
def use(q,card):
 r=keys(q.t,((0.,49.,.0),(.617,46.,-6.),(MEET,44.5,0.),(TAP,45.5,.0),(FREE,43.58,-9.)))
 ang=angle(q.t)
 edge=digit(q,card)
 z=1.-pressure(q.t)*.141
 center=edge-turn(ang-18.)*(1.106*1.01*r*z-1.13)
 return center,r,ang
def place(q,card):
 t=q.t
 loc=kitlook.brooch(q)
 # One compression as the flower lands and a smaller one as the deck
 # yields. Rotation is measured in the projected ear plane.
 gain=1.-.124*event(t,PIN-.031,.12)+.070*event(t,PIN+.05,.216)
 settle=event(t,LAND,.226)
 a=projection(card,loc)
 d,e=projected_axes(card,loc)
 from sorrel import STYLE,tangent
 r=STYLE.radius*q.s*area_scale(card,loc)
 b=kitlook.BANK(t)+phase(d)
 roll=tangent(kitlook.YAW(t),kitlook.PITCH(t),t)[2]
 spin=roll+b+5.63*event(t,PIN-.029,.244)-4.32*settle
 return a,r*(gain-.045*settle),spin
@lru_cache(None)
def info(t,island):
 def sample(t):
  q=action(t)
  z,r,h=(place if island else use)(q,plate(t))
  return np.array([z.real,z.imag,r,h])
 v=sample(t)
 dt=.0015
 w=(sample(t+dt)-sample(t-dt))/(2.*dt)
 return [(t,x,y) for x,y in zip(v,w)]
def floating(t,card):
 if t<=.328:
  z=complex(*corner(t,card))
  return z,49.,19.+48.*t
 if t<MEET:
  z=complex(*corner(t,card))
  x,y,r,h=info(MEET,False)
  g=keys(t,((.405,0.,0.),(.951,.63,1.38),(MEET,1.,0.)))
  c=complex(x[1],y[1])
  # Match both the speed of the corner and that of the rising paw.
  w=complex(x[2],y[2])
  f=keys(t,((.81,0.,0.),(MEET,0.,1.)))
  z=lerp(z,c,g)+f*w
  spin=lerp(19.+48.*t,angle(t),S(t,.344,.583))
  return z,keys(t,((.343,49.,0.),r)),spin
 q=action(t)
 if t<=FREE:return use(q,card)
 if t>=PIN:return place(q,card)
 a=info(FREE,False)
 b=info(PIN,True)
 crest=1.6015
 x=keys(t,(a[0],(crest,b[0][1]-48.,631.),b[0]))
 y=keys(t,(a[1],(crest,b[1][1]-62.,0.),b[1]))
 r=keys(t,(a[2],(1.524,45.,0.),b[2]))
 h=keys(t,(a[3],(1.565,113.,314.),b[3]))
 return complex(x,y),r,h
def petal(v,t,card):
 a,r,spin=floating(t,card)
 if t>FREE+.027:
  import sorrel
  q=action(t)
  loc=kitlook.brooch(q)
  A,B=projected_axes(card,loc)
  bank,lean,_=sorrel.tangent(kitlook.YAW(t),kitlook.PITCH(t),t)
  lay=S(t,FREE+.027,PIN+.023)
  settle=4.83*event(t,PIN-.034,.146)-2.18*event(t,PIN+.065,.209)
  axes=bank+kitlook.BANK(t)+phase(A),(lean+settle)*lay,spin
  sorrel.paint(v,a,r,axes,wear=lay,border=1.-S(t,FREE+.029,PIN-.013))
  return
 for z,clr in ((r*1.106,C),(r,R)):
  with v.at(*xy(a),z,spin):
   for j in range(5):
    m=.141*pressure(t) if j==1 else 0.
    v.oval(.0,-.48*(1.-m),.695*(1.+.68*m),1.06*(1.-m),clr)
    v.c.rotate(72.)
 v.dot(*xy(a),.224*r,C)
def draw(v,t,card):
 a,r,spin=floating(t,card)
 if t<.437:
  from voyage import blossom
  return blossom(v,*xy(a),r,spin)
 if t<1.082:
  for j in range(3):
   z=a+r*1.48*turn(spin+120.*j)
   h=r*(.14+.09*cos(radians(spin)+j))
   v.star(*xy(z),h,P,S(t,1.082,.443),9.,1.2)
 petal(v,t,card)
 if TAP-.039<t<FREE+.286:
  ix,iy,*_=info(TAP,False)
  z=complex(ix[1],iy[1])
  for j,(ang,dist,span) in enumerate([(-115.,51.,32.),(-138.,69.,26.),(-164.,55.,20.)]):
   u=res(t,TAP-.039+j*.014,TAP+.264+j*.014)
   if not 0.<u<1.:continue
   center=z+(69.+dist*out(u))*turn(ang)
   v.bar(*xy(center),span*sin(pi*u)**1.46,ang,R,4.72*sin(pi*u)**.31)
 if PIN-.041<t<PIN+.327:
  for j,b in enumerate((-91.,-131.)):
   u=res(t,PIN-.041+j*.029,PIN+.292+j*.029)
   if not 0.<u<1.:continue
   z=a+(r+20.+58.*out(u))*turn(b+8.*u)
   v.star(*xy(z),(11.54+j*3.9)*sin(pi*u),P,1.,u*17.-13.,1.39)
