"""An open jar on three occasions. The same six lights collected by the
shore can be seen through the glass when they fall into the sky again."""
from paper import *
from seawater import Jar,INNER,LIP,radius
from ripple import Pool,launch
from functools import lru_cache
import numpy as np

# Arrival at the water (not the second, narrower opening at the rim).
CONTACT=(104.82,105.12,105.27,105.50,105.75,106.11)
FRACTION=.686
TYPES=(0,1,2,1,0,1)
WET=0xff76afe9
SEA=0xff4e83e3
SKY=0xffcae5fc
LIGHT=0xfffff6dc
GOLD=0xffffcb5b
BOTTLE=0xff192d54

def received(t):
 return sum(S(t,at-.021,at+.146) for at in CONTACT)
def gift(v,x,y,kind,r,theta,outline=False):
 if kind==1:
  v.star(x,y,r*1.23,GOLD,1,theta,.83)
  v.dot(x,y,r*.178,C)
 else:
  if outline and kind==2:v.flower(x,y,r+4.6,U,None,theta)
  v.flower(x,y,r, R if kind==0 else C, C if kind==0 else R,theta)

@lru_cache(64)
def samples(a,b,n):return np.linspace(a,b,n)

# Draw the inside of the far rim, then the falling keepsakes, then the
# outside of the near rim. Thin sky reflections always stay on the glass.
def rim(v,m,front,night):
 a=samples(0.,pi,87) if front else samples(pi,tau,87)
 edge=C if night else N
 top=L if night else C
 if not front:
  p=m.hoop(LIP,samples(0.,tau,158),-11.3)
  ink=(0xff29426d if night else 0xff7aabe4)
  v.poly(p,ink,close=True)
  with v.at():
   v.clipshape(polygon(p))
   v.poly(p+m.axis(0,9.1*m.k),(0xff17294e if night else 0xffdeecf9),close=True)
 q=m.hoop(LIP,a,19.)
 b=q+m.axis(0,24.9*m.k)
 p=m.hoop(LIP,a,-12.)
 if front:
  v.poly(np.r_[q,b[::-1]],SKY if night else C,close=True)
  v.poly(np.r_[q[5:17],b[5:17][::-1]],L if night else SKY,close=True)
  x=m.axis(0.,5.5*m.k)
  v.poly(q[-28:-11]+x,L if not night else C,3.85)
  v.poly(q[-9:-7]+x,L if not night else C,3.85)
  v.poly(b,edge,6.1)
  v.line(*q[0],*b[0],edge,5.7)
  v.line(*q[-1],*b[-1],edge,5.7)
 v.poly(np.r_[q,p[::-1]],top,close=True)
 v.poly(q,edge,4.87)
 v.poly(p,edge,3.33)
def cord(v,m,sway=0.,tab=-8.,night=False):
 tint=C if night else N
 v.poly(m.hoop(-173.,samples(.02,pi-.02,85),1.),tint,4.37)
 v.poly(m.hoop(-161.,samples(.02,pi-.02,85),1.),tint,3.32)
 label(v,m,sway,tab,night)
def label(v,m,sway,tab,night=False):
 tint=C if night else N
 x,y=m.hoop(-166.,.48,1.)
 with v.at(x,y,1,m.angle):
  v.curve([(-5,-7),(-7,-3,-8,2,-4,9),(4,11,8,3,5,-5),(0,-9,-5,-7)],tint)
 with v.at(x,y,1,sway):
  v.line(0,0,0,42,N,6.68)
  with v.at(0,54,1,tab):
   v.curve([(-40,-9),(-28,-21),(28,-21),(40,-9),(40,90),
      (40,96,35,96),(-35,96),(-40,96,-40,90),()],R)
   v.dot(0,0,7.9,N)
   v.flower(0,46,30,C,R,-19)
   v.bar(0,83,23,0,C,2.4,.68)
  v.line(0,0,0,54,C,3.17)
  v.dot(0,-.5,5.39,tint)
  v.bar(0,-.5,4.2,28,N if night else C,2.12)
def jarwall(v,m,night=False):
 edge=C if night else N
 body=m.silhouette()
 # Weakly tinted, with opposing light and shadow on the two thicknesses.
 v.poly(body,L if night else 0xffd9edfd,0,.16 if night else .53,True)
 with v.at():
  v.clipshape(polygon(body))
  v.poly(m.silhouette(9.),L if night else C,15.,.34,True)
  v.poly(m.silhouette(20.),U,5.,.3,True)
 rim(v,m,False,night)

def fluid(v,m,t,impact=0.,night=False):
 if m.fill<.00015:return None
 def swell(x):
  k=x*(1./216)
  return (1.-np.clip(k*k,0.,1.))*(np.cos(.021*x+4.1*t)*6.6+impact*11*np.cos(.047*x-16*t))
 waves=m.section(wave=swell)
 if not waves:return None
 with v.at():
  v.clipshape(polygon(m.silhouette(INNER)))
  for back,front in waves:
   # Extend the plane out of sight under the rounded wall.
   f,g=back[0],back[-1]
   slope=sin(radians(m.lean))
   poly=np.vstack([(-620,f[1]-slope*(620+f[0])),back,
                   (620,g[1]+slope*(620-g[0])),(620,522),(-620,522)])
   v.poly(poly,0xff699eeb if night else WET,close=True)
   v.poly(np.r_[back,front[::-1]],SKY if night else 0xffb4dffd,0,.91,True)
   v.poly(front,C,4,.96)
   v.poly(back,C,2.5,.68)
   a=len(back)
   if a>20:
    v.poly(back[a*5//9:a*7//9]*.47+front[a*5//9:a*7//9]*.53,C,3.5,.88)
 return waves[len(waves)//2]

def shine(v,m,t,night=False,sway=-15.,tab=-10.):
 body=m.silhouette()
 # A sliver of blue turns into the floor reflection at the thick base.
 with v.at():
  v.clipshape(polygon(body))
  v.poly(m.hoop(287.,samples(.46,2.75,80),0.),N if not night else C,3.,.33)
  v.poly(m.hoop(292.,samples(.87,2.13,80),-15.),C,5.4,.88)
  x0=201.+8.*sin(t*1.13)
  with v.at(0,0,1,m.angle):
   v.curve([(-x0,-20.),(-x0+2.,18.,-x0,116.,-x0-3.,151.)],C,13.)
   v.dot(-x0-3,174.,7.85,C)
   v.curve([(-195,-68),(-180,-97,-158,-93,-144,-118)],C,8.5)
   v.curve([(208.,188.),(207,241,197,264,161,273)],C,9.1)
   v.dot(140,279,5.4,C)
  for i in range(5):
   w=4.8 if i%2==0 else 3.9
   y=43.+i*28
   v.poly(m.hoop(y,samples(.439,.594+(i%2==0)*.093,9),-8),N if not night else C,w,.85)
 c=C if night else N
 with v.at():
  # The two ends of the side contour terminate inside the thickness of
  # the lip, not at the exposed top of the cut glass.
  v.clipshape(polygon(m.axis(np.array([-369.,369.,369.,-369.]),np.array([-199.*m.k,-199.*m.k,472.,472.]))))
  v.poly(body[:len(body)-45],c,8.4,1,False)
 rim(v,m,True,night)
 cord(v,m,sway,tab,night)

def petal(v,x,y,r,color):
 with v.at(x,y,r):
  v.curve([(0,-1.58),(-.08,-.91,-.85,-.33,-.85,.22),
      (-.85,1.36,.85,1.36,.85,.22),(.85,-.37,.14,-.93,0,-1.58),()],color)
  v.bar(-.37,.25,.34,85,C,.146)
  v.dot(-.31,-.13,.086,C)

# Local entry trajectories, all through the opening, and target anchors.
LANES=(-51.,-12.,78.,-67.,63.,-76.)
LAYOUT=((-132.,.807,42.),(12.,.854,40.),(131.,.566,36.),
        (-40.,.348,39.),(68.,.221,38.),(-149.,.192,35.))
@lru_cache(None)
def hit_y(i):
 t=CONTACT[i]
 m=daystate(t)
 return float(Pool(m,t,CONTACT,LANES).elev(LANES[i]))-(35.65 if not i else 0.)
def drift(v,m,t,i,x,y,r,a=1.):
 with v.at():
  v.clipshape(polygon(m.silhouette(INNER)))
  gift(v,x,y,TYPES[i],r*a,41*t+72*i)

def position(m,now,i,age):
 tx,ty,r=LAYOUT[i]
 q=out(age/.32*(.26+.74*S(age,-.016,.092)))
 px=lerp(LANES[i],tx+6*cos(now*4.9+i*3),q)
 if i==1:px-=28*event(now,.30,.39)
 if i==3:px+=26.5*event(now,1.052,.5)-6.3*event(now,.774,.318)
 if i==5:px-=15*event(age,0,.26)
 goal=lerp(m.h,272,ty)
 py=lerp(hit_y(i),goal,q)+sin(q*pi)*(12 if i else 7)+q*5*sin(4*now+12*i)
 if not i:
  py=lerp(hit_y(i)+4.85*event(age,0.,.078),min(py,251.),S(age,0.,.113))
 elif i==1:py=min(py,252.)
 return px,py,r*(1.-.27*event(age,0.,.237))
def daystate(t):
 fill=FRACTION/6*received(t)
 lean=sum((-1.)**j*1.5*event(t,c-.04,.34) for j,c in enumerate(CONTACT))*S(t,104.822,104.916)
 return Jar(0.,fill,lean,8.49)
def approach(i,age):
 q=res(age,-.478,0.)
 x=LANES[i]+(1.-q)*24*cos(i*5)
 if i in (2,4):x-=27.*(1.-S(q,.753,1.0))
 return x,lerp(-532.,hit_y(i),q*q),q
def swing(t,d=.066):
 u=t-CONTACT[0]
 def drive(t):
  base=-23.-3.8*cos(4.1*t-1.87)
  for k,a in enumerate(CONTACT):
   b=t-(a-CONTACT[0])
   if b<=0.:continue
   base+=S(b,0,.031)*exp(-4.61*b)*sin(13.4*b)*(7.9,4.68,-7.1,7.56,-6.8,7.45)[k]
  return base
 parent=drive(u)
 whisk=2.7*cos(u*5.7+.43)
 total=-13.+.96*(drive(u-d)+23.)+whisk
 return parent,total-parent
@lru_cache(None)
def trails(i):
 def instant(u):
  t=CONTACT[i]+u
  return Pool(daystate(t),t,CONTACT,LANES)
 return tuple(launch(instant,i,j) for j in (0,1))
def bloom(v,now,i,age,x,y,r):
 # The petal sails intact. The changing outline is on the water side.
 kind=TYPES[i]
 z=41*now+72*i
 if kind!=1:
  turn=now*147.
  delta=round(((CONTACT[i]-CONTACT[0])*106.-72*i)/72.)*72.
  theta=lerp(turn,z+delta,S(age,-.006,.171))
  size=lerp(41.+9.*age/.478,r,S(age,-.012,.066)) if age<.066 else r
  if kind==2 and age<.067:v.flower(x,y,size+4.6*(1.-S(age,-.002,.067)),U,None,theta)
  gift(v,x,y,kind,size,theta)
  return
 # A glint grows inside the drop, exposing the gold point as the blue
 # spreads into the water. The pinprick in the core stays on the same path.
 k=S(age,-.014,.052)
 cover=1.-S(age,.0001,.057)
 if cover>.0001:
  size=(37+5.*age/.478)*cover
  squash=1.-.73*k
  with v.at(x,y,1+.47*k,0,squash):
   petal(v,0,0,size,U)
 if k>.0001:
  gift(v,x,y,kind,r*(k+.198*event(age,.008,.094)),z-18*(1.-k))
def charm(v,m,t,i):
 now=t-CONTACT[0]
 at=CONTACT[i]
 kind=TYPES[i]
 age=t-at
 if age<-.478:return
 if age>=0:
  px,py,r=position(m,now,i,age)
  with v.at():
   v.clipshape(polygon(m.silhouette(INNER)))
   bloom(v,now,i,age,px,py,r)
 else:
  a,b,q=approach(i,age)
  if not i and 104.619<t<104.688:
   v.line(a,b-62.,a+.23,b-62.-32*event(t,104.619,.069),N,2.92,.83*event(t,104.619,.069))
  if i and b<-165.:
   v.line(a,b-62.,a+.23,b-94.,N,2.92,event(age,-.407,.3)*(1.-S(b,-257.,-165.)))
  if age<-.016:
   if kind==1:petal(v,a,b,32+5*q,U)
   else:gift(v,a,b,kind,32.+9*q,now*147,True)
  else:bloom(v,now,i,age,a,b,LAYOUT[i][2])
def collect(v,x,y,scale,t,first=True,mode=1):
 now=t-CONTACT[0]
 m=daystate(t)
 with v.at(x,y,scale):
  jarwall(v,m)
  m0=Pool(m,t,CONTACT,LANES)
  m0.body(v)
  if mode:
   for i,at in enumerate(CONTACT):
    if not -.012<t-at<.319:continue
    for jet in trails(i):jet.draw(v,m0,mode)
  for i,at in enumerate(CONTACT):
   if not i and not first:continue
   age=t-at
   charm(v,m,t,i)
   if not mode and -.035<age<.29:
    p=event(age,-.035,.325)
    for z in (-1,1):
     v.dot(LANES[i]+(40+116*age)*z,lerp(hit_y(i),m.h,.59)-37*p,6.5*p,C)
  shine(v,m,now,False,*swing(t))

# Three reflections sound after the three water notes. Each stays within
# the disk in a region free of letterforms, glass, cord and paper tag.
def notes(v):
 for i,(x,y,r) in enumerate(((1702.,490.,29.),(974.,430.,33.),(1649.,350.,37.))):
  age=v.t-CONTACT[2*i+1]
  a=event(age,-.048,.355)**.75
  if a<.001:continue
  v.star(x,y-36*age,r*a,U,1,9+146*age,1.15)
  v.dot(x+(-33 if i==1 else 33),y+38-66*age,5.86*a,U)
def handle(v):
 v.sing('collect',376,398,178,N,'m900',1.17,0,2,r=-3,how='bloom')
 v.sing('collect',492,633,151,[N,U_ON_SKY,N,U_ON_SKY],'m900',1.14,2,6,how='hit',lead=(.211,.211,.211,.303))
