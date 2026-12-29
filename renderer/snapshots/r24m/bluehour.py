"""From a smile seen in profile to the same closed lashes in three quarters.
The camera follows her eyeline before changing its point of interest.
"""
from paper import *
from indicate import xy
from acting_curves import Curve as K
import raingaze as rg
import stagebody as st
from stagebody import smooth,local,project,vec,Bone,Rxyz

START=199.083
EYE=505.+565.j
CLIP=711.+373.j
CHIN=473.+905.j
PITCH=K(198.98,6.2,199.112,4.7,199.37,2.42,199.618,-2.61,199.746,-2.81,
 199.926,-1.82,200.14,-1.66,200.442,-6.56,200.551,-6.35,200.823,-1.92,
 201.33,2.16,201.831,1.95)
YAW=K(198.93,-5.,199.084,-4.81,199.579,-.7,199.803,-1.33,200.31,-3.56,
 200.516,-3.78,200.941,2.92,201.222,3.26,201.793,2.08)
ROLL=K(199.,17.99,199.083,16.66593,199.364,12.84,199.692,9.71,
 199.965,10.37,200.43,14.28,200.617,13.753,201.047,8.56,201.416,7.99,201.741,8.45)
SHOULDER=K(198.963,2.2,199.271,-.74,199.536,.2,199.765,-.34,199.921,2.83,
 200.231,-1.18,200.436,4.91,200.653,.15,201.11,-1.7,201.577,-2.28,201.748,-1.23)
# Delayed rotation of the long wisps, cropped fringe and red tie. The
# first frame has a small pre-roll so changing the order of exposures
# never changes the state of the hair.
@lru_cache(1)
def impulse():
 tt=198.896+np.arange(1481)/480.
 omega=np.array([21.6,18.3,14.86,11.54])
 loss=np.array([.55,.6,.54,.63])
 x=np.full(4,ROLL(tt[0]))
 u=np.zeros(4)
 result=[]
 for t in tt:
  w=t-199.083
  a=ROLL(t)
  target=a+np.array([0.,0.,0.,.31*SHOULDER(t)])+(.79*sin(7.8*w+.377)+.61*sin(9.36*w-1.33))*np.array([1.,1.63,2.71,1.98])
  u+=((target-x)*omega**2-2.*loss*omega*u)/480.
  x+=u/480.
  result.append(x-a)
 return tt,np.array(result).T
@lru_cache(48)
def bending(t):
 tt,a=impulse()
 return tuple(np.interp(t,tt,v)for v in a)
def hair(t):
 a,b,c,d=bending(t)
 return (-1.76*a,-1.66*b,-1.51*b+.61*a)

def bell(x,y,c,d,w,h):
 r=((x-c)/w)**2+((y-d)/h)**2
 return np.maximum(0.,1.-r)**2
def bowl(x,y):
 plane=1.-((x-442.)/375.)**2-((y-518.)/482.)**2
 tip=bell(x,y,361.,689.,131.,156.)
 lobe=bell(x,y,619.,573.,285.,189.)
 f=1.-smooth(x,503.,871.)
 z=(44.+175.*np.sqrt(.11+.89*np.maximum(0.,plane)))*f+39.*tip-13.*lobe
 z=z*(1.-smooth(y,728.,1006.))-59.*smooth(x,702.,1230.)
 z+=59.*bell(x,y,827.,1224.,197.,274.)
 return local(x,y,z)
class Skin:
 def __init__(self,x,y):
  self.x,self.y=np.broadcast_arrays(np.array(x,float),np.array(y,float))
  x=self.x;y=self.y
  self.xyz=bowl(x,y)
  self.body=smooth(y-.035*(x-516.),788.,1118.)
  self.chin=smooth(y,724.,848.)*smooth(x,237.,328.)*(1.-smooth(x,565.,715.))*(1.-smooth(y,884.,956.))
  self.cheek=bell(x,y,309.,697.,59.,76.)+bell(x,y,542.,654.,79.,83.)
  self.air=(smooth(x,754.,1247.)*(1.-smooth(y,588.,975.))+smooth(-x,-223.,4.)*.49*smooth(y,175.,520.)*(1.-smooth(y,618.,891.)))
  self.free=smooth(y,886.,1219.)*smooth(x,890.,1238.)
  self.ends=self.air*smooth(x,811.,1204.)
  self.curl=bell(x,y,574.,761.,53.,85.)
 def position(self,t):
  x,y=self.x,self.y
  a=PITCH(t)
  b=YAW(t)
  d=ROLL(t)
  breath=SHOULDER(t)
  f=rg.act(t)
  p=self.xyz.copy()
  p[...,1]+=self.chin*(f.breath*29.+.43*f.smile)-self.cheek*(f.joy+f.smile*.52)*3.86
  p[...,0]-=self.chin*(f.breath*3.9)
  short,medium,long,tail=bending(t)
  gust=t-START
  air=gust*6.429-x*.0068+y*.0008
  p[...,1]+=self.air*(7.*np.sin(air)+3.9*np.cos(air*1.73)+2.6*np.cos(13.61*gust-.0071*x))
  p[...,0]+=self.air*(5.*np.sin(air*1.68+1.14))
  p[...,1]+=self.ends*long*5.8
  p[...,0]+=self.ends*long*1.23+self.curl*medium*1.61
  p[...,1]+=self.curl*short*1.06
  p[...,1]+=self.free*(9.*np.cos(air)+tail*3.88)
  p[...,2]+=self.air*(24.*np.cos(air)+medium*2.44)
  joint=local(548.,862.,46.)
  up=Bone(joint,Rxyz(a,b,d),joint+vec(1.78*breath,-2.93*breath,2.6*breath))
  low=Bone(joint,Rxyz(breath*.23,-2.1,.33*breath),joint+vec(1.78*breath,-2.93*breath,2.6*breath))
  return up(p)*(1.-self.body[...,None])+low(p)*self.body[...,None]
class Portrait(st.Material,Skin):
 def __init__(self,step):
  st.Material.__init__(self,imagefile('seamist'),(0,0,1254,1254),step)
  Skin.__init__(self,self.x,self.y)
 def print(self,v,t,material):
  q=self.position(t)
  self.draw(v.c,q,material,pm(C),sampler('linear'))
@lru_cache(3)
def actor(step=8.364):return Portrait(step)
@lru_cache(8)
def feature(z):return Skin(z.real,z.imag)
def mark(z,t):return complex(*project(feature(z).position(t)))
def pan(t):
 j=S(t,199.083,199.852)
 h=S(t,199.343,201.592)
 b=SHOULDER(t)
 eye=1169.05+484.38j+complex(149.*j+45.*h,11.*j-39.*h-2.1*(b-SHOULDER(199.083)))
 s=1.037443+.055*j+.191*h
 return eye-s*mark(EYE,t),s
COVERS=((651.,349.,59.2,48.4,-1.),(715.,301.,48.,44.6,0.),(771.,351.,57.,45.8,-4.),
        (662.,417.,50.,57.,16.),(751.,423.,49.,54.,-21.))
def replacepin(c,t,r=92.2):
 navy=0xff152549
 for x,y,rx,ry,d in COVERS:rg.oval(c,x,y,rx,ry,d,navy)
 rg.oval(c,711.,373.,88.,81.,0.,navy)
 if r<1:return
 c.save()
 c.translate(710.48,372.28)
 c.rotate(1.13+1.29*sin((t-199.11)*7.7))
 for j in range(5):
  g=1.+sin((t-199.083)*8.31-1.3*j)*.022
  rg.oval(c,0.,-.603*r,.372*r,.414*r*g,0.,R)
  c.rotate(72.)
 rg.oval(c,0.,0.,.253*r,.25*r,0.,rg.SKIN)
 c.restore()
def ink(v,t):
 v.c.drawImage(imagefile('seamist'),0.,0.,sampler('linear'))
 rg.clean(v.c,t,hair(t))
 replacepin(v.c,t)
def girl(v,t,d,s):
 tex=st.matte(imagefile('seamist'),lambda p,i:ink(p,t))
 with v.at(*xy(d),s):
  actor().print(v,t,tex)
