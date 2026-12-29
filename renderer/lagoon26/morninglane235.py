"""Value and boundary studies for the town above the little harbour.
X readings are for the red light. Keep the view down the middle street open.
The chain, sea and eyeline of the reflected cat stay where they were.
"""
from paper import *
import windward
from functools import wraps
from dataclasses import dataclass
pick="A"
# left/crown/right. World X, height of eave, face width, right-hand wall,
# rise of ridge, type. R red, B ink, S light slate, H hipped, T spire.
FRONT=[
 (-155,783,107,55,31,'B'),(-31,759,97,45,38,'R'),
 (94,811,125,41,12,'H'),(236,806,67,49,26,'B'),
 (347,870,91,53,33,'R'),(472,903,97,21,27,'S'),
 (1454,926,95,40,35,'S'),(1576,882,87,45,25,'S'),
 (1694,807,61,29,22,'B'),(1781,773,101,41,32,'R'),
 (1912,819,117,51,33,'B'),(2074,762,90,48,39,'R'),
 (2193,817,89,31,48,'H')]
MIDDLE=[(-131,762,98,30,30,'S'),(-12,793,101,37,30,'B'),(117,789,61,29,37,'S'),
 (196,825,105,31,34,'S'),(318,797,82,43,25,'S'),(430,857,79,21,19,'S'),(506,883,114,44,12,'S'),
 (1352,904,110,30,21,'S'),(1491,872,102,38,44,'S'),(1619,837,86,21,23,'S'),
 (1719,764,93,23,12,'H'),(1823,819,65,29,27,'S'),(1905,791,74,37,21,'S'),(2003,841,151,36,19,'S')]
CASES={
'A':(1.,1.,1.,(153,721,52,23,57,'T')),
'B':(.79,.647,.68,(1625,779,39,18,49,'T')),
'C':(.9,.849,.52,None),
'D':(.88,.93,.82,(202,759,47,22,38,'T')),
'E':(1.12,.52,.93,None)}
def tiny():
 rng=rseed(611)
 out=[];x=-80.
 while x<2170.:
  w=rng.uniform(32.,65.)
  h=883.-68.*S(509.,961.-abs(x-951.),-81.)+12.*sin(x*.022)+9.*cos(.039*x)+rng.uniform(-21.,17.)
  out.append((x,h,w,.41*w,.34*w if rng.random()>.3 else 0,'S'))
  x+=w*rng.uniform(.98,1.37)
 return tuple(out)
FAR=tiny()
def home(v,x,y,w,d,r,f,level):
 if x>1936 or x+w+d<-20:return
 ink=[J,0xff669bd6,N][level]
 side=[0xffa6caeb,J,0xff93beeb][level]
 white=[0xffd4e3f4,0xffe4f1f5,C][level]
 ridge={'B':N,'H':ink,'R':R,'S':J,'T':N}[f]
 if f=='T':ink=N;ridge=R;white=C;side=J
 s=round(6.*d/41,3)
 if x<950.:dir=1
 else:dir=-1
 # Turn the corner without changing the sun side of the roofs.
 with v.at(x+(0 if dir>0 else w+d),y,dir,0.,1.):
  v.poly([(0.,0.),(w*.5,-r),(w,0.),(w,320.),(0.,320.)],white)
  v.poly([(w-1.,0.),(w+d,-s),(w+d,320.),(w-1.,320.)],side)
  if f=='T':
   v.poly([(-5.,0.),((w+d)*.5,-r),(w+d+5.,-s),(w+1.,1.)],ridge)
   v.poly([(w+1.,1.),((w+d)*.5,-r),(w+d+5.,-s)],mix(ridge,N,.37))
   v.line((w+d)*.5,-r-14.,(w+d)*.5,-r+3.,N,2.4)
   v.dot((w+d)*.5,-r-12.,3.5,P)
   v.box(-2.,44.,w+1.,6.,N);v.box(w-1.,42.,d+3.,6.,N)
   v.oval(.5*w,21.,.36*w,19.,N)
  elif f=='H':
   v.poly([(-3.,0.),(13.,-r),(w+d-10.,-r-s),(w+d+4.,-s),(w,1.)],ridge)
  elif r>0.5:
   v.poly([(.5*w,-r),(.5*w+d,-r-s),(w+d+3.,-s+1.),(w+2.,2.)],ridge)
   v.line(-3.,1.,w*.5,-r,ridge,3.8 if level>0 else 2.3)
   v.line(w*.5,-r,w+2.,1.,ridge,3.3 if level>0 else 2.2)
  else:v.box(-1.,-1.,w+d+2.,5.,J)
  if level:
   k=2 if w<83. else 3
   for i in range(k):
    for j in range(5):
     z=18.+j*31.+(53. if f=='T' else 0.)
     v.sq((i+1)*w/(k+1),z,w*.109,14.,ink,1.)
def village(v,u):
 if pick is None or pick=='0':return False
 Lf,Rf,p,tower=CASES[pick]
 for level,road in enumerate((FAR,MIDDLE,FRONT)):
  speed=(37.,77.,120.)[level]
  plan=list(road)+([tower] if tower and level==1 else [])
  for x,y,w,d,r,f in plan:
   h=Lf if x<900 else Rf
   y=935.-(935.-y)*(h if level else p)
   home(v,x-(u-.605)*speed,y,w,d,r,f,level)
 return True
def install():
 base=windward.houses
 if getattr(base,'_bay235',None):return
 @wraps(base)
 def scene(v,u):
  if (.5<v.t<7.44 or 23.36<v.t<26.72) and village(v,u):return
  return base(v,u)
 scene._bay235=True
 windward.houses=scene
