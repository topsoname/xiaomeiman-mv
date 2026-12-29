"""The orbit lights the hair and ear once, then the glass. The apparent
position of the source is reprojected for the three different shore planes."""
from harbor6_prism import *
A=128.113
B=131.328
BUTTER=0xffffd07a
MOONGLOW=0xffffecc4
PEACH=0xffffae65
POOL=0xff80a9ed
def source(t,depth):
 q=jarcamera.camera(t,3) if t>=130.184 else s.Exposure(t)
 pos=complex(q.x,q.y)+q.z*complex(*s.incoming(t))
 if t<130.184:return pos
 dx,dy,g=jarcamera.dock(q,3,depth)
 return (pos-complex(dx,dy))/g+complex(q.x0,921.)
def moon_on_shore(v,u):
 # Reproject the far disc into the moving shoulder plane. Even the most
 # translucent threads of the legacy plate stay out of the cream field.
 t=v.t
 if t<128.466:return
 x,y,r=s.moonplace(u)
 if t>=130.184:
  q=jarcamera.camera(t,3)
  a,b,f=jarcamera.dock(q,3,19.)
  ax,ay,m=jarcamera.dock(q,3,2.38)
  x=q.x0+(a-ax+f*(x-q.x0))/m
  y=921.+(b-ay+f*(y-921.))/m
  r=r*f/m
 v.disc(x,y,r+3.,True)
def portrait(v,u,pan,body):
 t=v.t
 a=S(t,128.122,128.476)*(1.-S(t,130.626,131.126))
 if a<.002:return body(v,u,pan)
 z=source(min(t,130.732),2.38)
 p=pin(u,pan)
 d=(z-p)/max(1.,abs(z-p))
 with window(v,820.,123.,1.):
  moon_on_shore(v,u)
  body(v,u,pan)
  # Sky-blue on the far shoulder, opaque only enough to cool the paper.
  gradient(v,1138.+302.j,1781.+939.j,
   [tint(POOL,.013*a),tint(0xff6c7acc,.051*a),tint(0xff3864af,.156*a)],[.0,.551,1.],sk.BlendMode.kSrcATop)
  aura(v,z,326.,0xffffbe76,.315*a)
  k=(1.-S(abs(z-p),216.,462.))*a
  if k>.002:
   aura(v,p+d*46.,55.,PEACH,.229*k)
   aura(v,p+d*26.,33.,MOONGLOW,.419*k)
def sea(v,u,mx,hor,body):
 body(v,u,mx,hor)
 t=v.t
 if not 128.782<t<130.665:return
 z=source(t,19.)
 x,y,r=s.moonplace(u)
 d=z-complex(x,y)
 facing=degrees(atan2(d.imag,d.real))
 a=(1.-S(abs(d)-r,42.,87.))*S(t,128.782,129.246)*(1.-S(t,130.124,130.475))
 if a>.002:
  # Let the motion pass across the existing orbit, leaving the disc unbroken.
  with v.at():
   v.disc(x,y,r)
   pool(v,*xy(z),122.,122.,BUTTER,.534*a)
  for opening,alpha,width in ((21.,.173,2.6),(14.,.284,3.2),(9.,.378,3.8),(4.5,.418,4.2)):
   v.arc(x,y,1.09*r,facing-3.-opening,2.*opening,MOONGLOW,width,a*alpha)
 # The turning facets have their own phase, the path of reflected light
 # narrows as the source sinks. Keep these behind the rail, cat and glass.
 shine=S(t,129.866,130.302)*(1.-S(t,130.506,130.641))
 if shine<.002:return
 path=sat((hor-z.imag)/174.)
 with v.at():
  v.clip(684.,hor+1.,533.,288.)
  center=z.real
  pool(v,center,hor+32.+37.*path,45.+34.*path,54.+72.*path,BUTTER,.13*shine)
  for j in range(6):
   phase=u*5.68+2.35*j
   k=.65+.32*cos(phase)
   x=center+(4.+2.35*j)*sin(phase*.82+1.64*j)
   y=hor+9.+(6.+11.6*path)*j+2.*cos(phase)
   wavelet(v,x,y,9.+k*(8.+j*1.92),4.7+2.5*k,BUTTER if j%2 else MOONGLOW,.86*shine*k)
def glass(v,q,body):
 t=q.t
 if not 130.482<t<131.298:return body(v,q)
 m=q.m
 x,y=s.incoming(min(t,s.CATCH))
 # The rear lip and the nearer rim remain on opposite sides of this light.
 k=S(t,130.482,130.732)*(1.-S(t,130.783,131.077))
 if k>.002:
  a=1.5*pi+.32*(1.-S(t,130.62,130.82))
  cx,cy=m.cam(.0,s.LIP)
  pool(v,cx+.19*x,cy,201.,41.,BUTTER,.316*k)
  for w,hue,wide,alpha in ((.731,BUTTER,12.3,.831),(.396,MOONGLOW,7.1,.961)):
   line=m.hoop(s.LIP,np.linspace(a-w,a+w,27),1.)
   v.poly(line,hue,wide,alpha*k)
  pool(v,cx+.24*x,cy,99.,14.,MOONGLOW,.531*k)
 k=S(t,130.625,130.827)*(1.-S(t,130.883,131.298))
 if k>.001:
  # A narrow return below the water precedes the contact, then scatters.
  with v.at():
   v.clipshape(polygon(m.silhouette(s.INNER+9.)))
   fall=S(t,130.649,130.836)
   open_=S(t,130.848,131.268)
   p=m.h+4.+(1.-fall)*82.
   pool(v,x*.58,p,44.+101.*open_,86.-53.*open_,BUTTER,.419*k)
   glint=k*(1.-open_)
   with v.at():
    v.clip(-260.,m.h,520.,330.)
    pool(v,x*.734,p,21.+64.*open_,39.,MOONGLOW,.418*glint)
    for i in range(3):
     wavelet(v,x*.717+7.*cos(3.4*i),p+7.+i*(17.-7.*fall),
         21.+6.*i+28.*open_,8.7-i,MOONGLOW,k*(.549-.126*i))
 return body(v,q)
def cast(v,old):
 body=h.lookout,h.lastboat,s.visitor
 try:
  h.lookout=lambda layer,u,pan:portrait(layer,u,pan,body[0])
  h.lastboat=lambda layer,u,mx,hor=610.:sea(layer,u,mx,hor,body[1])
  s.visitor=lambda layer,q:glass(layer,q,body[2])
  return old(v)
 finally:h.lookout,h.lastboat,s.visitor=body
def install():mount('honey',A,B,cast)
