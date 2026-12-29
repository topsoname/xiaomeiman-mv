"""A stitch from the dress shop leads to a small row of matching bows."""
from hankie import *
import mitten
from silkbows import Silk
from sunlace import fade
ZERO=120.184
HOOP=1383.+515.j
RADIUS=426.
SIZE=1.106
FLOWER=HOOP+449.*turn(-53.)

EYES=K(-.1,-.42,.136,-.497,.256,-.94,.491,-.946,.598,-.76,.778,-.745,.864,-.413,1.183,-.357,
   1.36,-.552,1.71,-.552,1.84,-.11)
LEVEL=K(-.217,.14,.121,.12,.259,.336,.451,.344,.607,.421,.77,.421,.897,.877,1.357,.933,1.67,.93,1.87,.32)
YAW=K(-.282,-6.,.116,-7.,.53,-22.,.839,-21.,1.129,-14.,1.597,-16.,1.773,-16.,2.023,-4.,2.288,-2.,2.666,-4.,3.8,-3.)
PITCH=K(-.31,-3.,.104,.0,.547,8.,.818,11.,1.197,16.,1.344,13.,1.711,20.,1.821,17.,2.068,-3.1,
  2.316,1.,2.667,-1.5,3.638,-2.)
BANK=K(-.1,6.1,.54,3.7,.863,3.9,1.318,5.45,1.772,.92,2.181,-8.4,2.474,-6.2,3.366,-7.21)
X=K(-.26,1389.,.11,1382.,.516,1360.,.809,1357.,1.246,1345.,1.659,1329.,1.837,1329.,
    2.176,1353.,2.45,1351.,2.928,1356.,3.764,1353.)
Y=K(-.197,486.,.325,472.,.829,469.,1.246,445.,1.663,478.,1.8,481.,2.076,446.,
    2.378,456.,2.711,452.,3.481,454.)
def expression(u):
 glimpse=breath(u,.07,.376,.695)
 lift=breath(u,.712,1.061,1.539)
 press=breath(u,1.308,1.669,1.94)
 smile=breath(u,1.734,2.109,2.536)
 cheer=S(u,1.713,2.028)
 wide=1.-.051*lift-.096*press
 left=wide*(1.-S(u,1.721,1.941))
 right=wide*(1.-S(u,1.754,1.96))
 mouth=.064*lift+.355*cheer+.211*smile-.089*S(u,2.535,3.326)
 # A glint on the rim catches her eye before she lifts her chin.
 caller=S(u,2.744,3.244)
 l=max(left,S(u,2.628,2.886))
 r=max(right,S(u,2.647,2.919))
 gaze=lerp(complex(1.057*EYES(u),LEVEL(u)*1.476),.752-1.062j,S(u,2.718,2.876))
 return Look(YAW(u)+24.61*caller,PITCH(u)-14.7*caller,BANK(u)-2.456*caller,l,r,gaze,mouth*(1.-.82*S(u,2.498,2.886)),
     -3.657*glimpse+3.12*press-2.13*smile,3.31*lift+3.34*smile,
     .77+.23*cheer,cheer*(1.-caller),.69*press+.72*smile-lift*.5+.17*caller,-.471*lift+.321*smile+.32*caller)

def cloth(g,u):
 raiseup=breath(u,.886,1.382,1.839)
 drop=breath(u,1.387,1.868,2.283)
 cheer=breath(u,1.895,2.352,2.903)
 r=complex(143.+.176*g.yaw,165.)*turn(.297*g.roll)
 return Cloth(r,-1.9+.137*g.roll,.593-.156*raiseup+.32*drop-.292*cheer,
   -.39*raiseup+.41*drop-.31*cheer,-.06+.32*drop-.55*cheer,
   -.42*raiseup+.59*drop-.62*cheer,.782,.685)

def bust(v,u):
 # Chest fur in one continuous curve from laid-back shoulder to chest.
 a=.76*S(u,.741,1.622)-.59*S(u,1.814,2.647)
 b=breath(u,1.633,2.125,2.633)
 c=cloth(expression(u),u)
 r=complex(X(u),Y(u))+SIZE*c.root
 x,y=xy(r)
 p=shape((1326.,521.),(1323.-7.*a,675.,1197.+35.*a,774.,1226.,980.),
     (1614.,996.),(1593.,846.,x+5.,y+39.,x-18.,y),
     (x-19.,y-38.,x-31.,y-84.,x-67.,y-168.),())
 ink(v,p,FUR,9.5)
 v.curve([(1422.,975.),(1411.,907.,1411.,802.,1441.-16.*b,744.),
    (1424.,788.,1418.,889.,1433.,970.),()],INK)
def arm(u):
 p=complex((X(u)-1351.)*.69,(Y(u)-464.)*.527)
 return mitten.Arm(mitten.pose(u,p))

def hoop(v,u):
 v.dot(*xy(HOOP),RADIUS+9.,INK)
 with v.at(*xy(HOOP)):
  v.disc(.0,.0,RADIUS)
  v.all(P)
  v.poly([(-422.,-488.),(-278.,-488.),(98.,491.),(-42.,491.)],C,.0,.25)
  v.poly([(-137.,-488.),(-67.,-488.),(309.,491.),(241.,491.)],C,.0,.25)
 # Stitches are evenly spaced around the embroidery hoop.
 for j in range(69):
  v.arc(*xy(HOOP),RADIUS+24.,j*360./69,2.56,R,4.43)

def display(v,u):
 z=complex(X(u),Y(u))
 with v.at():
  v.disc(*xy(HOOP),RADIUS+.05)
  bust(v,u)
 jewels(v,u)
 mitten.outline(v,arm(u))
 with v.at(*xy(z),SIZE):
  g=expression(u)
  c=cloth(g,u)
  tails(v,c);collar(v,c,.0j);knot(v,c)
  face=Head(g)
  face.show(v,8.23,False)
  for a,b,d,w in tips(face):stroke(v,a,b,d,w)
def tips(face):
 for j,(a,b,d,w)in enumerate(face.whiskers()):
  m=.87 if a.real>.0 else .945
  c=complex(.0,-21.64) if j==5 else .0j
  yield a,a+m*(b-a)+.47*c,a+m*(d-a)+c,w

def labels(v,u):
 v.sing('like',487.,308.,124.,INK,'m700',1.154,0,4,how='track',amplitude=.686)
 v.sing('like',241.,535.,118.,INK,'m700',1,4,5,how='hit',amplitude=.493)
 v.sing('like',567.,532.,221.,R,'m900',1.137,5,how='bloom',r=-4.37,amplitude=.59)
# Fabric starts to give when the leading pad arrives. The stitches
# and the central knot follow later than the edge of the loop.
fold=K(1.427,.0,1.492,.351,1.554,.697,1.614,.785,1.787,.931,1.997,.841,2.251,.864,2.717,.84,3.61,.781)
def bows(u):
 return [(398.,842.,7.,.98),(713.,795.,-11.,1.021),
          (1045.,805.+mitten.PUSH(u)*14.,-6.3+3.1*mitten.PUSH(u),1.175)]
def jewels(v,u):
 for i,(x,y,r,h)in enumerate(bows(u)):
  settle=(.039,.157,.31)[i]
  grip=S(u,settle,settle+.345)
  if grip<.002:continue
  see=breath(u,*((.178,.33,.696),(.419,.61,.926),(.653,.883,1.374))[i])
  dy=(4.8,6.,6.96)[i]*see
  # One pass of light across the chosen loop, settling into its knot.
  with v.at(x,y-dy,h*(1.+.053*see),r+(i-1)*1.92*see):
   silk=Silk((J,N,R)[i],i*.23-.3,.4+.346*see,.07-.114*see)
   if grip>.99999:silk.both(v,fold(u) if i==2 else .0)
   else:
    with fade(v,S(grip,.0,.499)):
     with v.at(.0,.0,.065+.935*grip,.0,.6+.4*grip):silk.both(v)

def shot(v,u):
 v.all(C)
 hoop(v,u)
 display(v,u)
 v.flower(*xy(FLOWER),51.,R,C,17.)
 labels(v,u)
