"""Layered and lit surface for the first portrait. Shape in the new cel
coordinates, articulated in space, then imaged through the camera in daylight."""
from daylight import *
import dayeyes as eyes
B=eyes.NAVY
SKIN=eyes.PEARL
PIN=384.+234.j

@lru_cache(1)
def base():
 s=sk.Surface(1254,896);c=s.getCanvas();c.clear(sk.ColorTRANSPARENT)
 v=Paper(c)
 # Extend the throat behind the collar and moving camera, on the same
 # surface as the chin. Both curves meet the original pen at y=589.
 v.curve([(555.8,582.),(554.8,616.,533.,626.,489.,628.),
   (529.,720.),(623.,859.),(753.,632.),
   (698.,631.,682.,621.,679.4,582.),()],B)
 v.curve([(559.25,580.),(558.4,616.,536.,630.,495.,632.),
   (528.,703.),(623.,836.),(746.,634.),
   (695.,637.,678.,621.,676.2,581.),()],SKIN)
 with v.at():
  v.clipshape(shape((.0,.0),(1254.,0.),(1254.,587.),(687.,587.),
      (683.,590.),(670.,590.),(667.,599.),(578.,598.),(575.,590.),(550.,590.),(546.,586.),(0.,586.),()))
  c.drawImage(imagefile('dawn'),.0,.0)
 return s.makeImageSnapshot().makeRasterImage()
@lru_cache(1)
def face(t):
 s=sk.Surface(1254,896);c=s.getCanvas();c.clear(sk.ColorTRANSPARENT)
 c.drawImage(base(),0.,0.)
 eyes.expression(Paper(c,t,1.),t)
 return s.makeImageSnapshot().makeRasterImage()

DT=1./480.
WIND=K(6.45,.1,6.97,.0,7.382,.53,7.828,.81,8.202,.34,
   8.757,.26,8.953,.66,9.244,.481,9.74,.166,10.746,.062,
   11.407,.04,11.738,.19,12.025,.322,12.32,.196,
   12.73,.48,13.332,.628,13.543,.24,13.982,.112,14.255,.096,
   14.598,.39,14.962,.246,15.378,.142,15.86,.272,16.223,.192)
@lru_cache(5)
def history(rate=1.):
 # A common gust is applied at different depths along each lock.
 # Pin, fringe, nape, outside strands and the flyaway at the temple.
 t0=6.481
 t=t0+np.arange(4788)*DT
 omega=np.array((25.112,21.33,16.811,11.94,9.98,8.14))*rate
 loss=np.array((.74,.65,.67,.621,.607,.574))
 u=np.zeros(len(omega));vel=u.copy()
 waves=[]
 for i,r in enumerate(t):
  drive=-.167*ROLL(r)+.29*THOUGHT(r)
  force=drive+1.14*WIND(r)
  if not i:u[:]=force
  vel+=DT*(omega**2*(force-u)-2.*omega*loss*vel)
  u+=vel*DT
  waves.append(u.copy()-drive)
 return t0,np.array(waves)
def breeze(t,rate=1.):
 start,w=history(rate)
 f=(t-start)/DT;j=max(0,min(int(f),len(w)-2))
 return lerp(w[j],w[j+1],sat(f-j))
class Weights:
 def __init__(self,x,y):
  self.x,self.y=x,y
  r=((x-583.)/229.)**2+((y-370.)/272.)**2
  face=158.*np.maximum(1.-r,.0)**.764
  nose=42.*np.exp(-.5*(((x-612.)/47.)**2+((y-423.)/74.)**2))
  protect=smooth(np.hypot(x-PIN.real,y-PIN.imag),62.,149.)
  self.top=smooth(y,233.,11.)*protect
  self.left=smooth(x,415.,214.)*protect
  self.right=smooth(x,744.,1061.)*smooth(y,595.,458.)
  self.bang=smooth(x,411.,521.)*smooth(x,788.,638.)*smooth(y,374.,260.)
  self.flair=smooth(x,774.,942.)*smooth(y,216.,287.)*smooth(y,467.,336.)
  self.nape=(smooth(x,554.,422.)+smooth(x,679.,811.))*smooth(y,420.,565.)
  self.cheek=smooth(abs(x-602.),56.,112.)*smooth(abs(x-605.),179.,119.)*smooth(y,331.,416.)*smooth(y,485.,438.)
  self.brow=smooth(abs(x-585.),52.,84.)*smooth(abs(x-585.),196.,116.)*smooth(y,199.,261.)*smooth(y,343.,302.)
  self.pulse=smooth(y,482.,571.)*smooth(y,613.,579.)*smooth(abs(x-615.),109.,57.)
  self.throat=smooth(y,551.,629.)
  z=31.+face+nose+18.*(1.-protect)+32.*self.bang-95.*self.top-97.*self.left
  z+=(-147.*self.right-81.*self.nape+29.*self.flair)
  z=lerp(z,80.,self.throat)
  self.rest=local(x,y,z)
 def place(self,q,rate=1.):
  p=self.rest.copy();t=q.t
  a,b,c,d,e,f=breeze(t,rate)
  lag=self.right
  p[...,0]+=self.top*3.34*a+self.left*6.14*c+lag*6.65*d+self.bang*2.63*b
  p[...,1]-=self.top*2.2*a+self.left*6.4*d+lag*28.63*e+4.63*self.bang*(b-a)
  p[...,2]+=self.top*4.4*a+self.left*3.25*d-lag*17.3*d+self.bang*5.47*b
  p[...,0]+=self.flair*(4.28*f-1.2*d)+self.nape*3.19*c
  p[...,1]+=self.flair*(8.14*f-4.5*d)-self.nape*6.67*e
  p[...,2]+=self.flair*(14.8*f-3.93*e)-self.nape*4.85*d
  smile=MIRTH(t)
  lids=BLINK(t)+q.eye*(smooth(self.x,557.,654.) if eyes.CLOSED else smooth(self.x,654.,557.))
  p[...,1]+=self.brow*(1.7*lids-2.06*smile)-self.cheek*(1.95*smile+2.65*lids)
  p[...,1]+=self.pulse*3.61*(smile-.82)
  p[...,2]+=self.cheek*(smile*2.43-.79*lids)
  return lerp3(q.head(p),q.rib(p),self.throat)

class Head(Material,Weights):
 def __init__(self,step=6.8):
  Material.__init__(self,base(),(160,0,1120,896),step)
  Weights.__init__(self,self.x,self.y)
 def act(self,v,q):
  self.draw(v.c,self.place(q),face(q.t),pm(C),sampler('linear'))
@lru_cache(3)
def head(step=6.8):return Head(step)
@lru_cache(128)
def site(z):return Weights(z.real,z.imag)
def trace(q,z):return point(site(z).place(q))
