"""The camellia catches the last light over the inlet.
Same enamel as the camera scene. Follow the free arc, then the skull.
The assembly is overprinted on the source cel without displacing a strand."""
from paper import *
from carmine26 import read,facet,at
import pinfall as pin
import embrace
from indicate import xy
first=12124
marks=read('Endclasp01.json','a2a8cfe694a056cb886a7529131ae2e687ffcfe8a76ec41d9d7a8fda07dfbb31')['mark']
data=read('Bouquet01-light.json','17c6371b29fe09adc06c7701756af76fd97690c75aff29fe625175e79bf2a6d7')
rows=np.array([data[str(f)]for f in range(first,12854)],float)
tips=np.array(marks['tips'][::2])*np.exp(1.j*np.deg2rad(marks['tips'][1::2]))
branch=complex(marks['x']+.5,marks['y']+.5)-pin.PIN
base=pin.flower
power=1.
def project(g,fall=pin.CATCH,gust=149.):
 t=g.t
 if t>=fall:
  p=pin.place(g)
  a,b=pin.axes(g)
  def loc(uv):return uv.real*a+uv.imag*b
  frame=pin.rim()
  return p,loc(frame),a,b,1.,1.,1.
 p,k=pin.flight(g,fall,gust)
 u=S(t,pin.SP,fall)
 a,b=pin.axes(g)
 a=lerp(1.,a,u);b=lerp(1.j,b,u)
 size=lerp(.26*96.*S(t,202.087,202.19),46.,u)*k
 phi=radians(-151.*(1.-u))
 rot=np.exp(1.j*phi)
 m=pin.rim()
 r=np.abs(m)
 classic=(49.+26.*((1.+np.cos(np.angle(m)*5.+.20))*.5)**.43)/96.
 face=rot*size*lerp(classic*m/r,m/46.,u)
 spin=event(t,202.183,.492)
 pitch=radians(37.*spin-14.*event(t,202.415,.294))
 z=(r/41.)**2*(8.+6.2*np.cos(3.*np.angle(m)-16.*(t-pin.SP)))*spin
 depth=face.imag*sin(pitch)+z*cos(pitch)
 pp=(face.real+1.j*(face.imag*cos(pitch)-z*sin(pitch)))*707./(707.-depth)
 q=pp.real*a+pp.imag*b
 x=(rot.real*a+rot.imag*cos(pitch)*b)*size/46.
 y=(-rot.imag*a+rot.real*cos(pitch)*b)*size/46.
 return p,q,x,y,u,size/46.,cos(pitch)
def ring(points):
 path=polygon([xy(z)for z in points])
 path.close()
 return path
def flowers(v,g,fall=pin.CATCH,gust=149.):
 base(v,g,fall,gust)
 t=g.t
 if t<=202.255 or power<=0.:return
 p,q,a,b,u,size,ca=project(g,fall,gust)
 amt=(.676+.155*event(t,202.438,.544)+.113*S(t,205.445,207.17))*power
 alpha=S(t,202.255,202.721)*amt
 # A subtle cool occlusion on the hair where the brooch settles.
 shadow=.34*S(t,202.631,202.857)
 with v.at(*xy(p)):
  if shadow>.0:
   with v.at():
    v.clipshape(ring(q*1.005),True)
    v.path(ring(q*1.001+2.43*a+2.76*b),0xff071633,a=shadow)
  v.clipshape(ring(q*.985))
  # Keep both the dominant and the returning light under the ink.
  m=sk.Matrix.MakeAll(a.real,b.real,.0,a.imag,b.imag,.0,.0,.0,1.)
  v.c.concat(m)
  with v.at(branch.real*u,branch.imag*u):
   facet(v,t,at(t,rows,first),marks['tips'],marks['diam'],alpha)
def install():
 if not getattr(embrace,'seaflower',False):
  embrace.flower=flowers
  embrace.seaflower=True
