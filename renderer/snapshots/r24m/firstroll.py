"""Opening. A hairpin becomes the shutter. An unbroken 35 mm
register around the five petals becomes the first lens of the film.
"""
from graphics import *
from peepstage import dawn
from indicate import keys

ZERO=2.049
EARLY=3.928
LATE=4.978
def rise(u):
 return keys(u,((.0,33.,0.),(.18,10.,-320.),(.422,-194.,-821.),
    (.643,-281.,-68.),(.879,-289.,0.),(1.321,-278.,0.),(1.612,-291.,0.),
    (1.78,-272.,382.),(1.998,-67.,968.),(2.191,35.,.0)))
def stage(t,design=0):
 u=t-ZERO
 z=309./193.-(309./193.-1.048)*S(t,1.746,2.503)+(.194,.37,.0)[design]*S(t,3.865,4.59)
 lift=S(t,2.096,2.717)*(1.-S(t,3.732,4.145))
 tilt=-2.32*event(u,.143,.704)+1.33*event(u,1.34,.525)
 return z,540.+147.*lift,tilt

def sign(v,t):
 # Space around the flower remains clear until the lens has seated.
 r=.86+.14*pulse(t)
 k=fly(t,-.07,.71,1.23)
 v.dot(960.,540.,22.+5.*cos(v.b*tau),R)
 if t<.72:
  v.dot(960.,540.,49.+154.*arrive(t,-.02,.74),R,.91*(1-sc(t/.7)),3.)
  for j in range(4):v.star(*pt(960.,540.,149.+95.*ease(t/.72),45.+90.*j+32.*t),17.*(1.-sc(t/.72)),N)
 for i in range(3):
  a=t-.4-i*.38
  if 0<a<1.51:
   radius=98.+328.*arrive(a,0.,1.5)
   dim=1.-S(t,1.564,1.899)
   v.dot(960.,540.,radius,N,(1.-res(a,.0,1.51))*.62*dim,2. if i!=2 else 6.)
   for j in range(4):v.star(*pt(960.,540.,radius,90.*j-90.+55.*a),18.*sin(pi*a/1.51)*dim,R)
 corners(v,960.,540.,1440.-1020.*arrive(t,.3,1.1),920.-500.*arrive(t,.3,1.1),N,56.,4.,arrive(t,.35,.25)*(1.-S(t,1.26,1.526)))
 v.latin('35 MM',960.,908.,25.,N,'mono',.22,S(t,.849,1.184)*(1.-S(t,1.673,1.942)))
 return (68.+60.*fly(t,.33,.57,1.))*k*r

def case(v,t,u):
 # Keep the body behind the lens. Shoulder and button clear its
 # silhouette before the ears appear. The lamp is the final red mark.
 width=lerp(134.,324.,S(t,1.717,2.287))
 height=lerp(99.,190.5,S(t,1.774,2.227))
 f=S(t,1.841,2.314)
 if t<1.76:return
 v.sq(.0,.0,2.*width,2.*height,C,37.)
 with v.at():
  v.clip(-width,-height,2.*width,2.*height,37.)
  with v.at(width-324.,.0):
   v.sq(215.,-136.,111.,66.,N,8.)
   v.sq(214.,-136.,88.,41.,C,2.)
   v.sq(146.,-155.,13.,28.,N,3.)
  v.sq(.0,40.,2.*width,249.,N)
  with v.at(324.-width,.0):
   v.dot(-255.,-135.,20.*f,R)
   v.dot(-196.,-134.,12.*f,N)
   for j in range(4):v.sq(-261.+j*15.,33.,6.,128.,C,2.,.58)
 v.sq(.0,.0,2.*width,2.*height,N,37.,1.,13.)
 extension=S(t,2.151,2.347)
 if extension>.002:
  click=event(u,1.38,.42)
  v.sq(-223.,-194.+(-23.+click*11.)*extension,65.,28.*extension,R,7.)
  v.sq(-223.,-195.,85.,23.*extension,N,8.)
  v.sq(-110.,-190.-8.*extension,75.,25.*extension,N,5.)
  v.sq(239.,-190.-8.*extension,95.,25.*extension,N,7.)
  for j in range(5):v.line(-138.+j*14.,-190.-17.*extension,-138.+j*14.,-190.-6.*extension,C,2.,extension)

def mechanics(v,t,u):
 # The tripod sits still. There is one reaction in the head, and a
 # much smaller settle in the case as she notices the shutter.
 for s in (-1,1):
  f=S(t,1.826,2.84)
  l=286.+380.*f
  v.line(s*355.,0.,s*l,0.,N,2.95,f)
  v.dot(s*l,0.,9.1*f,R)
 if .046<u<2.209:
  with v.at():
   v.clip(-320.,-662.,660.,525.)
   with v.at(82.-7.*S(u,.881,1.213),rise(u),.917):dawn(u).draw(v)
 a=event(u,.604,.56)
 if a:heads(v,-32.,-459.,91.,R,-122.,a,9.)
 v.star(-222.,-274.,46.*event(u,1.207,.575),R,1,34.*u)

def optic(v,t,u,z,r):
 q=S(t,1.346,1.869)
 # Register marks are kept on the same physical line as the lens turns.
 spin=96.*S(t,1.092,1.94)+41.*S(u,.0,2.325)+74.*S(u,.515,1.218)
 k=.56-.53*event(u,1.38,.42)+.147*S(t,3.91,4.23)
 z0=z*193./300.
 if t>1.081:
  with v.at(.0,.0,193./300.,spin):
   f=S(t,1.403,1.935)
   size=arrive(t,1.081,.615)
   if t>1.56:v.dot(.0,.0,300.,C,S(t,1.56,1.73))
   v.arc(.0,.0,300.,.0,360.*size,N,5.95,1.-f)
   def register(color):
    for i in range(60):
     a=6.*i-1.22*spin
     hot=i%5==0
     grow=S(60.*size-i,.0,2.)
     if grow:v.line(*pt(.0,.0,279.-(32.1 if hot else 14.)*grow,a),
         *pt(.0,.0,279.,a),color,4.65 if hot else 2.52,grow)
   if f<1.:register(N)
   if f>.0001:
    with v.at():
     if f<1.:
      p=sk.Path()
      p.addArc(sk.Rect.MakeLTRB(-331.,-331.,331.,331.),-159.,360.*f)
      p.lineTo(.0,.0);p.close()
      v.clipshape(p)
     v.dot(.0,.0,268.5,N,1.,63.)
     v.dot(.0,.0,285.5,C,1.,4.)
     register(C)
     v.dot(*pt(.0,.0,263.,-88.),10.*S(t,1.61,1.85),R)
   band=S(t,1.556,2.001)
   if band>.0:
    radius=228.*(1.-band)
    v.dot(.0,.0,.5*(228.+radius),N,1.,228.-radius)
   v.dot(.0,.0,207.,C,.65*q,2.)
   v.dot(.0,.0,195.,C,q,6.)
   shut=S(t,1.693,2.124)
   if shut>.0:
    stop=lerp(173.,180.*k,shut)
    for x0,y0,x1,y1 in leaves(stop):
     v.line(x0,y0,x1,y1,C,2.98,.74*shut)
    ex=S(t,1.763,2.075)
    if ex>.001:
     v.poly([pt(.0,.0,180.*k*ex,45*i+45.*k)for i in range(8)],R,0.,1.,True)
 if t<2.08:
  with v.at(.0,.0,1./z):
   v.flower(.0,.0,r*(1.-.57*S(t,1.742,2.052)),R,None,42.*t+48.*S(t,.76,1.35),
            arrive(t,-.05,.19),.47+.53*S(t,.01,.69))
 with v.at(.0,.0,193./300.,spin):
  a=S(t,1.906,2.24)
  b=180.*k
  if t<2.034:v.dot(.0,.0,.224*r*(1.-S(t,1.875,2.018))/z0,C,arrive(t,-.05,.19))
  v.dot(.0,.0,b*.69*a,N)
  v.star(-b*.12*a,-b*.18*a,b*.37*a,C)

def opening(v,design=0):
 t=v.t
 u=t-ZERO
 z,mid,theta=stage(t,design)
 v.all(C)
 r=sign(v,t) if t<2.236 else .0
 with v.at(960.,mid,z,theta):
  with v.at(.0,-16.):
   mechanics(v,t,u)
   case(v,t,u)
  optic(v,t,u,z,r)

# The aperture opens before the island shot. The iris and foreground
# frame meet the same sun. A long brake lets us land on the bird, not
# the edge of the wipe. Times include the two handles of the next shot.
def radius(t,choice):
 x=res(t,EARLY,LATE)
 if choice==3:
  return keys(t,((EARLY,.0,.0),(4.112,71.,522.),(4.286,237.,1543.),
    (4.66,856.,1537.),(4.86,1091.,688.),(LATE,1132.,.0)))
 if choice==1:return 1132.*sc(x)
 if choice==2:return 1132.*sin(.5*pi*x)**2.56
 return keys(t,((EARLY,.0,.0),(4.159,72.,317.),(4.29,179.,1340.),
     (4.501,606.,2260.),(4.746,1047.,867.),(LATE,1132.,.0)))

def open_sea(v,port,choice=3):
 t=v.t
 z,cy,rot=stage(t)
 r=radius(t,choice)
 if t<LATE-.022:opening(v)
 if r<=.01:return
 # A single coral surround is carried out over the two case edges.
 with v.at():
  v.disc(960.,cy,r)
  port(v)
 v.dot(960.,cy,r,R,1.,13.6*S(r,.0,77.))
