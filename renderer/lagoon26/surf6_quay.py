"""The boards lead gently toward the horizon. The sun is behind the
body, so its shadow narrows at the back of the pier, under the plate."""
from paper import *
from relay import tint,pool
import shorefocus as shore
from surf6_glass import ramp,START,END,MARK,advance
def deck(v,u,r):
 settle=S(u,.312,.551)
 # In the long shot the lens projects below the plate by almost 30 px.
 # The two shadows cannot have the same footprint or the same depth.
 with v.at():
  v.clip(-1.,877.,1922.,205.)
  v.box(-1.,876.,1922.,209.,N)
  ramp(v,0.,879.,1920.,201.,[(0.,877.),(0.,1080.)],
   [tint(0xff4777ba,.362),tint(0xff36549a,.419),tint(0xff1d3e7a,.182)],
   [.0,.327,1.])
  v.box(0.,877.,1920.,9.,D)
  v.box(0.,886.,1920.,3.3,C,a=.753)
  v.line(.0,896.,1920.,896.,L,1.8,.294)
  # A few paired edges, turned towards the same point on the horizon
  # as the lighthouse. Stagger the far ends to avoid a fence effect.
  for i in range(-10,10):
   foot=1038.+141.*i+74.*(1.-r)
   xp=989.
   def at(y):return xp+(foot-xp)*(y-739.)/162.
   y=897.4
   q=at(y)
   x=at(1085.)
   xn=at(1080.)+4.18
   v.poly([(q,y),(q+2.46,y),(xn,1080.),(at(1080.),1080.)],D,a=.792)
   v.line(q+4.,y+.4,x+7.,1085.,L,1.83,.27)
   if i%3==1:
    yy=(985.,936.,1021.)[i%5%3]
    l=at(yy)+5.
    r2=l+141.*(yy-739.)/162.-6.
    v.line(l,yy,r2,yy,D,2.3,.51)
    v.line(l+4.,yy+2.,r2,yy+2.,L,1.26,.22)
  # Moisture along the back edge catches a little of the sky, without
  # competing with the ferry or becoming a second row of waves.
  pool(v,1254.,880.,995.,101.,J,.227*settle)
  pool(v,433.,892.,417.,104.,J,.117)
  pool(v,923.,889.,177.,34.,P,.243*settle)
  for i in range(6):
   xx=870.+47.*sin(2.951*i)+7.*sin(u*.85+i)
   yy=890.+i*3.97
   v.bar(xx,yy,34.+23.*sin(i*4.602),.0,P,1.7,settle*(.318+.113*sin(u*1.62+i)))
  # Gentle contact, not a floating ellipse. The airy light on the wooden
  # board is occluded under the lower edge of the enamel and the glass.
  if settle>.001:
   k=shore.camera_path(u)
   c=k.x
   # A diffuse reflection arrives before the metal edge, then resolves
   # into the sharp skirt of the shade once the two planes meet.
   a=484.*(1.-r)
   plate=k.y+181.*k.body-a
   glass=k.y+205.*k.lens-a
   near=S(plate,853.,901.)
   hold=S(glass,874.,929.)
   pool(v,c,917.,494.,85.,D,.54*settle*(1.-near))
   with v.at(c,902.,k.body/1.27):
    shadow=[(-436.,0.),(-421.,-8.,-289.,-12.,-138.,-13.),
      (367.,-13.),(411.,-13.,429.,-8.,433.,-2.),
      (513.,81.),(534.,107.,486.,127.,324.,122.),
      (-499.,121.),(-589.,119.,-605.,96.,-568.,74.),()]
    v.curve(shadow,D,a=.284*settle)
    pool(v,-11.,9.,531.,71.,D,.91*settle)
    with v.at(.0,.0,1.,k.roll*.594):
     v.oval(-2.,.0,866.,17.,0xff091837,.765*near)
    y=max(glass-902.,11.)
    v.oval(.0,y,316.,19.,0xff091837,.803*hold)
    v.oval(.0,y-1.,133.,11.,0xff040c24,.729*hold)
def sea(v,u,r=1.):
 original(v,u,r)
 if START<=v.t<MARK+.578:deck(v,u,r)
def install():
 global original
 if getattr(shore,'_surf6_quay',False):return
 shore._surf6_quay=True
 original=shore.seaside
 shore.seaside=sea
