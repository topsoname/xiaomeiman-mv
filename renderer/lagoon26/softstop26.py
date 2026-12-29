"""A front paw peeks over a top plate, tests the detent, and feels it give.
World axes X right, Y behind the camera body, Z up; 320 design units per kitten head."""
from math import radians,cos,sin,pi,exp,sqrt
def S(t,a,b):
 v=max(.0,min(1.,(t-a)/(b-a)))
 return v*v*(3.-2*v)
def e(t,a,p,b):return S(t,a,p)*(1.-S(t,p,b))
def curve(t,data):
 if t<=data[0][0]:return data[0][1]
 for (a,h,u),(b,j,w)in zip(data,data[1:]):
  if t<=b:
   f=(t-a)/(b-a)
   return h+(j-h)*S(f,0.,1.)+(b-a)*f*(1.-f)*(u*(1.-f)-w*f)
 return data[-1][1]
def swing(t):
 return 7.54*S(t,2.26,3.317)*(1.-S(t,3.738,4.417)), -2.96*e(t,2.417,3.223,4.214)
def shell(t):
 # Short pause at the first stop, then hold before releasing the spring.
 soft=.21*S(t,3.459,3.505)
 press=soft+.79*S(t,3.546,3.616667)
 bounce=0.
 if t>3.763:
  v=t-3.763
  press=exp(-33.*v)*(cos(32.*v)+33./32.*sin(32.*v))
  if t>3.959:press*=1.-S(t,3.959,4.086)
 crush=2.18*S(t,3.422,3.509)+5.95*S(t,3.539,3.612)+1.96*e(t,3.557,3.634,3.736)
 crush*=1.-S(t,3.765,3.893)
 return 229.4-12.8*press,crush
def cat(t):
 y=curve(t,[(2.056,33.,0.),(2.228,10.,-320.),(2.471,-194.,-821.),
    (2.692,-281.,-68.),(2.918,-287.,0.),(3.129,-277.,83.),(3.273,-274.,-48.),
    (3.442,-286.,5.),(3.58,-280.,131.),(3.676,-273.,-33.),(3.811,-292.,-16.),
    (3.895,-288.,124.),(4.136,-72.,813.),(4.293,35.,0.)])
 a=curve(t,[(2.094,80.,0.),(2.782,68.,-31.),(2.94,66.,-39.),
    (3.197,23.,-216.),(3.409,4.,-18.),(3.618,-6.,-4.),(3.836,.0,93.),(4.258,53.,.0)])
 return a,139.,-y
def travel(t):
 cap,press=shell(t)
 x=curve(t,[(2.897,16.,0.),(3.052,-69.,-319.),(3.2,-156.,-631.),
  (3.321,-217.,-158.),(3.393,-224.,.0),(3.441,-223.,.0),
  (3.852,-223.,.0),(4.009,-140.,718.),(4.211,-45.,.0)])
 y=curve(t,[(2.897,186.,0.),(3.158,151.,-155.),(3.297,28.,-652.),
    (3.431,-1.,.0),(3.852,-1.,.0),(3.996,115.,645.),(4.18,196.,.0)])
 lift=curve(t,[(2.87,-135.,.0),(2.974,-121.,361.),(3.103,-29.,786.),
    (3.245,38.,.0),(3.333,21.,-293.),(3.434,.0,.0),(3.846,.0,.0),
    (3.906,13.,.0),(4.006,-35.,-921.),(4.194,-209.,.0)])
 w=43.35+.426*press;h=36.5-.129*press
 # Only the load-bearing central tuft flattens against the cap.
 z=cap+lift+h-press
 return x,y,z,w,38.5,h,press,lift
def arm(t):
 x,y,z,w,_,h,force,g=travel(t)
 a,d,b=cat(t)
 lift=S(t,2.944,3.306)*(1.-S(t,3.943,4.135))
 shoulder=(a-39.,174.,b-41.)
 wrist=(x+21.5+8.*lift,y+16.,z+2.-7.*lift)
 elbow=(.56*shoulder[0]+.44*wrist[0]-11.*lift,
        .39*shoulder[1]+.61*wrist[1]+10.*lift,
        .46*shoulder[2]+.54*wrist[2]+(11.-3.*e(t,3.436,3.627,3.894))*lift-17.*(1.-lift))
 return shoulder,elbow,wrist
def iris(t):
 click=e(t,3.436,3.617,3.878)
 return min(.71,.56-.526*click+.147*S(t,3.91,4.23))
def padmesh(t,steps=48,rings=17):
 x,y,z,w,d,h,press,g=travel(t)
 verts=[];faces=[]
 for i in range(rings):
  u=pi*(i/(rings-1)-.5)
  s=cos(u)**.847
  dz=sin(u)
  dz=h*(abs(dz)**.887)*(1. if dz>=0 else -1.)
  dz=max(-h+press,dz)
  for j in range(steps):
   a=2*pi*j/steps
   verts.append((x+w*s*cos(a),y+d*s*sin(a),z+dz))
   if i:
    k=(i-1)*steps+j;o=(i-1)*steps+(j+1)%steps
    faces.append((k,o,o+steps,k+steps))
 return verts,faces
def validation():
 # Intersections with the metal plate and rewind knob, sampled every 1/240 s.
 clearance=[999.,999.];flagged=[];seat=[]
 for j in range(699,1035):
  t=j/240
  cap,p=shell(t)
  vert,_=padmesh(t,36,13)
  bound=999.
  for x,y,z in vert:
   if -66.<=y<=80.:
    clearance[0]=min(clearance[0],z-190.)
    if z<190.:flagged.append(j)
   if (x+110.)**2+y*y<38**2:
    clearance[1]=min(clearance[1],z-212.)
    if z<212.:flagged.append(j)
   if (x+223.)**2+(y+1.)**2<=34**2:bound=min(bound,z-cap)
  if 3.44<t<3.84:seat.append(abs(bound))
  if bound<-.05:flagged.append(j)
 print('clearance plate/dial',clearance,'max contact gap',max(seat),'bad times',sorted({round(i/240,3) for i in flagged})[:30])
