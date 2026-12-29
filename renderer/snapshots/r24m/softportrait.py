"""Face, under-hair and moving locks for the embrace."""
from paper import *
from stagebody import *
from indicate import xy,turn,stamp
import nestpose as n
import glanceglass as eyes
INK=0xff162647
HAIR=0xff162343
PALE=0xfffceedd
PETAL=0xffff563a

def nape(v):
 # Rebuild the two interrupted locks at the left of the ear. Leave sky in
 # the cleft between them and round the ends towards the shoulder.
 v.curve([(191.,539.),(226.,535.,285.,557.,374.,562.),
   (445.,638.,438.,704.,526.,725.),
   (458.,753.,381.,748.,338.,703.),
   (248.,709.,190.,631.,191.,539.)],HAIR)
 v.curve([(484.,716.),(550.,760.,390.,765.,345.,723.),
   (361.,744.,389.,753.,420.,745.),
   (389.,766.,345.,750.,305.,704.),
   (277.,692.,247.,655.,240.,601.),
   (315.,684.,388.,728.,484.,716.)],HAIR)
 v.curve([(364.,685.),(329.,679.,272.,702.,249.,654.),
    (234.,621.,228.,602.,218.,598.),
    (231.,604.,245.,625.,256.,652.),
    (275.,690.,334.,652.,364.,685.)],HAIR)
 v.curve([(137.58,563.),(135.21,593.,157.,614.,195.,618.),
   (214.,620.,226.,626.,242.,642.),
   (231.,613.,203.,617.,181.,611.),
   (155.,604.,146.91,591.,148.42,563.)],HAIR)
 v.curve([(269.,612.),(243.,648.,214.,659.,181.,631.),
   (200.,660.,235.,679.,276.,637.),(287.,631.,291.,629.,291.,629.)],HAIR)
 # Where the neck passes behind her ear the hair opens toward the
 # light. The two points curl up, clear of the stripe on her shoulder.
 v.curve([(703.,613.),(773.,554.),(824.,590.),
   (826.,625.,812.,652.,774.,673.),
   (784.,656.,784.,646.,782.,634.),
   (767.,656.,748.,662.,721.,664.),
   (717.,648.,711.,624.,703.,613.)],HAIR)
 v.curve([(788.,586.),(820.,618.,823.,660.,793.,678.),
    (817.,670.,841.,646.,843.,605.)],HAIR)
 v.curve([(814.,603.),(854.,630.,856.,677.,818.,708.),
    (851.,702.,883.,646.,867.,601.)],HAIR)
def chin(v):
 # Underneath the cheek is hair to her left and reflected warmth to
 # her right. The small lock just below the ear ends above the V.
 v.curve([(394.,636.),(422.,682.,447.,704.,526.,715.),(569.,718.),
   (577.,757.),(607.,777.,614.,796.,617.,817.),
   (600.,792.,586.,782.,558.,771.),(524.,778.,519.,792.,478.,785.),
   (498.,779.,505.,767.,508.,754.),(444.,749.,394.,716.,394.,636.)],HAIR)
 v.curve([(564.,752.),(621.,733.,672.,675.,750.,649.),
    (722.,711.,674.,776.,661.,785.),
    (648.,793.,597.,767.,564.,752.)],0xfff6d6bd)
 # One continuous outer edge. The cheek plane covers the inner half.
 v.curve([(405.,629.),(437.,677.,465.,720.,519.,737.),
    (552.,749.,604.,764.,636.,770.),
    (653.,773.,659.,771.,671.,760.),
    (694.,739.,754.,664.,769.,610.),(737.,608.),
    (666.,664.,465.,628.,405.,629.)],INK)
def sheet(v):
 nape(v);chin(v)
 with v.at():
  v.clipshape(shape((0.,0.),(1254.,0.),(1254.,702.),(956.,709.),(851.,709.),
   (846.,667.),(840.,630.),(815.,638.),(802.,642.),(796.,643.),(783.,634.),(764.,612.),
   (754.,656.,697.,731.,668.,756.),
   (657.,766.,653.,768.,636.,765.),
   (607.,760.,553.,746.,521.,733.),
   (492.,723.,468.4,713.,450.,690.),(434.,670.,420.,643.,404.,622.),
   (398.,616.,397.,623.,387.,611.),(366.,591.),
   (342.,590.),(322.,593.),(306.,621.),(224.,618.),(192.,598.),(164.,591.),
   (161.,566.),(129.,566.),(0.,564.),()))
  v.c.drawImage(imagefile('hushB'),0.,0.,sampler('linear'))
 v.curve([(404.,622.),(472.,703.,547.,735.,635.,750.),
    (649.,754.,651.,751.,663.,742.),
    (690.,722.,746.,640.,764.,612.),
    (754.,656.,697.,731.,668.,756.),
    (657.,766.,653.,768.,636.,765.),
    (607.,760.,553.,746.,521.,733.),
    (492.,723.,468.4,713.,450.,690.),(434.,670.,420.,643.,404.,622.)],PALE)
 # Leave one single short highlight in the lock above the rear ear.
 # Trim the bright remnant of the kitten at the edge of the old mask.
 v.curve([(319.,510.),(338.,510.),(349.,554.,363.,576.,387.,612.),
    (354.,612.),(323.,575.,323.,532.,319.,510.),()],HAIR)
 v.curve([(333.,514.),(332.,545.,338.,562.,352.,574.),
    (344.,558.,338.,543.,333.,514.)],0xfffcefe0)
 v.curve([(378.,624.),(397.,622.),(413.,636.,445.,683.,445.,692.),
    (421.,688.),(382.,668.),()],HAIR)

SMILE=n.K(202.185,.033,202.763,.104,203.721,.344,204.218,.262,204.784,.13,205.654,.261,205.899,.287,206.297,.432,206.491,.38,
     206.807,.369,207.019,.604,207.265,1.,207.513,.827,207.751,.908,
     208.194,.67,208.528,.615)
def expression(v,t):
 # All through the answer the lips remain closed. One nose stroke, two
 # rising corners and a very short break for the glint in the centre.
 k=SMILE(t)
 v.oval(608.,648.,33.,55.,PALE)
 with v.at(604.,642.,1.,-23.1):
  v.curve([(.37,-7.),(-3.82,-3.1,-3.1,5.41,2.54,6.68),
        (.78,3.24,.58,-2.7,.37,-7.)],INK)
 with v.at(626.,687.,1.,-20.98):
  v.oval(.0,.0,113.,43.,PALE)
  w=36.83+9.1*k
  h=3.55+.89*k
  mid=6.315+.32*k
  fi=4.71-.42*k
  for a in (-1.,1.):
   with v.at(0.,mid,a,0.,1.):
    d=6.59+(5.87+1.24*a)*k
    v.curve([(fi,.0),
       (.318*w,-.47*h,.749*w,-.29*d-.61*h,.982*w,-d-.07*h),
       (1.014*w,-d-.24*h,1.014*w,-d+.14*h,.971*w,-d+.54*h),
       (.881*w,-.334*d+.52*h,.471*w,.659*h,fi,.0),()],INK)
@lru_cache(1)
def headbase():
 s=sk.Surface(1254,914)
 c=s.getCanvas()
 c.clear(sk.ColorTRANSPARENT)
 sheet(Paper(c))
 return s.makeImageSnapshot().makeRasterImage()
@lru_cache(1)
def facefilm(t):
 s=sk.Surface(1254,914)
 c=s.getCanvas()
 c.clear(sk.ColorTRANSPARENT)
 c.drawImage(headbase(),0.,0.)
 eyes.draw(Paper(c,t,1.),t)
 expression(Paper(c,t,1.),t)
 return s.makeImageSnapshot().makeRasterImage()

DT=1./480.
@lru_cache(2)
def history(rate=1.):
 # Lag on the pin curl, the bangs, two large swathes and the thin strands.
 # Angular velocities are in radians/s. Ear and sleeve have their own
 # drives. The quick intake ends before this shot.
 t=201.069+DT*np.arange(3939)
 omega=np.array((24.26,21.6,16.5,13.75,11.25))*rate
 loss=np.array((.674,.602,.573,.511,.496))
 a=np.zeros(len(omega))
 speed=a.copy()
 records=[]
 for u in t:
  dt=u-205.436
  base=n.BANK(u)+.635*n.SLOW(u)
  wind=1.27*sin(2.953*dt+.7)+.38*cos(7.41*dt-.542)
  drive=base+.54*(1.-n.LINE(u))-.828*wind
  if not records:a[:]=drive
  speed+=(omega*omega*(drive-a)-2.*omega*loss*speed)*DT
  a+=speed*DT
  records.append(a.copy()-base)
 return t,np.array(records)
def lag(t,rate=1.):
 a,b=history(rate)
 r=(t-a[0])/DT
 k=max(0,min(len(b)-2,int(r)))
 return lerp(b[k],b[k+1],sat(r-k))
@lru_cache(1)
def draft():
 # Small secondary deflection travelling through the free length of hair,
 # aft of the fixed flower. The extremity reverses on the third pluck.
 t0=205.78
 y=0.;v=0.;out=[]
 for t in t0+np.arange(1632)*DT:
  p=(t-206.4365)/.1425
  drive=.5+.5*cos(p*pi) if abs(p)<1. else .0
  v+=DT*((drive-y)*5.4**2-2.*5.4*.515*v)
  y+=v*DT
  out.append(29.23*y)
 return t0,out
def airwave(t):
 t0,b=draft()
 r=(t-t0)/DT
 i=max(0,min(len(b)-2,int(r)))
 return lerp(b[i],b[i+1],sat(r-i))

PIN=288.+405.j
def depth(x,y):
 r=((x-554.)/287.)**2+((y-423.)/366.)**2
 return 161.*np.maximum(1.-r,0.)**.82+51.*np.exp(-.5*(((x-603.)/59.)**2+((y-627.)/109.)**2))
D0=n.CHEEK[-1]-depth(450.,690.)
class Scalp:
 def __init__(self,x,y):
  self.x,self.y=x,y
  s,co=sin(radians(21.68)),cos(radians(21.68))
  a=co*(x-592.)-s*(y-547.)
  b=s*(x-592.)+co*(y-547.)
  # Isolate the two eyelids in their oblique rest plane. Weights vanish
  # completely at the point where the kitten will touch the cheek.
  pin=smooth(np.hypot(x-PIN.real,y-PIN.imag),98.,153.)
  pinface=smooth(np.hypot(x-450.,y-690.),7.6,76.)
  eyes=smooth(abs(a+18.),14.,55.)*smooth(abs(a+18.),229.,154.)*pinface
  self.eyebrow=eyes*smooth(b,-172.,-107.)*smooth(b,-14.,-64.)
  self.lashes=eyes*smooth(b,-61.,-22.)*smooth(b,41.,6.)
  self.cheeks=eyes*smooth(b,-8.,44.)*smooth(b,134.,71.)
  self.crown=smooth(y,294.,37.)*pin
  self.bangs=smooth(abs(a+24.),157.,87.)*smooth(b,-254.,-66.)*smooth(b,29.,-23.)*pinface
  self.far=smooth(x,353.,111.)*pin
  self.near=smooth(x,802.,1183.)
  self.tuft=smooth(x,874.,1062.)*smooth(y,182.,293.)*smooth(y,602.,451.)
  self.locks=(smooth(x,806.,960.)*smooth(y,452.,672.)+smooth(x,401.,259.)*pin*smooth(y,495.,669.))*pinface
  self.z=D0+depth(x,y)+29.*self.bangs-175.*self.near-89.*self.far-91.*self.crown
  self.z+=19.*(1.-pin)+18.*self.tuft-57.*self.locks
  self.rest=local(x,y,self.z)
  self.rest[...,1]-=smooth(y,506.,705.)*smooth(x,761.,878.)*smooth(x,1049.,991.)*70.5
 def place(self,q,rate=1.):
  p=self.rest.copy()
  t=q.t
  crest,bang,curl,long,tail=lag(t,rate)
  k=SMILE(t)
  a=5.87*(t-205.537)-.0087*self.x+.0064*self.y
  crown,far,near,locks,tuft=self.crown,self.far,self.near,self.locks,self.tuft
  # Rotation of each free end follows the lag of its elastic support.
  p[...,0]+=self.bangs*(1.83*bang-.788*q.squeeze)
  p[...,0]+=crown*(1.35*crest+1.94*np.sin(a))
  p[...,1]+=crown*(1.34*crest+1.14*np.cos(a))
  p[...,0]+=far*(2.66*curl+1.9*np.sin(a))+near*(2.35*long+6.3*np.sin(a))
  p[...,1]+=-far*(3.85*long+1.36*np.cos(a))+near*(6.02*long+3.13*np.sin(a*.928))
  p[...,2]+=far*(-3.68*curl)+near*(3.55*long+6.32*np.cos(a))
  inflow=airwave(t)
  p[...,1]+=near*inflow
  p[...,0]+=.246*near*inflow
  p[...,2]+=near*.65*inflow
  p[...,0]+=tuft*(1.84*tail+2.37*np.sin(a))+locks*(3.15*curl+1.6*np.sin(a*.875))
  p[...,1]+=tuft*(4.19*(tail-long)+1.9*np.cos(a))+locks*(1.6*curl+.96*np.cos(a))
  p[...,2]+=tuft*(2.17*tail)+locks*(3.13*curl)
  p[...,1]+=self.eyebrow*(1.3+2.58*q.squeeze-4.11*q.free-3.32*k)
  p[...,1]-=self.cheeks*(4.13*k+1.5*q.squeeze)+self.lashes*(1.73*k+1.61*q.squeeze)
  p[...,2]+=self.cheeks*(2.51*k-1.7*q.squeeze)
  return q.head(p)
class Head(Material,Scalp):
 def __init__(self,step=7.):
  Material.__init__(self,headbase(),(0,0,1254,914),step)
  Scalp.__init__(self,self.x,self.y)
 def act(self,v,q):
  self.draw(v.c,self.place(q),facefilm(q.t),pm(C),sampler('linear'))
@lru_cache(3)
def head(step=7.):return Head(step)
@lru_cache(32)
def feature(z):return Scalp(z.real,z.imag)
def locate(q,z):return n.point(feature(z).place(q))
