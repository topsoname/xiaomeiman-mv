"""Little Full Moon, the dream at sea. Song time 163.01–181.66 s.

Coordinates refer to the 1920 design canvas. The characters retain their
original ink separations; the water, whale and snapshots move in world space.
There is no integration cache: frames can be rendered out of order.
"""
from graphics import *
from voyage_whale import Whale, rotation, bez
from voyage_photos import Print

# Two half-tones of the night and blue ink.
TWILIGHT=mix(N,U,.45)
DEEP=mix(N,U,.23)
PALE=mix(L,C,.53)

@lru_cache(24)
def noise(n,dim,seed):
 rng=rseed(seed)
 return tuple(tuple(rng.random() for i in range(dim)) for _ in range(n))

def room(x,y,avoid):
 if not avoid:return 1.
 return min(S(max(x1-x,x-x2,y1-y,y-y2),0,56) for x1,y1,x2,y2 in avoid)
def night(v,t,xshift=0,yshift=0,clr=C,amount=1,avoid=()):
 for i,(x,y,z,h) in enumerate(noise(88,4,46)):
  x=x*2280-180-xshift*(.15+z*.76)
  y=y*1240-280+yshift*(.25+z*.76)
  pulse=.65+.35*cos(h*31+t*(2.7+z))
  r=(1.6+z*3.1)*pulse
  if x<-30 or x>1950 or y<-40 or y>1130:continue
  a=amount*room(x,y,avoid)
  if i%6==1:v.star(x,y,4*r,clr,a,h*13,1.3)
  else:v.dot(x,y,r,clr,a*(.44+.56*h))

def moon(v,x,y,r,t,glow=1,clear=0.):
 v.dot(x,y,1.07*r,C,.11*glow)
 v.arc(x,y,1.127*r,13+9*t,133,C,1.6,.59*glow)
 v.arc(x,y,1.127*r,173+9*t+clear,81-clear,C,1.6,.59*glow)
 v.dot(*pt(x,y,1.127*r,148+9*t),3.4,P,glow)
 v.dot(x,y,r,C)

def pool(v,t,sea_y,sx=945,swell=0,drift=0,shelter=None,end=1490):
 """Specular path below the moon on a moving plane of water."""
 c=mix(DEEP,U,swell*.73);sky=mix(J,L,swell)
 v.box(-60,sea_y,2040,1400,c)
 # Let the bright strip end in her silhouette so the line behind
 # the kitten's whiskers and scarf is a quiet change of tone.
 v.line(-60,sea_y,end if shelter else 2000,sea_y,J,3)
 for i,(a,b,h,z) in enumerate(noise(82,4,503)):
  d=b*b
  x=(a*2540-t*(27+31*b)-drift*d)%2540-310
  y=sea_y+11+824*d+7*d*sin(h*22+t*4)
  if y>1120 or x<-160 or x>2080:continue
  w=(28+173*d)*(.5+h)*(.68+.32*sin(t*2.7+z*30))
  a=shelter(x,y,w) if shelter else 1.
  v.bar(x,y,w,0,N if i%7==0 else sky,2+5*d,(.37 if i%5 else .68)*a)
 for i,(a,b,h,z) in enumerate(noise(71,4,816)):
  d=b**1.6; k=.13+.87*(.5+.5*sin(t*(2.2+h*1.6)+a*29))
  x=sx+(a-.5)*(320+413*d)+33*sin(z*25+t*1.8)-drift*d*.31
  y=sea_y+8+768*d+6*d*sin(t*3+h)
  if y>1110:continue
  w=(31+68*z+125*d)*k
  a=shelter(x,y,w) if shelter else 1.
  v.bar(x,y,w,0,C if i%5 else P,2+5*d,(.54+.46*k)*a)
  if i%8==3:v.star(x,y,k*16,C,a,0,1.4)

def headland(v,u,f,horizon):
 # The camera returns to the little red lighthouse on the headland.
 beacon=173-21*f
 with v.at(0,horizon):
  v.curve([(0,-22),(63,-25,100,-63,175,-58),(318,-47,338,-28,497,-21),
     (527,-14,546,-3,574,1),(-10,4)],DEEP)
  a=.416
  k=cos(2.07*u-.45)
  y=-42.-173*a
  v.poly([(beacon,y-3),(beacon-164*k,y-11),(beacon-164*k,y+22),(beacon,y+2)],C,0,.12)
  with v.at():
   v.clip(beacon-47,-207,118,176)
   coast(v,beacon,-42,a,DEEP,L,R)
  v.star(beacon,y,8.+10.*(1.-k*k),P,.86,21*u)
  for x,y in ((57,-20),(118,-38),(125,-38),(191,-39),(251,-28),(287,-20),(332,-17)):
   v.sq(x-14*f,y,4,4,P)

def mirror_lights(v,u,f,horizon):
 beacon=173-21*f
 for i in range(8):
  x=beacon+sin(i*7.79+u*3.72)*(.5+4.*i)
  v.bar(x,horizon+6.+6.4*i+i*i*.91,11.+21.*i/7.,0,R if i in (1,3) else L,2.2+i*.33,
        .43+.27*sin(4.5*u+3.65*i))

def ferry_moon(v,u,horizon):
 # A sliver of spray stitches the returning ferry to the horizon.
 x0=785-50*u
 h0=horizon+8.-3*sin(2.95*u)
 boat(v,x0,h0,.32,C,D,R)
 v.bar(x0+19,h0,99,0,C,2.2,.88)
 v.bar(x0+34,h0+4,54,0,L,2.9,.53)
 v.bar(x0+95,h0,32,0,L,2.,.66)

def answer(v):
 v.sing('danswer',270,166,100,C,'m650',1.11,stop=2,how='rise')
 v.sing('danswer',461,323,147,C,'m900',1.08,start=2,stop=6,how='bloom',accent=P)
 v.sing('danswer',515,472,90,C,'m650',1.13,start=6,stop=9,how='track')


def pier(v,u,d,p):
 if v.t<163.343:
  from homewater import arrive
  arrive(v)
  return
 if v.t>=165.672:
  from soundings import cross
  cross(v)
  return
 import wharf
 import wavelet as meteor
 v.all(D)
 f=.57*p+.43*sc(p)
 horizon=660-45*f
 xm,ym,r=1056-24*f,315-32*f,166+3*f
 night(v,u,59*f,-57*f,avoid=((93,71,795,622),(818,50,1210,553),(1178,512,1381,661)))
 moon(v,xm,ym,r,u)
 headland(v,u,f,horizon)
 # Suppress glints behind the feet and let the mirror of the star
 # travel down its own lane through the much wider reflection of the moon.
 def shelter(x,y,w):
  x1=1.-.97*S(x+.34*w,1070.-61*f,1290.-56*f)
  x2=1.-.95*event(u,1.659,1.92)*(1.-S(abs(x-824.)-.3*w,51.,157.))
  return x1*x2
 pool(v,u,horizon,xm,drift=f*266,shelter=shelter)
 mirror_lights(v,u,f,horizon)
 ferry_moon(v,u,horizon)
 meteor.crossing(v,u,xm,ym,r)
 meteor.circles(v,u,horizon)
 k=1570./(1660.-259.*f)
 x,y=960.+(619.-156.*f)*k,horizon+94.*k
 wharf.sit(v,x,y,825.*k,u,'dusk',horizon,1570,(-226,1760),covered=True)
 answer(v)

def swim_pose(v,u):
 p=sat(u/3.25)
 depth=S(u,.25,2.34)
 x=935-172*depth-419*p**5-140*event(u,.30,2.51)
 # The lowermost stroke of blush clears the moving crest on the syllable.
 y=1315-791*out(u/1.63)+31*sin(u*3)+58*sc(p)
 y+=62.6550092*(1.-S(u,.37,1.11))
 k=1+.30*depth+.47*p**5
 return Whale(v,x,y,k,u*.70+.02,-16+35*sc(p),-7-8*sin(pi*p),30-32*S(p,.06,1),1620,
              scull=.139*event(u,.936,1.856))

@lru_cache(40)
def jet_origin(t):
 # Evaluate at the emission frame. Once detached, a drop carries some
 # tangential velocity and can no longer follow a change in the whale's course.
 x,y,_=swim_pose(None,t).crown(-147)
 a,b,_=swim_pose(None,t-.025).crown(-147)
 return x,y,(x-a)*40,(y-b)*40

def plume(v,t):
 from breathingsea import breeze
 breeze(v,t)

def blossom(v,x,y,r,spin,tip=None):
 for j in range(3):
  X,Y=pt(x,y,r*1.48,spin+120*j)
  a=1 if tip is None else S(hypot(X-tip[0],Y-tip[1]),28,60)
  v.star(X,Y,r*(.14+.09*cos(radians(spin)+j)),P,a,9,1.2)
 v.flower(x,y,r*1.106,C,C,spin)
 v.flower(x,y,r,R,C,spin)

def swim(v,u,d,p):
 from vernal import FIRST,cross as lift
 if u-3.25>FIRST:return lift(v,u-3.25)
 from soundings import cross
 cross(v)
 plume(v,u)
 # A petal leaves the blowhole on the breath. Match the key color, position,
 # radius and first derivative across the edit to the outstretched hand.
 if u>1.42:
  from breathingsea import flower
  q,r,spin=flower(u)
  blossom(v,q.real,q.imag,r,spin)
 v.sing('danswer',1578+22*p,251,224,C,'m900',start=9,stop=10,how='rise',lead=.139,amplitude=.78)
 v.sing('danswer',1701-12*p,549,224,P,'m900',start=10,how='rise',lead=.15,amplitude=.78)

def reach_pose(u):
 from offering import reach
 return reach(u)[:3]

def reach(v,u,d,p):
 from vernal import LAST,cross as lift
 if u<LAST:return lift(v,u)
 if u>2.04:
  from eclipse import passage
  return passage(v,u-2.4)
 reaching(v,u,d,p)
def reaching(v,u,d,p,sky=False):
 bg=mix(DEEP,U,.52+sc(p)*.48)
 v.all(bg)
 avoid=((151,231,808,839),)
 import pollen
 pollen.constellation(v,u,p,avoid)
 # A large moon gives the profile a clean, bright edge.
 r=401+86*p
 moon(v,1412-54*p,588-177*p,r,u,.72,26.)
 import offering
 tr,tip,flower,arm=offering.reach(u)
 offering.cel(v,arm,tr)
 if not sky:offering.petal(v,u,tip,flower)
 pollen.spray(v,u)
 # The first small pair is centered on 相. The last pair lands on 信.
 # As she lets go, open the tracking only while the second letter arrives.
 affirm(v,u,1.-S(u,2.309,2.402) if sky else 1.)
def affirm(v,u,hold):
 color=(mix(C,P,event(u,.746,.516)),mix(C,P,event(u,1.138,.428)))
 gap=1.054+.053*S(u,.983,1.382)
 v.sing('believe',316.,325.,109.,C,'m650',1.177,stop=2,how='rise',a=hold,amplitude=.683)
 v.sing('believe',444.,533.,237.,color,'m900',gap,start=2,stop=4,
        how='rise',a=hold,amplitude=.416,lead=(.155,.169))
 v.sing('believe',572.,752.,116.,C,'m650',1.189,start=4,how='rise',a=hold,amplitude=.611,pace=.934)

def daybreak(v,u,p,disk=None):
 """Successive banks of cloud roll over a curved horizon."""
 v.all(mix(U,mix(U,J,.58),S(p,.21,1)))
 night(v,u,-190*p,58*p,amount=.75-.56*p,avoid=((143,52,561,273),(1152,46,1830,275)))
 if disk is None:moon(v,938-18*p,415+28*p,349,u,.64)
 else:moon(v,*disk[:3],u,disk[3])
 # Distant curved bank. Two planes of clouds have different angular velocities.
 for j,(speed,clr,rd) in enumerate(((7.7,L,2110),(14,C,2000))):
  v.dot(960,2826,rd,clr)
  for i in range(-5,6):
   ang=-90+i*11.8+p*speed
   xx,yy=pt(960,2826,rd-22+29*sin(i*1.6+j),ang)
   if -470<xx<2410:
    with v.at(xx,yy,1,90+ang):
     cloud(v,0,0,606+125*cos(i*2.4+j),clr)
 for i in range(3):
  xx=56+188*i+154*p
  gull(v,xx,638-123*p-89*sin(i*.93),61-i*14,u+i*.55,C,5*cos(i*.8+u))

def pierce(v,u,d,p):
 from eclipse import passage
 passage(v,u)

def flight(v,u,d,p):
 if u<.91:
  from eclipse import passage
  return passage(v,u+1.6)
 openair(v,u,p)
def openair(v,u,p,ready=True,disk=None):
 daybreak(v,u,p,disk)
 # As the camera exits the photos the two friends have found a new pier.
 from windflower import sailing,point,scatter,passing
 q=sailing(v,u)
 # A trail of motes follows the tail in the far plane.
 for j,(xx,yy,h,z) in enumerate(noise(24,4,47)):
  X,Y=q.one(354+81*xx,0,41)
  a=(h+p*1.4)%1
  X+=a*798;Y+=a*(111+272*yy)-83*sin(h*18+u+a*2)
  r=sin(pi*a)*(3+z*6)
  if j%5:v.dot(X,Y,r,C)
  else:v.star(X,Y,2.73*r,P,1,u*22,1.23)
 q.draw()
 from rideleg import sit
 # The fingertip overlaps the red petal where the two actually meet.
 if ready and u<1.805:scatter(v,u,*point(q,u))
 sit(v,q,u)
 # The nearest clouds and the harbour print fly by the lens.
 cloud(v,-390+1043*p,1199,845,PALE)
 cloud(v,1250+1399*p,1228,1046,PALE)
 if not ready:return
 passing(v,u-3.03,PALE,mix(L,PALE,.37))
 if u>1.965:carry_card(v,u-3.03,(u-3.03)/3.10)
 if u>=1.805:scatter(v,u,*point(q,u))
 airborne(v,u)
def airborne(v,u):
 hold=1-S(u,2.511,2.767)
 v.sing('world',333,166,124,C,'m650',1.12,start=4,stop=6,how='track',a=hold)
 v.sing('world',1502,166,144,C,'m900',1.1,start=6,how='track',accent=P,a=hold)

def card_pose(u,p):
 if u<0.:
  # Continue backwards into the previous shot. Scene position, velocity,
  # yaw, tilt, spin and footprint must agree on BOTH sides of the splice.
  from indicate import keys
  t=max(u,-1.065)
  vx=-49*3/(.41*3.10)+26-141/.82
  x=keys(t,((-1.065,1911.,-2010.),(-.36,732.,-1324.),(0.,458.,vx)))
  y=keys(t,((-1.065,930.,-1094.),(-.36,279.,-870.),(0.,79.,-93/.82)))
  z=keys(t,((-1.065,1740.,-632.),(0.,1185.,-270/(3.10*.36))))
  yaw=keys(t,((-1.065,44.,-17.),(0.,24*cos(1.8),-24*sin(1.8))))
  tilt=keys(t,((-1.065,18.,-7.),(-.25,2.15,0.),(0.,5.,19.2)))
  roll=keys(t,((-1.065,22.,-14.),(0.,-12.,0.)))
  return Print(0,x,y,z,480,yaw,tilt,roll)
 # An instantaneous change of slope at impact, followed by a damped
 # response. The second syllable lands under the settling card.
 from pounce import LAND
 hit=LAND+.019
 dt=max(0,u-hit)
 load=(1-exp(-7.85*dt)*(cos(13*dt)+.32*sin(13*dt)))*(1-S(u,2.975,3.42))
 echo=event(u,2.825,.33)
 approach=1-arrive(u,0,.82)
 z=1185-90*out(p/.36)+77*sc(p)
 x=411-49*out(p/.41)+13*sin(u*2)+47*approach
 y=48-43*sc(p)+31*approach+56*load+12*echo+10*event(u,.206,.30)
 yaw=24*cos(u+1.8);tilt=5+12*sin(u*1.6)
 roll=-12+17*S(p,.06,.72)+4.6*load+1.9*echo
 return Print(0,x,y,z,480,yaw,tilt,roll)

def carry_card(v,u,p):
 from tender import develop
 card=card_pose(u,p)
 develop(v,card,u)
 return card

def fall(v,u,d,p):
 v.all(mix(L,PALE,.37+.63*sc(p)))
 if u>2.904:unfold(v,u-3.10,.0)
 card=carry_card(v,u,p)
 import pinwheel,ballast
 pinwheel.draw(v,u,card)
 ballast.words(v,u)
 if u>3.064:up(v)
def swept(u,p):
 # A shallow ellipse. The picture of the cat descends as she winds up,
 # yielding the centre to her feet during the actual turn.
 turn=.55*p+.45*S(u,.66,1.924)
 size=218
 for j,(index,x0,x1,y0,y1,span0,span1,depth0,depth1) in enumerate([
  (5,188,580,155,151,166,158,1610,1990),
  (4,1334,1712,140,149,140,165,1980,1574),
  (3,566,190,901,881,177,197,1475,1244),
  (0,1695,1377,904,900,211,178,1292,1435)]):
  v=turn+.029*sin(p*pi)*sin(j*2.6)
  z=lerp(depth0,depth1,v)
  x=lerp(x0,x1,v)
  y=lerp(y0,y1,v)+(16 if j>=2 else -13)*sin(pi*v)
  width=lerp(span0,span1,v)
  yaw=degrees(atan2(960-x,1380))*.61+17*cos(v*4.04+2.27*j)
  pitch=-degrees(atan2(540-y,1380))*.48+11*sin(j+3.5*v)
  rot=2+16*sin(3.4*v+j*1.66)
  if j==3:
   follow=S(u,.0,.653)
   age=3.1+.175*(1.-exp(-u/.175))
   final=card_pose(age,age/3.1)
   X0,Y0=final.point()
   z=lerp(final.z,z,follow)
   x=lerp(X0,x,follow)+46*event(u,0,.71)
   y=lerp(Y0,y,S(u,.01,.618))
   width=lerp(480.*1380/final.z,width,S(u,0.,.596))
   yaw=lerp(final.yaw,yaw,follow)
   pitch=lerp(final.pitch,pitch,follow)
   rot=lerp(final.roll,rot,follow)
  else:
   # The edges of the other three prints enter on different frames.
   wait=(.018,.166,.308)[j]
   ease=1.-S(u,wait,wait+.563)
   x+=(-74.,101.,87.)[j]*ease
   y+=(-328.,-321.,371.)[j]*ease
   rot+=(17.,-24.,13.)[j]*ease
   yaw+=(-17.,24.,21.)[j]*ease
   pitch+=(21.,-19.,15.)[j]*ease
  if u>1.915:
   # The photographs overshoot the frame along their own tangents. A
   # three-quarter view keeps the print readable as it drifts away.
   exit=(1.919,1.945,1.965,1.937)[j]
   g=S(u,exit,exit+(.333,.311,.297,.315)[j])
   x+=(-157.,294.,-391.,-184.)[j]*g
   y+=(-368.,-161.,92.,375.)[j]*g
   yaw+=(17.,-22.,-19.,13.)[j]*g
   pitch+=(-28.,16.,19.,-21.)[j]*g
   rot+=(-17.,19.,24.,22.)[j]*g
  yield Print(index,(x-960)*z/1380,(y-540)*z/1380,z,width*z/1380,yaw,pitch,rot,
              footprint=(.42,.47,.56,1.17)[j]),width
def unfold(v,u,p):
 from ballast import opening
 x,y,size,roll=opening(u)
 with v.at(x,y,size,roll):
  v.c.translate(-961.,-526.)
  sunlight(v,u,p)
def sunlight(v,u,p):
 sunx,suny=961,526
 scale=310+68*out(p/.53)-18*sc(p)
 v.dot(sunx,suny,scale,R)
 trim(v,u,p,sunx,suny,scale)
 from turning import draw
 draw(v)
def trim(v,u,p,sunx,suny,scale,amount=1.):
 # Short concentric strokes mark the spin, leaving face and toes clear.
 for j,(a0,span,delta) in enumerate([(143,39,11),(311,18,7)]):
  start=a0+delta*(p-.5)
  v.arc(sunx,suny,scale+17,start,span,R,2.4,.72*S(u,.194,.527)*amount)
  v.arc(sunx,suny,scale+27,start+9,span*.52,R,1.9,.46*event(u,.53,1.62)*amount)
def up(v,alpha=1.):
 v.sing('spin',302,387,102,N,'m650',1.07,stop=2,how='rise',lead=.145,amplitude=.562,a=alpha)
def revolve(v,u,d,p):
 if u>1.915:
  from shorefocus import towards
  return towards(v,v.t-181.666)
 v.all(mix(PALE,C,S(u,0,.353)))
 unfold(v,u,p)
 finery(v,u,p)
def finery(v,u,p):
 for i,(x,y,phase) in enumerate([(547,309,.08),(109,706,.44),(78,413,.16),
      (1387,688,.29),(1793,325,.02),(1366,285,.23),(1842,726,.68),(557,718,.58)]):
  X=x+29*sin(4.11*p+phase*tau)
  Y=y+21*cos(5.25*p+phase*tau)
  k=(1+.19*sin(3.2*u+4.75*i))*(S(u,.53,.77) if i in (3,5,6) else S(u,.107+.021*(i%3),.39+.021*(i%3)))
  k*=1.-S(u,1.94+.018*(i%4),2.104+.018*(i%4))
  if i in (0,3,4):v.flower(X,Y,(23 if i!=3 else 27)*k,R,C,49*p+i*72)
  else:v.star(X,Y,15.4*k,N if i%3 else R,1,43*p+i*36,1.17)
 for card,width in swept(u,p):
  if card.n==0:
   from tender import live
   live(v,3.10,card)
  else:card.draw(v)
 if u<.087:
  from ballast import words
  words(v,u+3.10)
 if u<=2.184:
  aa=S(u,1.956,2.141)
  bb=S(u,1.999,2.165)
  with v.at(-43.*aa,0.):
   up(v,1.-aa)
  v.sing('spin',338-48.*bb,583,132,N,'m900',1.09,start=2,stop=5,how='float',a=1.-bb)
 for j in range(2):
  a=arrive(v.t,Q['spin'][1][5+j]-.13,.51)
  e=S(u,2.109+.031*j,2.245+.031*j)
  v.sing('spin',1498+195*j+53.*e,461+134*j,193,R,'m900',start=5+j,stop=6+j,r=-59*(1-a)+7-16*j+5.*e,how='bloom',a=1.-e)

def register():
 from cut import cue
 cue(163.01,'cut',.4,'月下的两个人')(pier)
 cue(166.14,'cut',.4,'答案，是一条鲸鱼')(swim)
 cue(169.39,'cut',.4,'伸手够一朵星光')(reach)
 cue(171.79,'cut',.4,'穿过每一张相片')(pierce)
 cue(173.39,'cut',.4,'鲸背上的新世界')(flight)
 cue(176.42,'cut',.4,'沉甸甸的猫')(fall)
 cue(179.52,'cut',.4,'旋转的清晨')(revolve)
