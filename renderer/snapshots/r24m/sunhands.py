"""Hand silhouettes for the two-handed camera lift. The moving index
is rolled off the front face before the camera leaves chest height."""
from dayblouse import *
from indicate import xy
from cmath import phase
import dayfinger as df
import daybox as box

def unite(a,b):
 merged=sk.Op(a,b,sk.PathOp.kUnion_PathOp)
 # The index peels away from the middle finger, never enclosing a
 # loop of background. Ignore tiny interior loops at tangency even
 # if the anticlockwise edge happened to be the first returned.
 # Preserve the original curves elsewhere, especially at the wrist.
 first=sk.PathMeasure(merged,True,2.)
 best=first.getLength()
 if not first.nextContour():return merged
 outer=sk.PathMeasure(merged,True,2.)
 while True:
  if first.getLength()>best:
   best=first.getLength()
  if not first.nextContour():break
 while outer.getLength()!=best:
  if not outer.nextContour():return merged
 clean=sk.Path()
 outer.getSegment(0.,best,clean,True)
 clean.close()
 return clean
def unit(z):return z/max(.001,abs(z))

def blade(v,a,b,c,w=1.8):
 # a b c are on the fold; make a tapered line through b.
 f=w*1j*unit(c-a)
 h=2.*b-.5*(a+c)
 v.curve([xy(a),(*xy(h+f),*xy(c)),(*xy(h-f),*xy(a))],NAVY)

def offset(u,w,r):
 return -1j*(u+w)*(r/max(.1,1.+(u.conjugate()*w).real))
def index(f,q,swing=(.108,.152,17.,-2.,6.)):
 a,b,c,e=f.screen(q)
 d0=unit(b-a);d1=unit(c-b);d2=unit(e-c)
 n0=-1j*d0;n1=-1j*d1;n2=-1j*d2
 m=Plate(q.box,431.)
 # A rounded proximal joint; the knuckle is wider than the fingertip.
 # The shaped web continues all the way to the palm.
 u=a+n0*14.4
 v=b+offset(d0,d1,14.7)
 w=c+offset(d1,d2,12.31)
 # Keep the web between the first and second knuckles a single
 # silhouette. Its cleft opens from the fingertip down, as the pad
 # peels away, instead of opening a hole under the proximal joint.
 start,stop,fold,joint,base=swing
 spread=1.-S(q.finger,start,stop)
 web=spread*.67+.33*(1.-S(q.finger,.144,.238))
 vv=b-offset(d0,d1,14.44)+1j*fold*spread
 ww=c-offset(d1,d2,12.33)+1j*joint*spread
 o=a-n0*16.1+base*spread*1j
 scale=(3540.-409.)/(3540.-q.box(f.end)[2])
 h=df.PAD*scale
 tip=e+h*d2;t0=e+n2*h;t1=e-n2*h
 k=h*.55228475
 return shape(xy(m(428.,756.)),
   stamp(m(426.,737.5),u-16.7*d0,u),
   xy(v-15.67*d0),(*xy(v),*xy(v+14.23*d1)),
   xy(w-7.15*d1),(*xy(w),*xy(w+7.31*d2)),
   stamp(w+12.66*d2,t0-5.67*d2,t0),stamp(t0+d2*k,tip+n2*k,tip),
   stamp(tip-n2*k,t1+d2*k,t1),stamp(t1-4.82*d2,ww+8.37*d2,ww+6.11*d2),
   (*xy(ww),*xy(ww-6.52*d1)),xy(vv+8.6*d1+.4j*web),(*xy(vv+7.7j*web),*xy(vv-6.6*d0+7.9j*web)),
   stamp(vv-13.72*d0,o+10.22*d0,o),stamp(o-17.*d0,m(465.,736.),m(465.,753.)),
   xy(m(439.,770.)),())
def left(q,m):
 h=q.finger
 # The palm rolls by a few units under the middle finger, which
 # continues to grip the faceplate. Its two neighbours stay together.
 return m.path([(454.,866.),(449.,853.,440.,815.,431.,802.),
   (426.,792.,429.,784.,433.,777.),
   (425.,766.,421.,751.,437.,744.),
   (447.,737.,467.,722.,480.,716.),
   (488.,710.,494.,714.,508.,719.),
   (521.,723.,528.,728.,535.,735.),
   (542.,744.,554.,754.,550.,762.),
   (546.,771.,539.,768.,530.,763.),
   (539.,770.,553.,781.,547.,790.),
   (542.,797.,535.,792.,525.,789.),
   (535.,793.,544.,802.,541.,809.),
   (538.,816.,531.,815.,525.,813.),
   (516.,812.,516.,812.,508.,816.),(498.,821.),
   (525.,841.,535.,864.,508.,898.),(478.,900.),()])
def right(q,m):
 return m.path([(760.,898.),(747.,909.),(722.,895.),
    (701.,872.,703.,848.,741.,822.),(730.,817.),
    (721.,819.,706.,821.,703.,815.),
    (698.,808.,710.,802.,716.,797.),
    (703.,804.,691.,797.,705.,781.),
    (708.,776.,712.,772.,717.,770.),
    (699.,784.,695.,773.,706.,759.),
    (714.,749.,728.,736.,741.,728.),
    (715.,742.,710.,746.,704.,740.),
    (698.,735.,709.,726.,719.,714.),
    (727.,704.,741.,701.,756.,697.),
    (778.,690.,779.,704.,790.,723.),
    (803.,746.,814.,754.,814.,768.),
    (813.,774.,806.,782.,806.,788.),
    (814.,806.,792.,820.,775.,861.),()])

def detail(v,m,q,j,f):
 if j and hasattr(q,'support'):return q.support.ink(v)
 if not j:
  m.mark(v,[(448.,771.),(458.,764.,476.,756.,489.,749.),
    (496.,745.,504.,746.,511.,749.),(523.,753.,530.,758.,537.,767.),
    (528.,760.,511.,752.,502.,751.),(489.,746.,477.,765.,448.,771.)])
  m.mark(v,[(458.,797.),(481.,790.,497.,779.,504.,780.),
    (515.,780.,523.,786.,531.,791.),
    (509.,780.,507.,784.,495.,787.),(484.,790.,468.,798.,458.,797.)])
  m.mark(v,[(480.,824.),(489.,821.,499.,819.,510.,814.),
    (499.,824.,494.,826.,480.,824.)])
  m.mark(v,[(448.,840.),(456.,849.,465.,870.,464.,881.),
    (454.,862.,451.,855.,448.,840.)])
  # On the initial contact the edge of the middle finger is tucked
  # under the first. As the first lifts, its own edge takes over.
  z=1.-S(q.finger,.046,.199)
  if z>.014:
   with v.at():
    v.clipshape(m.path([(426.,757.),(426.,702.),(437.+105.*z,699.),
      (437.+105.*z,746.),()]))
    m.mark(v,[(433.,746.),(447.,734.,470.,717.,480.,714.),
      (489.,710.,503.,715.,511.,718.),
      (525.,724.,530.,729.,537.,735.),
      (520.,725.,493.,713.,483.,717.),
      (470.,721.,449.,740.,433.,746.)])
  a=m(444.,776.);b=m(443.,764.);c=m(449.,755.)
  blade(v,a,b,c,1.26)
 else:
  m.mark(v,[(797.,753.),(773.,746.,760.,729.,749.,729.),
    (733.,733.,722.,741.,713.,749.),
    (726.,731.,740.,726.,750.,726.),(759.,725.,780.,744.,797.,753.)])
  m.mark(v,[(791.,779.),(779.,776.,757.,761.,750.,761.),
    (742.,759.,723.,771.,711.,776.),
    (719.,771.,736.,758.,746.,757.),(758.,754.,784.,776.,791.,779.)])
  m.mark(v,[(786.,809.),(760.,801.,749.,792.,741.,792.),
    (731.,793.,725.,799.,708.,803.),
    (728.,794.,738.,786.,746.,789.),(757.,792.,769.,802.,786.,809.)])
  m.mark(v,[(739.,821.),(739.,831.,741.,839.,744.,844.),
      (743.,834.,741.,824.,745.,820.)])
  m.mark(v,[(779.,848.),(774.,861.,773.,875.,766.,881.),
      (770.,869.,770.,854.,779.,848.)])

class Arm:
 def __init__(self,q,j):
  self.j=j;self.q=q
  u,h,m,w,delta=q.link[j]
  self.m,self.w=d.point(m),d.point(w)
  self.f=df.rotate(q.finger,drop=getattr(q,'pad',q.drop)) if not j else None
  self.hand=Plate(q.box,431.)
  self.upper=Plate(u,106.)
  self.ray=unit(self.w-self.m)
  self.out=(-1j if not j else 1j)*self.ray
 def top(self,v,jacket):
  # The leading edge of the rolled cuff occludes the upper arm.
  q=self.q
  e,w=self.m,self.w
  j=self.j
  m=jacket.sides[j]
  if not j:
   shade=m.path([(217.,963.),(235.,916.,337.,925.,407.,990.),(466.,1013.),(466.,1298.),(177.,1294.),(177.,971.),()])
   a=self.upper(295.,895.);b=self.upper(393.,905.)
  else:
   shade=m.path([(993.,949.),(969.,905.,873.,946.,817.,987.),(751.,1009.),(746.,1301.),(1036.,1301.),(1036.,966.),()])
   a=self.upper(918.,902.);b=self.upper(822.,905.)
  self.side=1. if j else -1.
  self.edge=unit(e-(a+b)*.5)
  # The outside of the arm continues through the elbow. Only one
  # contour is exposed below this point, shared with the forearm.
  h=self.edge
  joint=e+self.side*59.3-5.j
  self.turn=joint
  with v.at():
   v.clipshape(shade)
   arm=[xy(a),stamp(a+h*83.,joint-h*65.,joint),
       stamp(joint+h*27.,e+h*17.,e),
       stamp(e+3.*h-self.side*46.,b+h*81.,b)]
   self.rim=(a,a+h*83.,joint-h*65.,joint)
   v.curve(arm,PEARL)
   v.curve(arm[:2],NAVY,3.71)
   v.curve([xy(e),arm[3]],NAVY,3.71)
  # The cuff overlaps the top of the arm. Lay its rim over the join.
  if not j:m.seam(v,[(217.,963.),(235.,916.,337.,925.,407.,990.)],3.84)
  else:m.seam(v,[(993.,949.),(969.,905.,873.,946.,817.,987.)],3.84)
 def fore(self):
  m=self.hand
  j=self.j
  if j and hasattr(self.q,'support'):
   a,b=self.q.support.heel
  else:
   a=m(454.,858.) if not j else m(776.,856.)
   b=m(510.,895.) if not j else m(720.,893.)
  k=self.ray;n=self.out
  e=self.m
  # The inside of the raised arm meets a rounded elbow. The hinge is
  # offset slightly towards the ulna relative to the mass of the muscle.
  sign=self.side
  end=e+sign*5.3+74.32j
  ins=e-n*60.64+6.*k
  ext=self.turn
  h=self.edge
  outer=k-1.79/82.*n;inner=k+3./80.*n
  tail=[xy(self.w+k*23.)]
  if j and hasattr(self.q,'support'):
   outer=unit(.66*k-.34j)
   tail=self.q.support.edge(outer,inner)
  self.curve=(a,a-82.*outer,ext-h*78.+k*34.5-6.3*sign,ext)
  return shape(xy(a),stamp(*self.curve[1:]),
    stamp(ext+39.*h,end+sign*24.3,end),
    stamp(end-29.46*sign,ins-30.5*k,ins),
    stamp(ins+105.*k+4.*n,b-80.*inner,b),*tail,())
 def show(self,v,sheets=()):
  j=self.j;m=self.hand;q=self.q
  limb=self.fore()
  if not j or not hasattr(q,'support'):
   palm=right(q,m)if j else left(q,m)
   limb=unite(limb,palm)
  if self.f:limb=unite(limb,index(self.f,q))
  # Fade the inner crease before it reaches the silhouette. Match
  # the outer edge to the upper arm without a second outline.
  ink(v,limb,PEARL,3.62)
  a,b,c,e=self.curve
  def evaluate(points,t):
   a,b,c,e=points
   w=1.-t
   return a*w**3+b*3.*t*w*w+c*3.*t*t*w+e*t**3
  def partial(controls,s):
   a,b,c,e=controls
   B=lerp(b,c,s);C=lerp(c,e,s)
   return [xy(evaluate(controls,s)),stamp(lerp(B,C,s),C,e)]
  near=self.side
  z0=(.722+.196*q.lift) if j else (.63+.17*q.lift)
  x1=partial(self.rim,.511+.121*q.lift)
  # There is only one contour on the outside. The shorter return toward
  # the inside of the elbow ends before the edge on the other arm.
  samples=np.asarray([evaluate(self.curve,f) for f in np.linspace(z0,.998,42)])
  prof=1j*np.gradient(samples)*near
  prof=2.654*prof/np.maximum(1.e-5,abs(prof))
  cut=shape(*[xy(z)for z in np.r_[samples+prof,(samples-prof)[::-1]]],())
  with v.at():
   if j:
    for cloth in sheets:v.clipshape(cloth,True)
   v.clipshape(shape(*x1,xy(e-105.*near),xy(e-124.*near-212.j),()))
   v.path(cut,PEARL)
  p=[evaluate(self.curve,f)for f in np.linspace(z0-.013,.868+.088*q.lift,27)]
  n=np.gradient(p)*1j*near
  n/=np.maximum(abs(n),1.e-4)
  d0=np.linspace(.0,1.,len(p))
  w=1.866*(1.-d0**1.36)
  v.curve([xy(a)for a in np.r_[p+w*n,(p-w*n)[::-1]]],NAVY)
  with v.at():
   # Redraw only that end of the contour below the flying ribbon.
   if j:
    for cloth in sheets:v.clipshape(cloth,True)
   v.clip(self.m.real-121.,self.m.imag-(38.+38.*(1-q.lift)),242.,181.)
   v.curve(x1,NAVY,3.71)
   xend=self.m+self.side*5.3+74.32j
   v.curve([xy(e),stamp(e+39.*self.edge,xend+self.side*24.3,xend)],NAVY,3.62)
  with v.at():
   v.clipshape(limb)
   detail(v,m,q,j,self.f)
def act(v,q,headink=None):
 import suncloth,daywind
 coat=Jacket(q)
 coat.back(v)
 arms=[Arm(q,j)for j in (0,1)]
 for a in arms:a.top(v,coat)
 if headink is None:daywind.head().act(v,q)
 else:
  cast=daywind.head()
  cast.draw(v.c,cast.place(q),headink,pm(C),sampler('linear'))
 coat.collar(v)
 hems=suncloth.dress(v,q)
 box.camera(v,q)
 for a in arms:a.show(v,hems)
