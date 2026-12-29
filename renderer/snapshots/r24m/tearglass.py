"""Water follows the moving lower lid, sticks, slides over the cheek,
then collects on the rim of her jaw. A single body crosses the edit.

The pinned contact line and drag are a staging model. Screen size,
colour and distance have been exaggerated for the tiny printed glyph.
"""
from paper import *
from indicate import xy,keys
from cmath import phase
from acting_curves import Curve as K
import raingaze as rg
import bluehour as bh
from stagebody import project,smooth
from acting_eyes import cubic

JAW=526.+881.6j
HOME=960.+501.j
BREAK=201.545
LAND=201.928
WATER=762.
MAG=1.756
R0=13.04
CONTACT=201.241
TETHER=26.44
CORNER=.244
INKS=0xff4064c5,0xff6daeee,0xffd2eaff
TAKE=199.12
STEP=960
def level(t):
 return .37*S(t,TAKE,199.681)+.29*S(t,199.57,200.181)+.34*S(t,200.232,200.503)
def width(water):
 return .00246*water**.37
def pinning(y):
 return .331-.080*S(y,.017,.047)+.092*S(y,.058,.069)
def fall(t,y,s,damp):
 f=max(1.e-6,level(t))
 weight=7.6e-6*f
 a=np.exp(-damp/STEP)
 slope=.866+.126*S(y,.008,.028)-.134*S(y,.057,.072)
 grav=weight*9.8*slope
 pull=.0728*width(f)*pinning(y)
 v=max(0.,s*a+(grav-pull)/weight/damp*(1.-a))
 return min(.074,y+.5/STEP*(s+v)),v

@lru_cache(1)
def baseline():
 # Damping fixes the arrival at the jaw, not the frame cadence.
 t=TAKE+np.arange(1+round((CONTACT-TAKE)*STEP))/STEP
 data=[(0.,0.)]
 for w in t[1:]:
  data.append(fall(w-.5/STEP,*data[-1],15.398244))
 return t,*np.asarray(data).T
# Nearly vertical under the eye, turning under the cheekbone,
# passing between the hatching and the lock beside the ear.
PATH=K(602.,563.,646.,587.,675.,577.1,727.,541.,779.,536.8,
       831.,541.3,884.,526.)
@lru_cache(1)
def channel():
 y=np.linspace(602.,884.,321)
 x=np.array([PATH(u)for u in y])
 P=bh.bowl(x,y)
 arc=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
 return arc*(.074/arc[-1]),x+1.j*y+8.j
def lid(t,e=rg.NEAR):
 return rg.paths(e,*rg.act(t-(.009 if e is rg.FAR else 0.)).look()[:4])[1]
def anchor(t):return complex(*cubic(lid(t),CORNER))
def amount(t):
 tt,x,v=baseline()
 return np.interp(t,tt,x),np.interp(t,tt,v)
def raw(t):
 z=np.interp(amount(t)[0],*channel())
 a=anchor(t)+.3j+7.4j*S(t,199.78,200.4)
 return lerp(a,z,S(t,200.352,200.545))

def mapping(z,t):
 p=project(bh.Skin(z.real,z.imag).position(t))
 return p[...,0]+1.j*p[...,1]
def rim(v,t,near=True):
 u=CORNER
 e=rg.NEAR if near else rg.FAR
 f=rg.act(t-.009*(not near))
 dark,blue,ice=INKS
 a=level(t if near else t-.062)**.74
 open=1.-S(f.close,.52,.931)
 spill=S(t,200.383,200.718)
 b=lid(t,e)
 if not near:u=.358
 if a<.009:return
 width=(.12+.238*a)*(.58+.42*open)*(1.-.22*spill)*(1. if near else .789)
 high=(10.8 if near else 7.6)*a*(1.-.51*spill)*(.44+.56*open)
 if high<.021:return
 level0=.15+f.close*.22
 def axis(x):
  w=u+width*x*(1.376 if x>0 else .84)
  w=lerp(max(.048,u-width*.84),u,x+1.) if x<0 else min(.954,w)
  return complex(*cubic(b,w))+level0*1j
 def point(x,h):
  c=axis(x)
  l=axis(x-.002)
  r=axis(x+.002)
  n=(r-l)/(abs(r-l)+1.e-9)
  return c+n*1j*((-1. if near else 1.)*high*h)
 # The undercut is longer towards the nose. A very thin line of blue
 # and two tiny catches of light are left after the drop leaves.
 up=[];lo=[]
 for x in np.linspace(-1.,1.,41):
  g=sqrt(max(0.,1.-x*x))
  h=.76+.27*cos(4.242*x-.28)
  up.append(point(x,-.521*g*g*h))
  lo.append(point(x,.91*g*h))
 under=np.array(up+lo+[point(x,-.17)for x in (.186,.31,.49)]+[point(-.263,.06)])
 points=mapping(under,t)
 up,lo=points[:41],points[41:82]
 v.poly([xy(p)for p in np.r_[up,lo[::-1]]],blue,0,.927,True)
 v.poly([xy(p)for p in up[5:34]],dark,min(2.56,high*.245),.937)
 v.poly([xy(p)for p in lo[4:25]],ice,min(2.91,high*.363))
 v.poly([xy(p)for p in lo[19:28]],WH,min(2.18,high*.271))
 v.poly([xy(p)for p in points[82:85]],WH,min(high*.353,3.69))
 c=points[-1]
 v.dot(*xy(c),.216*high,WH)
def convex(tip):
 h=1.+tip
 w=.552285/(1.+tip*2.72)
 return shape((0.,-h),(w,-h,1.,-.592,1.,0.),(1.,.552285,.552285,1.,0.,1.),
       (-.552285,1.,-1.,.552285,-1.,0.),(-1.,-.592,-w,-h,0.,-h),())
def bead(v,z,r,a,angle,tip=0.,contrast=0.,shin=0.,bloom=0.,mode=0):
 if r<.05:return
 dark,c,h=INKS
 dark=mix(dark,N,.71*contrast)
 c=mix(c,U,.96*contrast)
 h=mix(h,0xffa3ceff,.86*contrast)
 with v.at(*xy(z),r/sqrt(a),angle,r*a):
  body=convex(tip)
  v.path(body,c)
  v.clipshape(body)
  with v.at(0.,0.,1.,-angle*.55):
   v.curve([(-1.43,.452),(-.55,.566,.32,.803,1.14,-.029),(1.76,1.3),(-1.45,2.),()],h)
   v.curve([(-1.4,.212),(-.64,-.36,.335,-.794,1.3,-.251),(1.6,-1.6),(-1.41,-1.711),()],mix(dark,c,.397))
   v.curve([(-1.281,-.395),(-.56,-.699,.514,-.158,1.311,-.305),(1.21,-1.614),(-1.48,-1.773),()],dark)
   if bloom:
    x=.344-.15*bloom
    y=-.796+.649*bloom
    v.flower(x,y,.5*bloom,R,C,144.+41.*bloom)
   v.curve([(-.931,.185),(-.742,.811,.258,1.092,.81,.332),(.523,.99,-.673,1.188,-.931,.185)],WH)
  with v.at(-.436+.06*shin,-.421-.046*tip,.836,38.-.33*angle):
   v.oval(0.,0.,.315,.615,WH)
  v.dot(-.673+.059*shin,.027,.078,WH)
def trail(v,t):
 r=S(t,200.389,200.552)
 b=1.-S(t,201.229,201.457)
 if not r or not b:return
 cap=anchor(t)
 s=np.linspace(0.,1.,52)
 route=np.interp(amount(t)[0]*s,*channel())
 route+=(cap+1.91j-route[0])*(1.-smooth(s,0.,.39))
 route+=(raw(t)-route[-1])*smooth(s,.44,1.)
 path=mapping(route,t)
 D=np.gradient(path)
 normal=1j*D/np.maximum(1.e-7,abs(D))
 h=(.87+1.09*np.cos(s*8.-.13)**2+2.76*s**7)
 h*=(.82+.18*S(t,200.544,201.13))*r
 w=1.-.37*smooth(t,200.646,201.113)*smooth(s,.84,.16)
 h*=1.-S(t,200.637,200.96)*smooth(s,.651,.053)
 h+=.37*S(t,200.69,201.06)*smooth(s,.204,.298)*smooth(s,.655,.31)
 edge=h*normal*w
 def band(l,r,c,a):
  v.poly([xy(p)for p in np.r_[path+edge*l,(path+edge*r)[::-1]]],c,0,a*b,True)
 band(-.496,1.18,J,.899)
 band(-1.209,.107,WH,.971)
def onface(v,t):
 rim(v,t)
 rim(v,t,False)
 trail(v,t)

def hang(t):
 return keys(t,((201.184,-12.,441.),(CONTACT,10.41,293.),(201.288,17.77,0.),
  (201.346,13.71,0.),(201.411,16.47,20.),(201.487,18.98,87.),
  (BREAK,TETHER,161.)))
def head(t):
 # Continue the incoming tangent round the bend. Settle to the
 # plumb line in world space, independently of her head angle.
 z=bh.mark(raw(t),t)
 h=bh.mark(JAW,t)+hang(t)*1.j
 a=event(t,201.204,.149)
 b=event(t,201.353,.086)
 return lerp(z,h,S(t,201.203,201.253))-3.29*a+1.14*b
def stretch(t):
 handoff=S(t,201.181,201.268)
 angle=0.
 if t>200.457 and handoff<1.:
  back=amount(t)[0]-.00572
  below=np.interp(back,*channel())
  above=anchor(t)+1.8j
  older=lerp(above,below,S(back,-.00371,.00293))
  tangent=bh.mark(raw(t),t)-bh.mark(older,t)
  angle=degrees(phase((tangent+.059j)/1j))*S(t,200.457,200.573)*(1.-handoff)
 h=S(t,199.735,200.43)
 press=S(t,200.135,200.453)
 r=10.43*h+(R0-10.43)*press
 ratio=.603+.429*press+amount(t)[1]*1.21
 tip=.429*S(t,200.432,200.634)*(1.-S(t,201.019,201.252))
 a=keys(t,((201.158,1.23,0.),(201.27,1.164,0.),(201.363,.935,0.),
    (201.426,1.015,.23),(201.469,1.016,0.),(BREAK,1.211,1.03)))
 ratio=lerp(ratio,a,handoff)
 tip+=.149*event(t,201.209,.203)+.165*S(t,201.316,BREAK)+.237*event(t,201.312,.233)
 contrast=S(t,201.215,201.532)
 return r,ratio,angle,tip,contrast,sin(16.*t)
def neck(v,t):
 k=S(t,201.2,201.267)
 weight=1.-S(t,201.294,201.39)
 if k<.001 or weight<=0.:return
 q=bh.mark(JAW,t)
 z=head(t)
 # Both ends remain wet. Narrow the bridge before the tip is free.
 e=S(t,201.294,201.411)
 width=k*(3.65-1.43*e)
 nw=width*(1.-e)
 length=abs(z-q)
 dx=(z-q).real
 h=length*.396
 with v.at(*xy(q)):
  v.curve([(-width,0.),(-nw,h*.76,-nw,h,-width*.87+dx,length*.762),
   (width*.87+dx,length*.762),(nw,h,nw,h*.76,width,0.),()],mix(INKS[1],U,S(t,201.215,201.532)),0.,weight)
  v.oval(0.,.21,width*1.935,width*.685,INKS[1],weight)

# The view starts to close in as soon as the bead comes clear. At maximum
# magnification the small reversed flower can be read even on a phone.
NEAR=1.847
def radius(t):
 return R0*MAG*lerp(1.,NEAR,S(t,BREAK,LAND-.031))
def ringing(t):
 tau=max(0.,t-BREAK)
 return 1.+exp(-9.1*tau)*(.211*cos(44.3*tau)+.07*sin(44.3*tau))
V0=161.*MAG
G=2.*(WATER-HOME.imag-radius(LAND)*ringing(LAND)-V0*(LAND-BREAK))/(LAND-BREAK)**2
def flight(t):
 dt=t-BREAK
 return HOME+1.j*(V0*dt+.5*G*dt*dt)
def free(v,t):
 if t>LAND+.066:return
 k=1.-S(t,LAND+.006,LAND+.066)
 if k>0:
  tail=.165*(1.-S(t,BREAK,BREAK+.041))
  bead(v,flight(t),radius(t)*k,ringing(t),0.,tail,1.,sin(16.*t),S(t,BREAK,LAND-.081))
