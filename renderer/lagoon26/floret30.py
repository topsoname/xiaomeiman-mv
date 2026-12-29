"""A floating five-lobed blossom, with a hinge at each recess and a
separate domed centre. World coordinates: Y up, lens on the +Z axis.
Origin remains at the junction of all five petals, not at the catchlight.
All lengths are given as fractions of the flat graphic's unit radius.
"""
from math import pi,sin,cos,radians,exp
from dataclasses import dataclass
import numpy as np
from bisect import bisect_right
def ramp(u,b,e):
 s=min(1.,max(0.,(u-b)/(e-b)))
 return s*s*(3.-2.*s)
def pulse(u,b,c,e):return ramp(u,b,c)*(1.-ramp(u,c,e))
def hermite(t,q):
 if t<=q[0][0]:return q[0][1]
 if t>=q[-1][0]:return q[-1][1]
 i=bisect_right(q,(t,1.e7))-1
 a,x,p=q[i];b,y,r=q[i+1]
 u=(t-a)/(b-a)
 return x+(y-x)*u*u*(3.-2.*u)+(b-a)*u*(1.-u)*(p*(1.-u)-r*u)
@dataclass(frozen=True)
class Timbre:
 lean:float=26.
 bow:float=7.74
 fold:float=4.
 give:float=10.6
 lag:float=.047
 gleam:float=.78
 fit:float=.89
 spray:float=1.
 ease:int=0
 reflect:float=1.
tests={
 0:Timbre(.0,.0,.0,.0,.0,.0,.0,.0),
 1:Timbre(21.8,6.4,4.3,9.5,.047,.81,.89),
 2:Timbre(39.,11.2,6.8,11.5,.058,.96,1.),
 3:Timbre(57.,14.9,9.2,13.8,.071,1.,1.),
 4:Timbre(-38.,-9.5,7.2,-10.1,.049,.91,1.),
 5:Timbre(73.,7.6,6.9,15.5,.058,.96,1.),
 6:Timbre(43.,8.6,5.7,9.47,.04,1.,1.,1.,1,.881),
 7:Timbre(-45.,-12.6,7.1,-11.71,.048,.91,1.,1.,1,.92),
 8:Timbre(46.,-12.8,5.46,11.06,.033,.934,1.,1.,2,1.17),
 9:Timbre(-47.,10.3,7.31,-9.63,.055,.781,1.,1.,2,1.12),
}
def rx(d):
 a=radians(d);s,c=sin(a),cos(a)
 return np.array(((1.,0.,0.),(0.,c,-s),(0.,s,c)))
def ry(d):
 a=radians(d);s,c=sin(a),cos(a)
 return np.array(((c,0.,s),(0.,1.,0.),(-s,0.,c)))
def rz(d):
 a=radians(d);s,c=sin(a),cos(a)
 return np.array(((c,-s,0.),(s,c,0.),(0.,0.,1.)))
def air(u):
 return ramp(u,.06,.643)*(1.-ramp(u,1.814,2.385))
def roll(u,style):
 k=hermite(u,((.0,.0,.0),(.425,-.543,.0),(.837,.159,1.21),(.967,.248,.0),
   (1.142,.116,.0),(1.421,.85,2.4),(1.541,1.,.0),(1.991,-.186,.0),(2.398,.0,.0)))
 b=hermite(u,((.0,.0,.0),(.384,.459,.0),(.762,-.346,.0),(.894,-.207,2.),
   (1.106,.798,.0),(1.556,-.903,.0),(2.128,.232,.0),(2.355,.0,.0)))
 if style.ease:
  k=hermite(u,((.05,.0,.0),(.443,-.369,.0),(.81,.044,1.),(.978,.176,.0),
   (1.129,.106,.0),(1.36,.722,2.95),(1.527,1.,.0),(1.866,.41,-2.2),(2.173,-.091,.0),(2.366,.0,.0)))
  if style.ease==2:
   k=hermite(u,((.05,.0,.0),(.452,-.468,.0),(.732,-.108,1.8),(.948,.116,.0),(1.177,.26,1.74),
    (1.393,.832,2.63),(1.49,1.,.07),(1.929,.198,-2.41),(2.194,-.053,.0),(2.363,.0,.0)))
  b=hermite(u,((.05,.0,.0),(.46,.741,.0),(.832,-.39,-.36),(.924,-.204,2.7),
    (1.092,.554,.0),(1.46,-.831,.0),(1.826,.22,.96),(2.109,.424,.0),(2.366,.0,.0)))
 return style.lean*k,style.bow*b
def channels(u,angle,sink,style):
 # Rotate the plane about the radial axis of the petal that meets the
 # finger. This keeps its projection calm even in a brisk gust.
 lean,pitch=roll(u,style)
 turn=rz(-angle-72.)@ry(lean)@rx(pitch)@rz(72.)
 flap=air(u);gust=pulse(u,1.046,1.438,1.96)
 for j in range(5):
  offset=min((j-1)%5,(1-j)%5)
  d=u-style.lag*offset
  lag=roll(d,style)[0]-lean
  k=sink if j==1 else 0.
  swing=pulse(d,.878,1.048,1.224)-.37*pulse(d,1.113,1.292,1.705)
  flex=style.give*swing*(1.,.461,.153)[offset]
  lift=style.fold*flap*(.626+.409*sin(1.13*j+u*5.67))+lag*.321*flap
  tilt=lift+flex
  twist=(.4*lag+style.fold*.414*sin(2.*j-6.*u))*flap
  basis=turn@rz(-72.*j)@rx(tilt)@ry(twist)
  centre=basis[:,1]*(.48*(1.-.104*k))
  axes=np.array([.3475*(1.+.073*k),.53*(1.-.104*k),.122])
  yield centre,basis,axes
 yield turn[:,2]*(.082*flap),turn,np.array([.224,.224,.111])
def matrices(u,angle,sink,style):
 m=np.tile(np.eye(4),(6,1,1))
 for j,(centre,basis,axes) in enumerate(channels(u,angle,sink,style)):
  m[j,:3,:3]=basis*axes[None,:]
  m[j,:3,3]=centre
 return m
def lenses(m):
 # Image conics are exact even at grazing angles.
 c=m[:,:2,3]*np.array([1.,-1.]);Q=m[:,:2,:3]*np.array([1.,-1.])[None,:,None]
 G=Q@Q.transpose((0,2,1))
 # The closed form square root is continuous when the principal
 # axes coincide at the button. It never swaps axes between frames.
 d=np.sqrt(G[:,0,0]*G[:,1,1]-G[:,1,0]*G[:,0,1])
 root=(G+np.eye(2)[None,:,:]*d[:,None,None])/np.sqrt(G[:,0,0]+G[:,1,1]+2*d)[:,None,None]
 return c,root,G
def support(m,d,j=1):
 c,_,g=lenses(m)
 w=g[j]@d
 return c[j]+w/(w@d)**.5
