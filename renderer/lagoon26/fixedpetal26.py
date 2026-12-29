"""A single cut-paper rosette. Slip past the fringe and rest above the temple.
Carry the silhouette, enamel, backing line and post through contact together."""
from seaflower26 import *
from scipy.ndimage import gaussian_filter1d
import silklock26
from pinfall import START,SP,CATCH
def crown(g,t):
 # The phase of the reflection follows her turn. Delayed motion
 # dampens into the direction of the hair, without leaving its root.
 p,q,a,b,u,s,y=project(g)
 if t<CATCH:
  # A shallow curved back underneath all five petals. All four
  # opposing lobes keep the same plane as the upper petal.
  m=pin.rim()
  tilt=37.*event(t,202.183,.492)-14.*event(t,202.415,.294)
  phi=radians(-151.*(1.-u))
  zz=np.imag(m*np.exp(1.j*phi))*s*sin(radians(tilt))
  zc=(abs(m)/46.)**2*4.81*s*event(t,202.183,.492)
  qq=(m.real*a+m.imag*b-zc*1.j*sin(radians(tilt)))*707./(707.-zz-zc)
  q=qq*(.854+.146*S(t,202.126,202.497))
 if t>202.656:
  turn=radians(1.69*event(t,202.656,.241)-.49*event(t,202.868,.246))
  rot=np.exp(1.j*turn)
  q=q*rot;a=a*rot;b=b*rot
 # Soften the print's scan irregularities on ridges only.
 qm=gaussian_filter1d(q.real,1.83,mode='wrap')+1.j*gaussian_filter1d(q.imag,1.83,mode='wrap')
 f=S(t,202.295,202.53)
 return p,lerp(q,qm,.61*f),a,b,u,s,y
def button(v,t,d,col,lamps,a):
 x,y,z=lamps[5][2]
 with v.at(.0,.0,d[0]/32.,.0,d[1]/32.):
  v.oval(.0,.0,33.98,33.86,0xffbf2f18,.691*a)
  v.oval(.0,.0,32.,32.,col)
  with v.at(0.,0.,1.,-7.7):
   v.curve([(-11.,11.04),(-.2,14.8,12.91,7.7,13.76,-5.1),
       (18.1,7.8,3.8,21.34,-11.,11.04),()],0xffffbd78,a=.877*a)
  v.oval(-3.8+14.*x,-2.61-10.5*y,11.68,9.1,WH,.958*a)
def flower(v,g,fall=CATCH,gust=149.):
 t=g.t
 if t<=START:return
 p,q,a,b,u,s,ca=crown(g,t)
 z=S(t,202.335,202.73)
 amps=at(t,rows,first)
 alpha=z*(.686+.122*event(t,202.47,.52)+.116*S(t,205.177,206.987))*power
 shadow=.359*S(t,202.651,202.852)
 color=mix(R,0xffff553a,u)
 center=mix(C,0xffffefdd,u)
 with v.at(*xy(p)):
  if shadow>.001:
   # Still airborne with a soft shadow underneath, then pressed to hair.
   distance=1.+1.24*(1.-S(t,202.624,202.81))
   v.path(ring(q+(1.69*a+2.31*b)*distance),0xff0b1737,a=shadow)
  v.path(ring(q),color)
  v.clipshape(ring(q*.989))
  m=sk.Matrix.MakeAll(a.real,b.real,.0,a.imag,b.imag,.0,.0,.0,1.)
  v.c.concat(m)
  with v.at(branch.real*u,branch.imag*u):
   if alpha>0.:
    # The opaque porcelain centre sits over all five tucked ends.
    facet(v,t,amps,marks['tips'],marks['diam'],alpha)
   d=lerp(np.array([.475*46.,.475*46.]),np.array(marks['diam']),z)
   button(v,t,d,center,amps,alpha)
def portrait(v,g,fall=CATCH):
 # Retain the painted hair behind the raised pin even after it lands.
 pin.figure(v,g,float('inf'))
def install():
 silklock26.install()
 embrace.flower=flower
 embrace.figure=portrait
