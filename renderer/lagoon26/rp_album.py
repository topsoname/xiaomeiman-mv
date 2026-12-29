"""One exposure is missing. Keep the print in the girl's fingers in the same
light as both its neighbours, then let the camera settle for the paw print."""
from paper import *
from graphics import corners
from indicate import keys
from brises import wash
from rp_room import lightmap,quad
from rp_tint import gradient,field,brush
import lastslot as slot
import imprint as mark
from prints import sheet3d
from silver import perspective

def angle(u):
 # The lens slows as the tips of the toes reach the emulsion. The
 # remaining movement on impact comes from the paper sliding on the desk.
 return keys(u,((-.015,5.,.0),(.44,1.522,-10.18),(.718,-.871,-4.741),
          (.873,-1.21,-.676),(1.015,-1.332,-1.201),(1.426,-3.13,-4.52),
          (1.692,-3.68,.0)))

@lightmap
def desk(v,k):
 v.all(mix(mix(mix(C,L,S(k,.0,.464)),U,S(k,.196,.781)),N,S(k,.499,1.)))
 if k>.003:
  field(v,520.,424.,1577.,1184.,mix(C,0xff476bad,S(k,.58,.933)),.483*k)
  field(v,1178.,494.,938.,1171.,0xff668df0,.105*k)
  with v.at():
   gradient(v,(951.,429.),(976.,1141.),[op(D,.0),op(D,.472*S(k,.71,1.))])

def table(v,t):
 if t<95.18:slot.under(v,t);return
 # Keep a little reflected blue on the dark side of the desk.
 k=S(t,95.18,96.656)
 desk(v,k)
 if t<95.627:
  with wash(v,1.-S(t,95.044,95.627)):
   slot.glints(v,960,489,1810,808,18,R,98,1.46)

def width(t):
 # Start off-axis: her face sits left of the centre line. The right edge
 # leaves the tram visible until the sheet actually moves in front of it.
 w,down,up=slot.carrier(t)
 crop=239.*(1.-S(t,95.352,96.296))
 return -w,w-crop,down,up

def stock(v,t,u,weight=.0):
 l,r,down,up=width(t)
 sx,sy=r-l+84.,914.+down+up
 x,y=.5*(l+r),.5*(down-up)
 k=S(t,95.264,96.174)
 if k>.001:
  spread=lerp(22.,6.,S(t,95.791,96.309))-2.7*weight
  p=[(x+j*sx*.5,y+i*sy*.5)for j,i in ((-1,-1),(1,-1),(1,1),(-1,1))]
  quad(v,p,spread*.87,spread,0xff091831,.237*k,8.11-4.*weight)
  quad(v,p,spread*.463,spread*.62,D,.324*k,1.2)
 v.sq(x,y,sx,sy,C,3.)
 v.sq(x,y,sx,sy,N,3.,.926*k,3.)
 if k>.018:
  v.line(l-39.,y-.5*sy+5.,r+38.,y-.5*sy+5.,WH,4.3,k*.76)
  v.line(l-39.,y+.5*sy-4.,r+38.,y+.5*sy-4.,0xffdf9d7c,4.1,k*.468)
 with v.at(.0,down):
  m=S(t,95.772,96.228)
  v.latin('07',l+45.,396.,37.,N,'mono',.12,m)
  v.line(131.+l,395.,r-118.,395.,N,3.,m)
  v.flower(r-47.,395.,32.*m,R,C,32.*u)

def blank(v,t,strength):
 # Reflections belong to the film, not to the camera. Keep the four
 # inside corners aligned even as the thumb knocks the edge of the paper.
 if strength>.003:
  with v.at():
   v.clip(-373.,-416.,746.,746.,1.)
   gradient(v,(-254.,-449.),(218.,399.),[op(WH,.392*strength),op(L,0.),op(0xff5782c7,.277*strength)],[.0,.484,1.])
   v.sq(0.,-43.,746.,746.,N,1.,strength*.163,7.4)
 a=S(t,96.339,96.637)
 if a>.001:
  focus=S(t,97.106,97.526)*S(t,98.061,97.708)
  corners(v,0.,-43.,602.-18.*focus,602.-18.*focus,N,66.,6.,a,a)

def image(v,t):
 l,r,down,up=width(t)
 z=S(t,95.291,95.966)
 with v.at():
  v.clip(l,-416.-up,r-l,746.+down+up,1.)
  # Hold one continuous warm shape. As the picture comes into view,
  # the rim of the sun is the edge of the emulsion on all four sides.
  d=2.*(481.+42.*res(t,94.785,96.72))/.94
  x0=lerp(-101.06383,.5*(l+r),z)
  y0=lerp(36.1702,-43.+.5*(down-up),z)
  w=lerp(d,r-l,z);h=lerp(d,746.+down+up,z)
  # Land the lower edge first. A rectangular clip must not slice the
  # last two rounded corners off as the sheet comes up from below.
  left=max(l,x0-w*.5);right=min(r,x0+w*.5)
  top=max(-416.-up,y0-h*.5);bottom=min(330.+down,y0+h*.5)
  x0=.5*(left+right);y0=.5*(bottom+top)
  w=right-left;h=bottom-top
  radius=lerp(.5*d,.86,S(t,95.291,95.982))
  v.sq(x0,y0,w,h,P,radius)
  with v.at():
   v.clip(x0-w*.5,y0-h*.5,w,h,radius)
   gradient(v,(x0+41.,y0-.5*h),(x0-75.,y0+.49*h),
     [op(C,.25),op(P,.0),op(0xfffe873d,.252)],[.0,.497,1.])
  x,y,h,a=slot.portrait(t)
  v.art('print',x,y,h,.5,1,a)
  if t>96.239:
   hit=S(t,96.239,96.702)
   # Sky caught by the hand-held negative opens into a fresh plate.
   v.all(C,.627*S(t,96.299,96.508))
   x=lerp(-948.,1057.,hit)
   with v.at(0.,-43.,1.,17.):
    gradient(v,(x-463.,0.),(x+355.,0.),[L,L,C,op(C,0.)],[.0,.211,.569,1.])
   v.all(L,S(t,96.557,96.706))
 if t>96.326:blank(v,t,S(t,96.369,96.694))

def table_card(v,u,slip,show=True):
 t=v.t
 table(v,t)
 with v.at(959.,536.,.94,angle(u)):
  for i in (-1,1):
   params=(i*689.,42.,.91,i*11.,i*(-15.),0.)
   sheet3d(v,1 if i<0 else 3,*params)
   ps,_,_=perspective(*params,t)
   v.poly(ps,N,0.,.128+.036*event(u,.543,.71),True)
  with v.at(*slip):
   weight=sat((1.-slip[2])/.006)
   stock(v,t,u,weight)
   v.sq(0.,-43.,746.,746.,L,1.)
   blank(v,t,1.)
   if show:mark.stamp(v,u)
   mark.echo(v,u)
   mark.Foot(u).draw(v)

def inspect(v):
 t=v.t
 u=t-mark.ROOT
 if t>=96.706:return table_card(v,u,(0.,0.,1.,0.))
 spin=angle(u)*S(t,95.391,96.674)
 table(v,t)
 slot.groups(v)
 with v.at(959.,536.,.94,spin):
  if t>95.12:stock(v,t,u)
  image(v,t)

def install():
 slot.angle=mark.angle=angle
 slot.moment=inspect
 mark.layout=table_card
