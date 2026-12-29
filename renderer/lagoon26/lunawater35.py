"""The seven phases leave a short and unequal reflection in the bay.
The exposure happens in the sky first. A far ripple catches the light just
before the near ones do, never flashing all the way down a strip at once."""
from dataclasses import dataclass
from paper import *
from relay import wavelet,pool,ray
from nightquay import wall
import ns_harbor as port
from ns_harbor import DEEP,WARM
old=port.lagoon
@dataclass(frozen=True)
class Stock:
 fold:float=.37
 fill:float=.49
 hot:float=.82
 aureole:float=1.
 diffuse:float=.8
 depth:float=.71
 weight:float=1.
 stroke:float=1.
 hold:float=.70
 accent:float=.0
 tilt:float=.0
 spec:float=.0
 warmth:float=.0
carve=Stock()
def exposure(v,q,a):
 if a<.002:return
 c=carve
 t=q.t
 u=q.u-.484*(1.-S(t,136.866,138.761))
 for i in range(7):
  phase=.293,.5,.712,1.,1.288,1.5,1.707
  lit=.5-.5*cos(pi*phase[i])
  rise=u-.07-i*.27
  if rise<=.015:break
  z=q.location(i)
  # Each pool is narrower at a lower elevation. Let the first stroke
  # peel away from the original reflection as the crescent takes its place.
  x=z.real if i else q.first_moon[0].real
  height=q.horizon-z.imag
  slope=height/hypot(height,1384.)
  angle=slope/.517
  energy=(.068+.932*lit)**c.depth
  echo=1.-S(rise,.18,.18+c.hold)
  pulse=a*(c.fill*energy+c.hot*(.59+.41*energy)*echo)
  if i==3:pulse*=c.diffuse
  vis=S(rise,.029,.226)
  pool(v,x,8.,(83.+48*echo)*angle,253.,0xffffc76a,c.aureole*.119*pulse*vis)
  pool(v,x,9.,47.*angle,186.,0xffffe6af,c.aureole*.111*pulse*vis)
  b0=4.62336*i+2.79349
  for j in range(24):
   b=b0+8.712796*j
   f=(j+.61+.298*sin(.77*b))/24.
   phi=b*1.3165+q.u*(3.025+.726*cos(2.17*b))
   front=S(rise,.035+.115*f,.243+.12*f)
   if not front:break
   dy=5.7+212.*f**1.449+1.82*cos(.972*phi)
   if dy>191.:continue
   # Changes in inclination brighten facets, never translate the whole path.
   dx=(17.+42.*f)*angle*(sin(.911*b)+.39*sin(1.777*b+.63*q.u))
   dx+=5.184*sin(.952*phi)+2.77*sin(.116*dy+q.u*2.516)
   dx+=c.tilt*f*(.466*(i-3)+.682*sin(.083*dy-1.17*t))
   tilt=.5+.497*cos(phi)
   yaw=.5+.5*sin(.81*phi+.144*dy)
   intensity=pulse*front*(.097+.79*tilt**1.631)*(.99-.52*f)
   length=(6.14+(18.+23.*f)*(.317+.55*tilt+.11*yaw))*angle*c.stroke
   ink=0xffffe6b2 if j%3==2 else (0xfff2ae56 if j%5==0 else 0xffffcb74)
   if c.warmth:ink=mix(ink,0xffffb740,c.warmth)
   w=(2.68+3.466*f*yaw)*c.weight
   wavelet(v,x+dx,dy,length,w,ink,intensity)
   if j%4==0:
    v.oval(x+dx-2.13,dy+.18,length*.77,w*.41,C,intensity*.834)
   if c.spec and j in(4,9,12):
    # An exceptionally well aligned facet lights up first, as fine
    # as a pen nib rather than an extra ornamental star.
    fade=.11+(.005*i)+.01674*j
    glint=S(rise,fade-.179,fade+.011)*(1.-S(rise,fade+.011,fade+.422))
    if glint>.006:
     bloom=glint*c.spec*front*(.292+.708*energy)*(.71+.29*tilt)*a
     pool(v,x+dx,dy,32.+16.*glint,11.,P,.274*bloom)
     wavelet(v,x+dx,dy-.231,length*.977+7.,w*1.113,C,bloom*.884)
   if j==11 and c.accent:
    ray(v,x+dx,dy,6.44*echo,.95*front*echo*c.accent,-9.,.93)
def lagoon(v,q):
 if not 136.781<v.t<140.386:return old(v,q)
 style=carve
 waltz=S(v.t,136.781,137.434)*(1.-S(v.t,139.52,140.386))
 mist=S(v.t,136.781,137.204)*(1.-S(v.t,139.56,140.379))
 halo=1.-style.fold*waltz
 top=q.horizon
 u=q.u
 x=q.river
 tx=q.lamp.real
 h=1098.-top
 SAND=0xffffe5a5
 with v.at(0.,top):
  v.clip(-30.,.0,1980.,h)
  wall(v,-38.,0.,1980.,337.,[0xff36579a,0xff284785,0xff1d3266,0xff162b59],[0.,.177,.635,1.])
  pool(v,x,6.,219.,396.,0xff72aaf8,.398*(.62+.38*halo))
  pool(v,x,3.,93.,217.,SAND,.166*halo)
  pool(v,tx,2.,78.,232.,P,.134+.192*q.flare)
  for i in range(112):
   tip=((i*1.618034+.218)%1.)
   a=q.u*(1.731+.34*sin(i*7.1))+i*3.7519
   px=(i*.732051%.9999)*2090.-68.+13.*sin(.761*a)-q.drift*(.41+tip**3.)
   py=(7.+317.*tip**1.054)*(1.137-.137*q.scale)+1.91*cos(a)
   color=(0xff72a1ff,DEEP,0xff6b90dc,0xff6490ef)[i%4]
   if py<h+5.:
    z=.5+.355*cos(a)
    wavelet(v,px,py,17.+68.*tip*z,2.8+3.9*tip*(.4+z),color,(.31 if i%4!=1 else .736)*z)
  exposure(v,q,mist)
  # Quay lights reach the water at the foot of each lit house. A denser
  # sequence of luminous slivers forms the path beneath the waxing moon.
  for i,hub in enumerate((x,tx)):
   for j in range(49 if not i else 23):
    b=2.7182818*j+1.891*i
    wave=1.086*b+q.u*(3.468+.745*cos(b))
    f=(j+.366)/(49. if not i else 23.)
    py=4.8+(237. if not i else 188.)*f**1.382+2.34*cos(.842*wave)
    if py>=h+4.:continue
    w=.516+.484*cos(wave)
    w2=.575+.425*cos(.89*wave+1.33)
    jolt=sin(1.971*b)*(.683+.317*w2)+.247*sin(.973*wave)
    px=hub+jolt*((48.+96.*f) if not i else (21.+21.*f))
    line=(8.+(26.+36.*f)*w) if not i else (8.+(11.+16.*f)*w2)
    a=(.091+.91*w**1.691) if not i else (.167+.644*w**1.191)*(.463+.47*q.flare)
    c=(C if j%4 else P) if not i else (WARM if j%4 else C)
    if not i:a*=halo
    wavelet(v,px,py,line,3.88+5.57*f*w2,c,a)
    if j%11==7:
     v.oval(px,py,line*.614,1.87+1.262*w,c,a*.77)
    if not i and j in (13,27,36):
     f0=.44+.56*cos(.817*wave-j*.171)
     if f0>.04:ray(v,px,py,9.96*f0,f0*.954*halo,-4.,.952)
  for j in range(12):
   px=x+24.*sin(8.943*j)+9.75*sin(3.39*u+j)
   py=7.42+14.7*j+1.13*cos(3.721*u+j)
   y=.487+.433*sin(4.06*u+j*1.825)
   v.oval(px,py,8.+2.9*j*y,1.03+.92*y,WARM if j%3==0 else C,.69*y*halo)
 from nightquay import hamlet,rooftops
 b=q.u+3.7
 with v.at(-14.-q.drift*.251,top,1.):
  hamlet(v,b,.0)
  for i,(xx,w,y,g,f)in enumerate(rooftops()):
   if i%3==2 or y<12.:continue
   for j in range(4):
    z=6.+3.74*j+1.13*j*j
    a=i*9.6-3.812*j+b*(3.99+f)
    xxp=xx-b*4.2+w*.28+(1.8+j*1.46)*sin(.86*a)
    wavelet(v,xxp,z+1.4*sin(a),5.+j*2.6+3.*cos(a),3.16+.873*cos(a),P if i in(4,9,13)else L,(.52+.227*cos(a))*(1.-j*.168))


def install():port.lagoon=lagoon
