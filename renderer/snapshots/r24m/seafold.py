"""Two travelling water waves. Track the white ferry at the centre of
buoyancy rather than pivoting about its bow or an arbitrary cel origin.
"""
from paper import *
from indicate import keys,xy,turn
from lampboat import Board
from afterglint import BEAD
import afterglint as image
import accordions as ps

def position(t):
 return keys(t,((191.215,293.,0.),(191.398,341.,233.),(191.786,503.,686.),
       (192.178,887.,1053.),(192.31,1024.,1010.),(192.609,1301.,715.),
       (192.956,1461.,182.),(193.33,1501.,95.),(194.416,1573.,64.)))
def weight(t):
 # Distance changes as the boat leaves the print.
 return keys(t,((191.254,0.,0.),(191.39,.596,2.98),(191.605,.893,.56),
         (191.837,1.081,1.31),(192.243,1.421,0.),(192.716,.898,-1.08),
         (193.153,.749,-.09),(194.416,.675,0.)))
def surface(x,t):
 u=t-192.247
 # Same two travelling ripples in both prints.
 return 766.+8.25*event(x,381.,540.)+21.*event(x,550.,820.)-9.67*cos(tau*((x-960.)/697.+u/2.45)) + 3.05*sin(tau*((x-977.)/363.+u/1.83))
def rock(t):
 z=weight(t)
 yaw=keys(t,((191.23,36.,0.),(191.68,28.,-21.),(192.208,1.8,-70.),(192.862,-24.,0.),(194.417,-18.,0.)))
 pitch=8.4-4.4*event(t,191.637,1.214)
 x=position(t)
 # Fit water height / slope over five stations along the keel.
 h=67.*z*cos(radians(yaw))
 y=np.array([surface(x+k*h,t) for k in (-1.,-.5,0.,.5,1.)])
 angle=degrees(atan(np.dot(y,[-1.,-.5,0.,.5,1.])/max(.1,2.5*h)))
 return x,y.mean()+1.8*z,z,yaw,pitch,angle
def cutline(x0,x1,f):
 if x0>=x1:return []
 n=max(2,round((x1-x0)/10.5))
 return [(x0+(x1-x0)*j/n,f(x0+(x1-x0)*j/n)) for j in range(n+1)]
def tide(v,t):
 if t<=190.944:
  image.pin(v,t)
  return
 m=S(t,190.944,191.507)
 g=S(t,191.341,191.832)
 wave=S(t,191.053,191.777)
 x0=lerp(1238.,ps.left(t).to_screen(0.,119.).real,S(t,190.945,191.202))
 x1=1764.-311.*m
 def f(x):
  return lerp(699.,lerp(758.,surface(x,t),wave),m)
 pts=cutline(x0,x1,f)
 v.poly(pts,mix(N,U,g),3.+1.67*g)
 # Raise the tip of the blue drop to the ribbon until it becomes
 # a circular negative for the second print.
 if t<191.783:
  size=.396+.039*event(t,191.223,.476)
  k=S(t,191.384,191.674)
  h=1.-S(t,191.633,191.779)
  arc=((0.,-55.),(30.4,-55.,55.,-30.4,55.,0.),(55.,30.4,30.4,55.,0.,55.),
        (-30.4,55.,-55.,30.4,-55.,0.),(-55.,-30.4,-30.4,-55.,0.,-55.))
  ink=mix(U,N,k)
  with v.at(x1,f(x1),size*h,-.84*(1.-S(t,190.932,191.077))-14.*event(t,190.977,.469)+11.8*event(t,191.447,.271)):
   with v.at(0.,83.*(1.-k)):
    path=[tuple(lerp(a,b,k)for a,b in zip(p,q))for p,q in zip(BEAD,arc)]
    v.curve([*path,()],ink)
    v.oval(-22.,26.-49.*k,12.,24.-9.*k,C)
    v.dot(-18.,48.-50.*k,4.,C)
def bridge(t):
 return S(t,191.697,192.109)*(1.-S(t,192.53,192.992))
def ribbon(v,t):
 h=bridge(t)
 if h<.0002:return
 a,b=ps.left(t),ps.right(t)
 x0=a.x
 x1=b.x
 # Use matching perspective apertures to fit the water to the white
 # margin of each photograph. Neither bank ends in mid-air.
 with v.at():
  for o in [a,b]:
   with_mask=v.c.getTotalMatrix()
   v.c.translate(*xy(ps.EYE))
   v.c.concat(o.film(-2.92))
   v.disc(0.,0.,ps.SIZE-.8,True)
   v.c.setMatrix(with_mask)
  width=35.*h
  def line(q):
   return surface(q,t)
  def band(q):
   return width*(.39+.61*event(q,x0,x1-x0)**.65)
  A=cutline(x0,x1,line)
  B=[(u,y+band(u))for u,y in A]
  v.poly(A+B[::-1],U,close=True)
  v.poly(A,U,4.67*h)
  for j,x in enumerate((803.,898.,1087.,1010.,1171.)):
   x+=17.*sin(t*6.52+j*2.18)
   y=band(x)*(.28+.42*(j%2))
   v.oval(x,line(x)+y,49.+18.*sin(4.6*t+j),3.46*h,C,.69*h)
def bow(v,t):
 x,y,z,yaw,pitch,angle=rock(t)
 if z<.005:return
 ribbon(v,t)
 # A foreshortened echo, followed by the broken stern wave.
 for j,(dx,dy,w)in enumerate(((-35.,.1,142.),(-89.,7.,108.),(-121.,14.,73.),(-78.,20.,46.))):
  a=dx+sin(t*6.+j)*7.
  v.oval(x+a*z,surface(x+a*z,t)+dy*z,(w+12.*sin(t*7.+j))*z,3.4*z,C,.94-j*.13)
 with v.at():
  pts=cutline(x-161.*z,x+165.*z,lambda u:surface(u,t))
  v.clipshape(polygon([(x-170.*z,y-184.*z),*pts,(x+174.*z,y-184.*z)]))
  with v.at(x,y,z,angle):Board(t,yaw,pitch).draw(v)
 line=cutline(x-63.*z,x+59.*z,lambda w:surface(w,t))
 v.poly(line,N,3.2*z)
