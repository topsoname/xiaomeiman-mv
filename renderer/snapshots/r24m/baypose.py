"""Beneath the second round window. The cheek leans into the bridge of
the hand. The forearm and the other hand stay planted on the same sill.
The weight shifts through the blouse rather than a slide of the whole cel.
"""
from stagebody import *
from acting_curves import Curve as K
from indicate import xy
from baylight import base,profile,at_window

# Each action has one onset. The sunlight on the cheek, the breeze at
# the ends and the inhalation answer at different rates.
AIR=K(16.444,-.287,17.253,-.411,17.755,-.226,18.339,.804,18.499,.839,
      18.819,.48,19.243,-.183,19.682,-.26,20.361,.138,20.83,.23,21.336,-.035,21.857,-.471,
      22.246,-.509,22.663,-.221,23.291,.433,23.898,.2)
THOUGHT=K(16.201,-.74,17.473,-.688,17.878,-.508,18.062,-.22,18.321,.406,
     18.457,.51,18.627,.423,18.861,.291,19.201,.324,19.366,.35,
     19.831,.062,20.132,.012,20.58,.036,20.91,.046,21.183,.038,
     21.49,-.772,21.708,-1.096,22.057,-1.013,22.579,-.651,22.813,-.538,
     23.206,.217,23.61,.342,23.912,.3)
WIND=K(15.215,.0,16.512,.116,17.329,.155,17.712,.094,17.979,.259,18.195,1.213,
       18.385,.893981,18.843,.0,19.333,.126,19.506,.251,19.724,.227,
       20.015,.098,20.328,.044,20.912,.055,21.349,.271,21.663,.331,
       21.96,.157,22.471,.073,22.798,.143,23.111,.649,23.32,.46,23.643,.012)
T0=15.597
DT=1./480.
@lru_cache(10)
def gust(tempo=1.,damp=.621):
 # Integration is independent of frame rate. The slow bank at the rear
 # receives both the wind and the inertial motion of the head.
 w=tempo*np.array([22.16,16.07,13.82,10.04,8.361,6.818,5.275])
 h=np.array([.77,.713,.674,damp,damp*.956,damp*.937,damp*.882])
 out=[]
 v=np.zeros(len(w));u=v.copy()
 for t in T0+np.arange(4096)*DT:
  drive=-.27*THOUGHT(t)
  goal=drive+WIND(t)
  if not out:u[:]=goal
  v+=DT*((goal-u)*w*w-2.*w*h*v)
  u+=DT*v
  out.append(u.copy()-drive)
 return np.asarray(out)
def pressure(t,tempo,damp):
 track=gust(tempo,damp)
 f=(t-T0)/DT
 j=max(0,min(len(track)-2,int(f)))
 return lerp(track[j],track[j+1],sat(f-j))

def pt(x,y,z):return local(float(x),float(y),float(z))
CHEEK=pt(418.5,476.5,117.)
ELBOW=pt(251.,979.,96.)
BRACE=pt(906.,961.,229.)
SH=pt(817.,598.,76.)
CHEST=pt(770.,865.,4.)
PIN=pt(707.,228.,99.)
class Pose:
 def __init__(self,t,tempo=.98,damp=.621,amplitude=1.):
  self.t=t
  a=self.air=AIR(t)
  k=self.look=THOUGHT(t)
  self.wind=(pressure(t,tempo,damp)-.215)*amplitude
  self.close=at_window(t)
  # The face pivots very slightly around the contact in her palm.
  # The prop is quiet under her weight. Skin compresses at that pivot.
  self.head=Bone(CHEEK,Rxyz(.61*k-.23*a,-2.04*k,1.88*k-.329*a),CHEEK)
  self.rib=Bone(CHEST,Rxyz(.82*a,-.56*k,.922*k+.386*a),
          CHEST+vec(.84*a,-2.99*a,4.22*a))
  self.shoulder=self.rib.joint(SH,Rxyz(-.64*a,.42*k,-.26*k))
  self.brace=Bone(BRACE,align(SH-BRACE,self.shoulder(SH)-BRACE),BRACE)
  self.far=Bone(ELBOW,align(SH-ELBOW,self.shoulder(SH)-ELBOW),ELBOW)
@lru_cache(8)
def scene(t):return Pose(t)
class Binding:
 def __init__(self,x,y):
  # Rearward turn of the bob places the ends behind the plane of the
  # shirt. The two forearms are both nearer than that plane.
  self.x=x;self.y=y
  face=np.maximum(0.,1.-((x-558.)/222.)**2-((y-322.)/218.)**2)**.662
  face=144.*face+54.*smooth(x,570.,404.)*smooth(y,251.,336.)*smooth(y,452.,395.)
  self.fall=smooth(y,444.+(x-585.)*.023,606.+(x-585.)*.06)
  self.free=smooth(y,932.,858.)
  self.support=smooth(x,546.-.321*(y-466.),467.-.337*(y-466.))*smooth(y,410.,510.)
  self.touch=1.-(1.-smooth(np.hypot((x-390.)*.98,y-434.),74.,142.)*smooth(x,367.,432.))*smooth(y,286.,362.)
  self.deep=smooth(x,724.,1201.)*smooth(y,549.,413.)
  self.rim=smooth(x,891.,1188.)*smooth(y,466.,588.)*smooth(y,752.,656.)
  self.clasp=smooth(x,593.,674.)*smooth(y,442.,371.)*smooth(y,41.,107.)
  self.shoulder=smooth(x,612.,781.)
  self.elbow=smooth(y,593.,914.)*smooth(x,687.,816.)
  self.backarm=smooth(x,641.,406.)*smooth(y,569.,849.)
  # The flower is pinned well inside the static root of the hair.
  protect=smooth(np.hypot(x-710.,y-228.),67.1,167.)
  self.front=smooth(x,554.,312.)*smooth(y,341.,238.)*protect
  self.top=smooth(y,170.,32.)*protect
  self.fringe=smooth(x,391.,538.)*smooth(x,683.,527.)*smooth(y,283.,159.)*protect
  self.hook=smooth(x,862.,1091.)*smooth(y,393.,265.)*smooth(y,105.,223.)*protect
  self.temple=smooth(x,491.,565.)*smooth(x,688.,598.)*smooth(y,319.,462.)*smooth(y,570.,492.)
  self.nape=smooth(x,620.,701.)*smooth(x,1125.,913.)*smooth(y,353.,465.)*smooth(y,559.,495.)
  self.tip=smooth(x,907.,1218.)*smooth(y,137.,234.)*smooth(y,492.,326.)
  self.brow=smooth(x,465.,511.)*smooth(x,595.,542.)*smooth(y,198.,253.)*smooth(y,288.,256.)
  self.blush=smooth(x,421.,486.)*smooth(x,576.,501.)*smooth(y,326.,363.)*smooth(y,410.,383.)
  self.silk=smooth(x,550.,617.)*smooth(x,729.,626.)*smooth(y,697.,812.)*smooth(y,934.,801.)
  distance=np.hypot(x-418.5,y-476.5)
  self.anchor=smooth(distance,35.,90.)
  z=41.+face+23.*self.clasp-173.*self.deep-106.*self.top-48.*self.nape
  z=lerp(z,117.,1.-self.anchor)
  z=lerp(z,8.+105.*self.shoulder-175.*self.rim+91.*self.silk,self.fall)
  z=lerp(z,121.,self.support)
  z=lerp(z,242.,1.-self.free)
  self.rest=local(x,y,z)
 def place(self,q):
  a,b,c,d,f,g,h=q.wind
  k=q.look;air=q.air
  p=self.rest.copy()
  # Wind travels over the crown before catching the far tips.
  p[...,0]+=9.*c*self.front+2.76*b*self.fringe+2.23*a*self.top
  p[...,1]-=8.55*d*self.front+4.6*c*self.fringe+3.43*b*self.top
  p[...,2]-=4.45*d*self.front-1.56*b*self.fringe+4.31*b*self.top
  p[...,0]+=4.36*d*self.temple+6.12*f*self.nape
  p[...,1]-=2.25*d*self.temple+10.32*g*self.nape
  p[...,2]+=2.25*d*self.temple-6.51*g*self.nape
  p[...,0]+=self.deep*(9.*d+3.82*g)+self.hook*(3.2*h-2.*f)
  p[...,1]-=self.deep*(26.86*f+18.42*g)+self.hook*(17.2*g-12.27*c)
  p[...,2]-=self.deep*26.43*f-self.hook*(21.26*g-10.42*c)
  p[...,1]+=self.tip*(24.03*c-23.07*h)
  p[...,0]+=self.tip*(9.*d-6.46*h)
  p[...,1]+=self.brow*(q.close*1.8-1.1*k)-self.blush*(1.75*q.close+.86*k)
  p[...,0]+=self.silk*1.88*c+self.rim*4.3*g
  p[...,1]-=self.silk*(1.21*air+.777*d)+self.rim*14.21*h
  p[...,2]+=self.silk*3.71*d-self.rim*8.6*g
  body=lerp3(q.rib(p),q.shoulder(p),self.shoulder)
  body=lerp3(body,q.brace(p),self.elbow)
  body=lerp3(body,q.far(p),self.backarm)
  skull=lerp3(self.rest,q.head(p),self.touch)
  out=lerp3(skull,body,self.fall)
  return lerp3(self.rest,out,self.free*(1.-self.support)*self.anchor)
class Side(Material,Binding):
 def __init__(self,step):
  Material.__init__(self,base(),(180,2,1285,1024),step)
  Binding.__init__(self,self.x,self.y)
 def act(self,v,q):
  self.draw(v.c,self.place(q),profile(q.t),pm(C),sampler('linear'))
@lru_cache(4)
def lady(step=6.61):return Side(step)
@lru_cache(86)
def landmark(x,y):return Binding(float(x),float(y))
def track(q,x,y):return complex(*project(landmark(x,y).place(q)))
