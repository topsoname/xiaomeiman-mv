"""A kitten leaning into her cheek in the last photograph."""
from nestline import *
import kitlook as cat
import doze

# As in the preceding shot, the black ear is anatomically on the right.
# The tips rock around the auricular bases, never around the nose.
RIGHT=local(162.,687.,213.)
LEFT=local(343.,632.,110.)
ROLL=K(204.006,-10.2,204.344,-8.2,204.596,-3.86,204.85,-6.8,
       205.39,-9.1,205.883,-6.4,206.352,2.65,206.619,1.18,
       206.937,.24,207.207,-3.48,207.59,-.79,208.464,-.23)
SWIVEL=K(204.007,-2.7,204.314,-3.16,204.697,3.9,204.948,.731,
       205.535,-4.27,205.973,-1.8,206.403,1.65,206.88,9.3,
       207.219,14.7,207.594,12.6,208.45,11.7)
LID=K(204.163,.836,204.632,.986,204.87,.926,205.313,.87,205.83,.955,
       206.336,.834,206.598,.775,206.704,.607,206.807,.078,206.875,.0)
LINE=K(205.633,.88,205.86,.67,206.2,.123,206.276,.0,206.533,.1,206.822,.38,207.067,1.,207.548,.825,208.619,.74)
# The tangent at (450,690) runs along the young woman's cheek.
HULL=[(111.,754.),(117.,673.,188.,623.,282.,623.),
      (357.,623.,414.,644.,450.,690.),
      (468.,713.,482.,736.,478.,769.),
      (471.,838.,403.,873.,294.,877.),
      (170.,882.,94.,845.,111.,754.),()]
FRONT=[(236.,649.),(207.,625.,130.,589.,103.,598.),
       (82.,604.,74.,696.,114.,758.),(125.,777.,183.,769.,214.,721.),()]
SPOT=[(113.,616.),(117.,610.,171.,628.,207.,658.),
      (176.,677.,150.,701.,136.,728.),(115.,693.,104.,637.,113.,616.),()]
REAR=[(282.,645.),(291.,606.,327.,548.,345.,539.),
      (370.,529.,398.,621.,394.,681.),(338.,694.,301.,668.,282.,645.),()]
FOLD=[(351.,565.),(339.,588.,341.,617.,349.,640.),
      (358.,635.,377.,638.,388.,650.),(367.,624.,356.,622.,354.,622.),
      (349.,607.,347.,586.,351.,565.),()]
def bony(x,y):
 return 147.+14.*smooth(x,433.,151.)+18.*smooth(y,726.,837.)
def smiling(x,y):
 r=((x-291.)/197.)**2+((y-745.)/143.)**2
 return bony(x,y)+133.*np.sqrt(np.maximum(.01,1.-r))+21.*np.exp(-((x-352.)/54.)**2-((y-732.)/41.)**2)
def glance(t):
 p=S(t,206.076,206.212)
 r=S(t,206.387,206.456)
 a=S(t,204.475,204.677)
 b=S(t,205.231,205.791)
 return .30+.146*a+.074*b+.225*p-.12*r-1j*(.94-.073*a-.026*b-.112*p+.058*r)
class Purr:
 def __init__(self,q,size=1.):
  self.q=q
  self.t=t=q.t
  self.size=size
  self.squeeze=p=q.squeeze
  self.hull=Plate(self.squash,bony)
  self.skin=Plate(self.tilt,smiling)
  self.front=Plate(q.skull.joint(RIGHT,Rxyz(-2.71*q.free+2.5*p,-7.28*q.free,ROLL(t))),213.)
  up=1.-S(t,206.671,206.953)+.021*event(t,206.96,.193)
  pitch=4.31*p+10.*up+35.*(1.-up)
  turn=SWIVEL(t)*q.free-1.96*p-21.*(1.-up)
  self.back=Plate(q.skull.joint(LEFT,Rxyz(pitch,6.*p-4.*q.free,turn)),110.)
  self.aim=glance(t)
  self.muzzle=self.skin(351.,730.)
 def squash(self,p):
  # A small amount of fullness moves down towards the scarf. At the shared
  # landmark the derivative is continuous and its displacement is zero.
  x,y=project(p).T
  a=((x-450.)*.787+(y-690.)*.617)
  k=smooth(abs(a),0.,91.)*smooth(x,301.,423.)*smooth(y,534.,672.)*self.squeeze
  f=smooth(abs(x-288.),73.,205.)*smooth(y,630.,826.)
  p[...,0]+=4.0*k+f*(x-288.)*.016*self.squeeze
  p[...,1]+=-3.1*k+smooth(y,749.,867.)*3.32*self.squeeze
  return self.q.skull(p)
 def tilt(self,p):
  a=1.-self.q.free
  p[...,0]+=-3.26*self.q.bring+1.54*LINE(self.t)
  p[...,1]+=1.74*self.q.bring-2.61*self.squeeze+1.46*a
  return self.squash(p)
 def head(self):return self.hull.path(HULL)
 def high(self):
  return self.back.path([(r if not r else tuple(v if j%2==0 else 641.+(v-641.)*self.size for j,v in enumerate(r)))for r in REAR])
 def ears(self):
  return self.high(),self.front.path(FRONT)
 def blades(self,v):
  h=self.head()
  a,b=self.ears()
  u=un(h,b)
  ink(v,a,w=6.25)
  with v.at():
   v.clipshape(a)
   self.back.mark(v,[tuple(v if j%2==0 else 641.+(v-641.)*self.size for j,v in enumerate(r))for r in FOLD])
  ink(v,u,w=6.75)
  self.front.mark(v,SPOT)
 def eye(self,s):
  t=self.t
  d=1.-self.q.free
  left=s<0
  z=self.skin(265. if left else 386.,725. if left else 695.)
  w=(3.39 if left else 2.635)*(1.-.034*self.squeeze)
  return z,w,-16.+self.q.rotate+2.4*s+2.21*d,LID(t+(.006 if left else -.008))
 def whiskers(self):
  q=self.q
  t=self.t
  for i in range(3):
   a=sin(7.6*(t-205.311)-i*.24)
   flick=1.935*a-2.8*event(t,206.303,.477)
   root=self.skin(272.+i*.21,752.+i*10.37)
   tip=self.skin(151.+i*13.41+1.78*i*i,792.+20.6*i+flick)
   yield root,(root+tip)*.5-7.26j,tip,4.16-.21*i
   root=self.skin(410.+i*3.817,722.+i*10.22)
   tip=self.skin(446.2+i*8.32-3.14*self.squeeze,713.+18.6*i+.36*flick)
   yield root,(root+tip)*.5-3.15j,tip,3.68-.18*i
 def face(self,v):
  self.blades(v)
  for s in (-1,1):
   p,w,b,a=self.eye(s)
   with v.at(*xy(p),w,b,2.896):
    doze.close(v,s,a,self.aim,1.-a)
  z=self.muzzle
  with v.at(*xy(z),2.99,-15.+self.q.rotate):
   v.curve([(-3.5,-1.23),(-2.4,-2.87,2.8,-2.5,3.54,-1.34),
       (4.,-.51,1.67,1.74,.2,1.88),(-1.,1.88,-4.,-.18,-3.5,-1.23),()],DARK)
  mouth=self.skin(357.2,750.11+1.11*LINE(self.t))
  with v.at(*xy(mouth),2.55+.132*self.squeeze,-15.+self.q.rotate,2.64):
   cat.smile(v,.0)
  for a,b,c,w in self.whiskers():taper(v,a,b,c,w)
