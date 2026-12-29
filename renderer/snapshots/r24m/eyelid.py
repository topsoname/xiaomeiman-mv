"""The view is still in her eyes. The same two corners and iris guide
all the way from the tired double blink to her waking up in moonlight.
"""
from graphics import *
from acting_curves import Curve
from wings import soar
from coastline import ferry
# Tight, then softer, the two touches of the lid leave room for the look.
rub=Curve(-.3,.15,.12,.066,.291,.138,.379,.48,.443,1,.51,1,.589,.41,
          .621,.439,.699,1,.766,1,.831,.852,.973,.421,1.194,.326,1.349,.358,
          1.47,.142,1.579,.004,1.766,.033,2.05,.012,2.137,.088,2.24,.954,2.279,1,2.63,1)
read=Curve(-.32,-48,.175,-45,.306,-43,.753,-41,.915,-37,1.15,-26,1.277,-25,1.43,56,
           1.527,49,1.93,61,2.23,61,2.5,57)
waking=Curve(-.18,1,.43,1,.572,.978,.794,.772,.932,.731,1.053,.74,
       1.203,.602,1.408,.018,1.488,0,1.698,.056,1.911,.03,2.48,.017)
rise=Curve(-.2,-78,.693,-78,1.012,-56,1.298,-48,1.39,20,1.455,17,1.819,24,2.5,27)
def resolve(t,night):
 if night:return waking(t),rise(t),event(t,.23,.49)
 return rub(t),read(t),event(t,.392,.181)*.82+event(t,.629,.24)
_L=np.array((-446.,19.))
_R=np.array((426.,49.))
class Guide:
 def __init__(self,a,b):
  self.k=np.array([_L,[-254.,a],[116.,b],_R])
 def letter(self,forward=True):
  return tuple(self.k[1:].ravel() if forward else self.k[-2::-1].ravel())
 def points(self,t):
  a=np.asarray(t)
  u=1.-a
  P=np.stack((u**3,3*u*u*a,3*u*a*a,a**3),axis=-1)@self.k
  V=np.stack((3*u*u,6*u*a,3*a*a),axis=-1)@np.diff(self.k,axis=0)
  tangent=V/np.linalg.norm(V,axis=-1,keepdims=True)
  normal=tangent[...,::-1]*np.array([1.,-1.])
  return P,tangent,normal
def eyelids(c,pressure=0.):
 # The lower lid rises into the squeeze. It never meets a different corner.
 low=np.array([203.,298.])-c*np.array([14.,9.])-pressure*np.array([12.,15.])
 high=low+(np.array([-262.,-343.])-np.array([203.,298.]))*(1.-c)
 return Guide(*high),Guide(*low)
def width(t,c):
 return ((47-11.5*c)*np.sin(t*pi*.831)**1.35+(16.-5.*c)*t*t)*smooth_end(t,c)
def smooth_end(t,c):
 u=np.clip((1.-t)/.118,0.,1.)
 return u*(2.-u)
def tapered(v,p,q,c):
 pts=list(p)+list(q)[::-1]
 v.poly(pts,c)
def brush(t,co):
 # Follow the curved seam out from the iris, with the point of the
 # brush cutting a taper rather than a hard-edged rectangular wipe.
 if co>=1.:return 1.
 t=np.asarray(t)
 u=np.clip((co-1.287*abs(t-.487))/.331,0.,1.)
 return u*u*(3.-2.*u)
def upperlid(v,g,c,ink,co=1.):
 t=np.linspace(0.,1.,131)
 p,d,n=g.points(t)
 q=brush(t[:,None],co)
 w=width(t,c)[:,None]*q
 edge=p+n*(w*(1.-.465*c))
 tapered(v,p-n*(.55*q+.465*w*c),edge,ink)
 # Crease follows the turn of the lid, growing shorter at each end.
 show=(1.-S(c,.24,.736))*S(co,.39,.853)
 if show>.003:
  a=np.linspace(0,1,85)
  s=.402+(.006+.302*show)*(a-.5)*2
  f,_,normal=g.points(s)
  z=width(s,c)*(1.-.465*c)
  mid=f+normal*(z+3.+23.6*show)[:,None]
  delta=normal*(.36+3.33*show*np.sin(a*pi)**.48)[:,None]*brush(s[:,None],co)
  tapered(v,mid-delta,mid+delta,ink)
 for path in fan(g,c,co):v.curve(path,ink)
def fan(g,c,co=1.):
 # Lashes follow the arc. Looking down the edge of the lid, the
 # hairs turn edge-on and disappear into the ink, before fanning out below.
 phase=1.-S(c,.198,.657)-S(c,.71,.991)
 if abs(phase)<.014:return
 up=phase>0.
 for j,t0 in enumerate((.922,.865,.809,.754)):
  rate=abs(phase)*S(co,.786-.055*j,1.-.043*j)
  if rate<.04:continue
  dt=(.027-0.0016*j if up else .0168-.001*j)*rate**.6
  t=np.array([t0-dt,t0,t0+dt])
  p,axis,normal=g.points(t)
  F=normal if up else -normal
  edge=width(t,c)*brush(t,co)*(1.-.465*c if up else .465*c)
  bases=p+(edge-2.28)[:,None]*F
  a,m,b=bases
  T=axis[1]
  n=F[1]
  dist=(94.-7.0*j if up else 77.-3.*j)*rate**.72
  length=(82.-6.3*j if up else 48.-4.*j)*rate
  tip=m+dist*T+length*n
  h=np.array([1.,-.69 if up else -.61])
  a1=a+T*dist*(.63 if up else .34)+n*(1. if up else 24.)*rate
  a2=tip-h*dist*(.69 if up else .594)+np.array([0,0. if up else 15.])*rate
  b1=b+T*dist*(.475 if up else .39)+n*(0. if up else 14.)*rate
  b2=tip-h*dist*(.495 if up else .52)+np.array([0,13. if up else -2.])*rate
  yield [tuple(a),(*a1,*a2,*tip),(*b2,*b1,*b),(*m,*(m-n*5),*a),()]
def lowerlid(v,g,c,ink,co=1.):
 a=np.linspace(0.,1.,115)
 p,_,n=g.points(a)
 r=(1.18+2.45*np.sin(a*pi)**.41)*(1-S(c,.828,.988))*brush(a,co)
 if r.max()>.02:tapered(v,p+n*r[:,None],p-n*r[:,None],ink)
 show=(1.-S(c,.535,.82))*S(co,.765,1.)
 if show>.02:
  for j,t in enumerate((.795,.824,.855)):
   x,d,u=g.points(t)
   B=x-u*11
   H=B-u*(27.-j*2)*show+d*6.2
   mid=.5*(B+H)
   v.curve([tuple(B-3.12*d),(*(mid-3.6*d),*H),(*(mid+2*d),*(B+1.3*d)),()],ink)
def glint(v,t,night,x,y,light,scale):
 # A catchlight tracks the lid slightly, while the reflected landscape
 # moves on the surface of the eye rather than with the eyelid.
 if scale<.007:return
 with v.at(x,y,scale,0,scale**1.21):
  v.oval(-99,-88,110,110,light)
  v.dot(-29,-136,18,light)
def geometry(t,look):
 return 51+8.3*sin(t*1.7)-.063*look,-66+21*t+3.*sin(t*1.3)+.026*look,139+3.*sin(t*3.2)
def ripples(v,t,place,sky,light):
 for i in range(19):
  f=i/19
  d=.35+.65*sin(t*2.7+3.39*i)**2
  xx=place+(112*f+46)*sin(5.1*i+t*.35)
  yy=94.+108.*f
  v.bar(xx,yy,9.+d*(22+49*f),0,light,2.+1.91*f,.87)
 for i in range(9):
  v.bar(-147+21*(i%4)+4*sin(i*1.4+t),100+i*9.2,13+19*sin(i*3.7+t)**2,0,sky,2.6,.79)
def boatlight(v,t,x,y,z,night):
 class Ferry:
  u=t if night else t+3.29
  ferry=(0.,0.)
 with v.at(x,y,z):ferry(v,Ferry)
def seascape(v,t,night,ink,sky,light,hot,look):
 # Use the stationary iris as a lens. Sun and boat keep their direction
 # after the cut, so a saccade never makes the ship back up.
 y=90.
 sun=P if night else hot
 water=U if night else ink
 place,x,level=geometry(t,look)
 v.dot(place,53,61.2,sun)
 v.box(-226,y,452,174,water)
 v.line(-198,y,198,y,L,2.4,.8)
 ripples(v,t,place,sky,light)
 boatlight(v,t,x,level,.34,night)
 gleam(v,t,place,light)
def gleam(v,t,place,light):
 k=event(t,.025,.42)+event(t,1.3,.862)
 v.star(place+39,119.,10*k,light)
 v.star(place-28,160.,13*k,light)
def eye_ink(v,t,c,gaze,shade,sky,light,hot,night,style):
 y=-23.-4.*event(t,1.3,.74)
 with v.at(gaze,y):
  v.dot(0,0,207.5,shade)
  with v.at():
   v.disc(0,0,207. if style else 205.)
   if style:style(v,t,c,gaze)
   else:
    v.all(D if night else U)
    v.dot(-6,122,177,sky)
    v.dot(0,-16,123.5,shade)
    seascape(v,t,night,shade,sky,light,hot,gaze)
    shine(v,t,c,light,night)
  # Finish the rim once, after the sky and sea have been painted.
  v.dot(0,0,207.5,shade,1,11.*(style.weight if style else 1.))
def shine(v,t,c,light,night,amount=1.,offset=0.):
 # The big glint lies below the upper lid even on the inbetween.
 z=1.-S(c,.045,.539)
 with v.at(-94.*(1.-amount),-91.*(1.-amount),amount):
  glint(v,t,night,-78*(1-z),-88*(1-z)+270.*c,light,z)
 u=1.-S(c,.321,.571)
 b=1.-S(c,.135,.391)
 a=event(t,1.245,.61)
 v.star(113.+3.*b+13.*offset,-35+45*(1-b)-17.*offset,(32.+11*a)*b*amount,light,1,t*8-10)
 v.dot(145.+8.*offset,43.+30*(1-u)-22.*offset,14.6*u*amount,light)
def lash(v,x,y,sz,dt,closed=None,shade=N,sky=L,light=C,hot=R,look=0,mirror=False,night=False,style=0):
 c,gaze,pressure=resolve(dt,night)
 if closed is not None:c,gaze,pressure=sat(closed),look,0.
 with v.at(x,y,-sz if mirror else sz,0,sz):
  upper,lower=eyelids(c,pressure)
  co=style.paper if style else 1.
  tint=style.cheek if style else 1.
  if c<.99999:
   eye=shape(tuple(_L),upper.letter(),lower.letter(False),())
   with v.at():
    v.clipshape(eye)
    v.all(mix(C,0xfffffcf4,co))
    eye_ink(v,dt,c,gaze,shade,sky,light,hot,night,style)
  if co>.001:
   lowerlid(v,lower,c,shade,co)
   upperlid(v,upper,c,shade,co)
  expression(v,c,pressure,tint,hot,shade)
def expression(v,c,pressure,tint,hot=R,shade=N):
 if tint<.001:return
 for i in range(5):
  f=arrive(tint,i*.071,.685)
  v.line(141+54*i,280,141+54*i-43*f,280+70*f,hot,11,f)
 with v.at(0,10*c+8*pressure,1,.86*c+1.3*pressure):
  v.curve([(-332,-270),(-81,-401,166,-371,316,-314),
       (117,-344,-130,-357,-302,-242),()],shade,0,tint)
