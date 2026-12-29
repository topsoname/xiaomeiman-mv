"""A little breath of gold. The red flower is visible through its center."""
from graphics import *
from voyage import jet_origin,bez
from voyage_whale import pathxy
BLOW=1.1325
FALL=1.42
def flower(t):
 a=res(t,FALL,3.25)
 x,y,dx,dy=jet_origin(FALL)
 p=complex(bez(x,x+.34*dx,839,791,a),bez(y,8,130,149,a))
 return p,(18+28*a)*fly(a,0,.23),bez(-53,20,99.47,71,a)
def curl(launch,j,t):
 # The light hesitates as it leaves the fast-moving crown. The outer
 # two arcs turn apart as their reflected stars condense.
 origin,velocity=launch
 age=max(0.,t)
 lean,lift,roll=((-81.,254.,-73.),(-14.,289.,8.),(91.,216.,116.))[j]
 gust=1.-exp(-2.89*age)
 dt=age-(1.-exp(-1.69*age))/1.69
 return origin+(.212*velocity+complex(lean,-lift))*gust+dt*complex(roll,108.)
@lru_cache(2)
def arms():
 paths=[]
 for j in (0,1,2):
  arc=[]
  for i in range(10):
   t=BLOW+(.024,0.,.008)[j]+.061*i+.007*sin(j*.7+i*1.91)
   x,y,vx,vy=jet_origin(t)
   arc.append((t,(complex(x,y),complex(vx,vy))))
  paths.append(arc)
 return paths
def sep(p,f,r):
 # Keep a small negative space around the flower so that warm marks
 # are separated against the night ink.
 return lerp(1.,S(abs(p-f)-r*1.23,12.,48.),S(r,1.,13.))
def reed(v,p,r,a,tone):
 if a<.006 or abs(p[-1]-p[0])<1.:return
 d=np.gradient(p)
 n=d*1j/np.maximum(.1,np.abs(d))
 q=np.r_[p+n*r,(p-n*r)[::-1]]
 v.path(pathxy(np.c_[q.real,q.imag],True),tone,0.,a)
def wisp(v,t,j,arm,f,r,density):
 # The plume is a time history of points on a moving curve. Interpolate
 # the origin between the adjacent samples, then advect each parcel.
 a=t-arm[0][0]
 if a<=0. or a>.708:return
 dt=np.linspace(min(a,.416),max(.0,a-.402),47)
 e=t-dt
 times=np.array([i[0] for i in arm])
 xy=np.interp(e,times,np.array([z[0] for _,z in arm]))
 uv=np.interp(e,times,np.array([z[1] for _,z in arm]))
 p=np.array([curl((x,d),j,s)for s,x,d in zip(dt,xy,uv)])
 if a<=.402:
  x,y,_,_=jet_origin(t)
  p[-1]=complex(x,y)
 g=np.sin(np.linspace(0.,pi,len(dt)))
 h=np.array([sep(z,f,r)for z in p])
 thick=(7.9,9.2,5.1)[j]
 turn=(j-1)*(.5+.5*np.sin(29*dt))
 p+=g**2*(3.1+2.6*turn)*(1-1j)
 alpha=S(a,.0,.076)*(1.-S(a,.168,.625))
 w=g**.81*thick*h*S(a,.0,.115)
 reed(v,p,w*(2.11-.61*turn),density*alpha*.179,L)
 reed(v,p,w*(.52+.31*np.cos(dt*24+j)),density*alpha*.83,C)
def glitter(v,t,k,j,node,f,r):
 if k not in ((1,2,3,6,7,9),(0,1,3,4,5,6,7),(0,2,3,8))[j]:return
 e,L0=node
 dt=t-e
 age=dt/(.966+.16*cos(1.9*k+.3*j))
 if not .0<age<1.:return
 p=curl(L0,j,dt)
 angular=4.7*j-2.1*k+(1-exp(-2.8*dt))*3.37*(-1 if j==2 else 1)
 p+=min(1.,dt*5)*((6+66*age)*complex(cos(angular),.63*sin(angular)))+53j*age*age
 if k==(1,0,2)[j]:p+=(0.,-9j,1.+1j)[j]*event(age,.02,.81)
 if (j,k)==(2,3):p+=(9.-7j)*event(age,.01,.74)
 z=sin(pi*age)**.65*(1.-k*.052)*sep(p,f,r)
 if z<.003:return
 if k==(1,0,2)[j]:
  rr=z*(14+3.4*j)
  v.star(p.real,p.imag,rr,P,1,23*age,1.23)
  v.star(p.real,p.imag,rr*.46,C,1,23*age,1.23)
 else:v.dot(p.real,p.imag,z*(5.2+2.3*sin(8*j+4.42*k)),C)
def breeze(v,t,density=.79):
 if t<BLOW-.095 or t>2.94:return
 f,r,_=flower(t)
 for j,arm in enumerate(arms()):
  wisp(v,t,j,arm,f,r,density)
  for k,node in enumerate(arm):glitter(v,t,k,j,node,f,r)
 if t<BLOW+.129:
  a=event(t,BLOW-.09,.18)
  x,y,_,_=jet_origin(t)
  v.star(x,y-4,27*a,P,1,-22+47*a,1.48)
  v.star(x,y-4,12*a,C,1,-22+47*a,1.48)
