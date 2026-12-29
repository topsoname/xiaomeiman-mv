"""Camera close-up enamel, near strand, and a pin shadow on the temple.
The head mesh is animated first, the hands and camera pass in front."""
from paper import *
import daywind as hair
from voyage_whale import pathxy
import claspfield41 as rig,touchspring30 as ink
import sys
NIGHT=0xff172849
@lru_cache(1)
def dent():
 # Shape of the old bed, in its *material* coordinates.
 points=[]
 phi=np.arange(60)*np.pi/30.
 for x,y,r in [(388.3,195.2,24.0),(349.24,222.4,24.24),(421.55,227.1,24.31),
                (357.6,264.9,25.01),(402.35,269.26,25.23),(384.1,234.4,37.72)]:
  points.append([x+r*np.cos(phi),y+r*np.sin(phi)])
 p=np.asarray(points).transpose(0,2,1)
 return hair.Weights(p[...,0],p[...,1])
def bed(v,q):
 points=hair.project(dent().place(q))
 pit=sk.Path()
 for xy in points:pit.addPath(pathxy(xy,True))
 v.path(pit,NIGHT)
def early(v,q,amount):
 if not amount:return
 a=rig.air(q.t-.063)
 d=rig.air(q.t-.109)
 # The root stays on the forehead and the last 38 units are free.
 h=-7.76+8.6*amount
 x=np.asarray([377.,350.6,344.7+h,335.+h,327.+h,320.+h,315.8+h,322.+h,327.+h,332.+h,337.+h,338.6+h,358.])
 y=np.asarray([147.,170.,195.,216.,235.,246.,251.,242.,230.,217.,203.,184.9,157.3])
 x=x+(np.clip((y-157.)/98.,0.,1.)**2)*(a*4.81+d*.56)
 z=hair.project(hair.Weights(x,y).place(q))
 p=shape(tuple(z[0]),*map(tuple,z[1:].reshape(4,6)),())
 v.path(p,0xff132440)
def gliss(v,q,idx):
 if not idx:return
 a=rig.air(q.t-.094)
 d=rig.air(q.t-.193)
 lift=a*3.86-d*1.47
 j=int(idx)-1
 if j>7:return
 # Slender triangular strand flowing down and behind the bottom edge.
 # Width at the vane, and bow of the trailing tip.
 a,b,c,w,z,dye=[
 (347.,334.,310.,1.84,0.,0.),
 (351.,337.5,310.,2.98,.34,.43),
 (357.,335.,314.,1.84,1.,.63),
 (357.,336.,313.,3.14,1.1,.58),
 (355.,337.,308.,2.6,.33,.0),
 (349.,343.6,310.,2.49,.94,.65),
 (357.,338.,301.,1.66,1.12,.35),
 (357.,337.5,311.,3.,.8,.0)][j]
 def vane(sw,bias):
  x=np.array([382.,a,b+lift,c+lift*1.42,b+lift-sw*.71,a-sw*1.02,382.])+bias
  y=np.array([145.,169.,223.,257.,223.-sw*.388,169.-sw*.18,145.])
  p=hair.project(hair.Weights(x,y).place(q))
  return shape(tuple(p[0]),*map(tuple,p[1:].reshape(2,6)),())
 if z>0:v.path(vane(w*2.,1.84),0xff7f2228,a=.238*z)
 v.path(vane(w*1.56,0.),0xff152641)
 if dye:v.path(vane(.91,-w*1.41),0xff768aaa,a=.39*dye)
def filament(v,q,f,under):
 if not f.lock:return
 j=int(f.lock)-1
 a=rig.air(q.t-.084)
 b=rig.air(q.t-.197)
 lift=(a*3.12-b*1.532-.618)*f.spring
 u,d,w,lum,h=[
   (1.,-.83,2.22,.59,1.04),
   (3.,1.2,2.31,.71,1.2),
   (4.,3.1,1.89,.74,1.3),
   (2.8,1.58,3.36,.73,1.54),
   (4.6,4.5,1.24,.46,1.8),
   (6.3,6.5,2.23,.63,.9),
   (7.,6.43,3.24,.54,.85)][j]
 # Follow the gleam which ends on the lock at (363,165).
 # The strand arches away slightly at its middle as she turns her head.
 def vane(sw,bias):
  x0=364.2+bias
  x1=341.6+u+.36*lift+bias
  x2=338.4+d+.67*lift+bias
  x3=305.2+lift*1.41+bias
  x=np.array([x0,x1,x2,x3,x2-sw*1.59,x1-sw*1.13,x0])
  y=np.array([163.4,199.,220.,269.,220.-sw*.34,199.-sw*.15,163.4])
  p=hair.project(hair.Weights(x,y).place(q))
  return shape(tuple(p[0]),*map(tuple,p[1:].reshape(2,6)),())
 with v.at():
  v.clipshape(under)
  v.path(vane(w*1.28,h),0xff77212b,a=.36)
 v.path(vane(w,0.),0xff142640)
 if lum:v.path(vane(.816,.151),0xff829ac1,a=.511*lum)
def coat(v,i,c,a,m,L,g,sun,enamel):
 M=m[:3,:3]
 e=rig.eye-m[:3,3]
 V=e/np.linalg.norm(e)
 # Light and view in unit sphere coordinates. Relative bearing in
 # the projected unit disc, including asymmetric perspective.
 eye=np.linalg.solve(M,V);eye/=np.linalg.norm(eye)
 bright=np.linalg.solve(M,L);bright/=np.linalg.norm(bright)
 H=(e[:2]/e[2])
 A=np.c_[np.eye(2),-H]*np.array([[1.],[-1.]])
 P=np.linalg.solve(a,A@M)@bright
 ang=degrees(atan2(P[1],P[0]))
 facing=sat((eye@bright+1.)/2.)*2.-1.
 with v.at():
  v.c.concat(ink.matrix(a,c))
  v.disc(0.,0.,1.)
  v.c.rotate(ang)
  r=1.303*facing
  lobe=.0
  if enamel:
   ray=(V+L)/np.linalg.norm(V+L)
   normal=M[:,2]/np.linalg.norm(M[:,2])
   lobe=S(ray@normal,.842,.976)
   r*=.954-.052*(1.-lobe)
  # Single two-colour turning edge, never a gradient outline.
  v.curve([(0.,-1.),(-r,-1.,-r,1.,0.,1.),(-1.18,1.2),(-1.18,-1.2),()],0xffc52726,a=g*(.321+.37*sat(.895-facing)))
  k=sat((facing-.01)*1.3)
  if enamel:k*=lobe
  if enamel>=2:
   k*= (.93,.84,.116,.398,.98)[i]
   g*= (.98,.86,.76,.82,.95)[i]
  u=.098+.052*k
  if enamel>=2:
   with v.at():
    v.c.rotate((8.,5.,-12.,-35.,-21.)[i])
    v.curve([(.539,-.732),(.964,-.467,1.103,.124,.68,.667),
         (.956-u,.14,.996-u,-.329,.539,-.732),()],0xffffa44f,a=g*(.105+.793*k))
    v.curve([(.788,-.363),(.874,-.345,.914,-.19,.851,-.082),
      (.856,-.154,.827,-.322,.788,-.363),()],C,a=g*(.51+.24*sun)*k)
   return
  v.curve([(.496,-.801),(.861,-.6,1.204,.013,.743,.65),
     (1.014-u,.21,.982-u,-.412,.496,-.801),()],0xffffa850,a=g*((.055+.72*k)if enamel else .30+.328*k))
  v.curve([(.805,-.388),(.915,-.372,.951,-.164,.886,-.061),
     (.884,-.173,.865,-.291,.805,-.388),()],C,a=g*(.43+.29*sun)*k)
def draw(v,q,f,provider=rig.model):
 t=q.t
 m,L,cast=provider(t,f)
 c,A=rig.silhouette(m)
 bed(v,q)
 shadow=sk.Path()
 for s in cast:shadow.addPath(pathxy(s,True))
 v.path(shadow,0xff051432,a=.53*f.bias)
 sun=(event(t,7.18,.81)+.78*event(t,9.1,1.19)+.53*event(t,12.03,1.6)+.47*event(t,14.39,.6))
 under=shell(v,m,L,c,A,f,sun)
 strands(v,q,f,under)
def shell(v,m,L,c,A,f,sun,order=None,shine=1.):
 under=sk.Path()
 if f.enamel>=2:
  v.path(ink.covpath(c[5]+A[5]@[.084,.095],A[5]*1.35),R)
 for i in (np.argsort(m[:5,2,3]) if order is None else order):
  under.addPath(ink.covpath(c[i],A[i]))
  v.path(ink.covpath(c[i],A[i]),R)
  coat(v,i,c[i],A[i],m[i],L,f.light*shine,sun,f.enamel)
 # Collar fits the same axis as the pearl.
 v.path(ink.covpath(c[5]+A[5]@[.127,.2],A[5]*1.101),0xffba291c,a=.48*f.bias*shine)
 v.path(ink.covpath(c[5],A[5]),C)
 with v.at():
  v.c.concat(ink.matrix(A[5],c[5]))
  v.disc(0.,0.,1.)
  v.curve([(-.864,.315),(-.231,1.079,.681,.732,.991,-.316),
     (1.108,.749,.071,1.83,-.864,.315),()],0xffffc479,a=.71*f.light*shine)
  v.dot(-.229,-.364,.283+.051*sun,WH,a=.91*shine)
 return under
def strands(v,q,f,under):
 if f.enamel>=2:filament(v,q,f,under)
 elif f.enamel:gliss(v,q,f.lock)
 else:early(v,q,f.lock)
def apply(f,provider=rig.model):
 place=hair.Head.place
 actor=hair.Head.draw
 key='fable26'
 if key in sys.modules:
  mod=sys.modules[key]
  first=mod.second_rig
  def reprise(t):
   q=first(t)
   q.desk41=t
   return q
  mod.second_rig=mod.set2.second_rig=reprise
 def tag(self,q):
  self.pin41=q
  return place(self,q)
 def lit(self,c,points,art,*args):
  actor(self,c,points,art,*args)
  q=self.pin41
  if f is None or not 6.995<q.t<16.57:return
  draw(Paper(c,q.t),q,f,provider)
 hair.Head.place=tag
 hair.Head.draw=lit
def install():apply(rig.forms[22])
