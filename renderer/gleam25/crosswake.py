"""Cut the moving waterline from the actual hull, then separate the spray from the ink."""
from passage import *
from lampboat import ring
MINT=0xffa3dafa
def wake(v,x,z,t,ang,beat):
 # Keep both crests on the blue bridge as it narrows behind the stern.
 for i in range(3):
  p=[];t0=t-192.218
  for j in range(37):
   u=j/36.
   a=10.91*u+7.95*t0+.53*i
   q=u**.84
   m=x-z*(27.+(123.+61.*beat-i*17.6)*q)
   y=sf.surface(m,t)+z*(1.84+i*4.301+(2.+1.4*i)*u+(.43+2.1*u)*cos(a))
   h=z*beat**.32*(3.16-.29*i)*sin(pi*u)**.58*(.63+.37*sin(a*1.7+1.93*i))
   p.append((m,y,h))
  v.poly([(a,b-c)for a,b,c in p]+[(a,b+c)for a,b,c in p[::-1]],C if i!=1 else MINT,0.,
         beat**.49*(.974-.153*i),True)
 for i in range(9):
  f=((t-191.)*1.349+i*.41671)%1.
  m=x-z*(45.+(135.+22.*beat)*f)
  y=sf.surface(m,t)+z*(2.95+f*13.+(1.3+4.26*f)*sin(i*3.12+t*7.43))
  wavelet(v,m,y,z*(7.+5.*sin(i*21.59))*sin(pi*f)**.6,z*4.74,MINT if i%4==0 else C,sin(pi*f)*beat**.77*.744)
def moving(v,t):
 x,y,z,yaw,pitch,ang=sf.rock(t)
 if z<.005:return
 sf.ribbon(v,t)
 hull=Board(t,yaw,pitch)
 echo(v,t,hull,x,y,z,ang)
 surge=event(t,191.336,1.786)**.725
 speed=(.248+.752*surge)*S(t,191.342,191.651)*(1.-S(t,193.,193.471))
 if speed>.0001:
  with v.at():
   v.clipshape(waterclip(t))
   wake(v,x,z,t,ang,speed)
 with v.at():
  pts=sf.cutline(x-161.*z,x+165.*z,lambda u:sf.surface(u,t))
  v.clipshape(polygon([(x-170.*z,y-184.*z),*pts,(x+174.*z,y-184.*z)]))
  with v.at(x,y,z,ang):
   hull.draw(v)
   u,w=hull.pt(24.,-123.,0.)
   a=S(t,192.441,192.61)
   pool(v,u,w,14.,14.,P,.65*a)
   ray(v,u,w,13.6*event(t,192.449,.353),a,-2.)
 alpha=S(t,191.331,191.873)*(1.-S(t,192.641,193.382))
 w=cos(radians(yaw))
 front=x+(59.+15.*alpha)*z*w
 # Follow the exact projected upper and lower strakes. The transom meets
 # a rounded flank at a different x position for every wave and yaw.
 sn=sin(radians(ang));cs=cos(radians(ang))
 def arc(rim):
  points=[]
  for p in rim:
   a,b=hull.pt(*p)
   points.append((x+z*(cs*a-sn*b),y+z*(sn*a+cs*b)))
  local=[hull.pt(*p)[0] for p in rim]
  i=local.index(min(local));j=local.index(max(local))
  if j>=i:i+=len(local)
  return [points[m%len(local)] for m in range(j,i+1)]
 top=arc(ring(1.,-32.,97.,23.,.77,-4.))
 keel=arc(ring(-3.,4.,74.,16.,.81,-.5))
 with v.at():
  v.clipshape(polygon(top+keel[::-1]))
  v.poly(pts,N,4.86*z)
 if speed<.001:return
 # Draw coloured volume underneath the bright curl. The flag and the ink on the keel
 # remain continuous even when the hull is travelling across bare cream paper.
 with v.at(front,sf.surface(front,t),z,ang):
  y=-4.-4.837*speed
  base=0xff4477d9
  k=min(1.,speed**.53*1.452)
  v.curve([(-40.,1.2),(-18.,1.8,-5.8,.7,.5,-3.6),(8.,y-3.,13.,y-4.,24.,y+.96),
           (17.,y-1.,13.,-1.3,10.,2.),(4.,6.28,-25.,4.3,-40.,1.2),()],base,a=k)
  v.curve([(-31.,1.4),(-12.,1.2,-4.69,1.88,3.,-3.86),(12.,y-3.,17.,y-.61,21.,y+1.4),
           (12.,y-1.,13.,.54,4.,2.9),(-6.,5.45,-24.,3.,-31.,1.4),()],MINT,a=k)
  v.curve([(-19.,1.9),(-6.,1.9,-2.,.9,3.,-1.76),(7.,-3.75,8.,-5.3,12.,-5.97),
           (7.,.0,7.,1.35,3.,2.29),(-2.,4.39,-16.,3.01,-19.,1.9),()],C,a=k)
  for j in range(3):
   f=((t-191.)*1.873+j*.353)%1.
   r=(1.04+.565*j)*sin(pi*f)**.81*speed**.46
   dx=10.2+19.1*f+3.*j
   dy=y+.9-4.*f*(1.-f)*(9.54+3.21*j)
   v.dot(dx,dy,r,0xff3975d9 if j!=2 else MINT,k)
def install():
 sf.bow=moving
