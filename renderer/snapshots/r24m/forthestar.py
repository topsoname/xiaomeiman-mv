"""A bark calls the Perseids. Only one amber point remains on the bough."""
from paper import *
from canis import haze
from indicate import xy,turn,keys
from breezy import breath

# The little arc unfurls from a point just beyond the lifted muzzle.
def filament(v,ops,u,head,tail,length,dwell,col,w):
 k=res(u,head,tail)
 if not .0<k<1.:return
 a=S(k,.0,dwell)
 b=S(k,1.-dwell,1.)
 cap=1.-S(k,.725,1.)
 path=shape(*ops)
 pm=sk.PathMeasure(path,False,1.94)
 end=pm.getLength()
 start=min(a,b)
 if a-start<.002:return
 loc=np.linspace(start,a,31)
 frames=np.array([np.array([complex(*z)for z in pm.getPosTan(t*end)])for t in loc])
 h=frames[:,0]
 n=frames[:,1]
 width=.5*w*(1.-b**3)*(np.sin(np.linspace(.0,pi,31)))**.694
 r=1j*width*n
 strip=[xy(z)for z in np.r_[h+r,(h-r)[::-1]]]
 v.poly(strip,col,.0,cap,True)
def air(v,t):
 # A single shape is held across the syllable. It is in the space between
 # the muzzle and the raised paw, not in front of the moving gold light.
 filament(v,[(667.,191.),(714.,139.,735.,150.,771.,151.),
     (827.,158.,818.,110.,797.,112.),(781.,113.,781.,124.,789.,127.)],
     t,143.132,144.026,.0,.481,0xffe8f3ff,7.47)
 filament(v,[(675.,212.),(700.,196.,733.,186.,767.,192.),
     (789.,196.,791.,223.,772.,224.),(763.,224.,757.,219.,762.,213.)],
     t,143.201,144.022,.0,.471,0xffffd77b,6.17)

LANES=(
 # Long high trails gather over the last note at the light house. A few
 # continue to pass over the horizon in the gaps between the lyrics.
 (138.808,140.241,539.,-39.,-366.,201.,204.,13.3,L),
 (139.194,140.929,1858.,-56.,-412.,222.,298.,19.8,C),
 (139.928,141.091,2006.,98.,-319.,166.,212.,13.2,L),
 (140.139,141.458,302.,-49.,-334.,179.,261.,18.2,C),
 (141.126,142.323,1941.,-27.,-391.,199.,257.,13.6,L),
 (141.754,143.253,2023.,810.,-483.,216.,293.,14.5,C),
 (142.008,143.412,285.,-51.,-292.,155.,275.,14.7,L),
 (142.493,143.998,1644.,-12.,-326.,139.,277.,17.1,C),
 (142.719,144.158,1932.,-49.,-379.,202.,247.,13.3,L),
 (143.076,144.406,365.,-43.,-371.,183.,336.,19.7,C),
 (143.377,144.961,1713.,778.,-486.,217.,317.,13.5,0xff9fc2ff),
 (143.72,144.921,592.,-35.,-398.,202.,249.,13.,L))
def point(v,z,r,hue,a,g=0.,theta=0.):
 if r<.12:return
 haze(v,z,r*2.54,hue,.297*a)
 v.star(*xy(z),r,hue,a,theta,1.12)
 v.star(*xy(z),.42*r,C,a,theta,1.13)
 v.dot(*xy(z),r*.152,C,a)
def line(v,z,p,r,hue,a,strong=1.):
 # The thin end is cold and transparent. Only a warm white point at
 # the head travels the full arc, with a much softer trail either side.
 w=abs(p-z)
 if w<.83:return
 angle=degrees(atan2((p-z).imag,(p-z).real))
 with v.at(*xy(z),1.,angle):
  for gain,op,tail in ((.772,.169,.845),(.207,.619,.79),(.092,.987,1.)):
   h=max(.49,gain*r)
   total=w*tail
   k=.008*total
   b=shape((-h*.54,.0),(-h*.14,-h,.0,-h,.17*total,-.707*h),
       (.42*total,-.41*h+k*.43,.72*total,-.16*h+k,total,.0),
       (.58*total,.27*h+k,.34*total,.4*h+k,.11*total,.67*h),
       (.0,h,-h*.29,.79*h,-h*.54,.0),())
   ink=sk.Paint(Alphaf=sat(op*a*strong))
   ink.setShader(sk.GradientShader.MakeLinear([(0.,.0),(total,.0)],
      [hue,hue,(90<<24)|(0x00ffffff&hue),0x00ffffff],[.0,.19,.59,1.]))
   v.c.drawPath(b,ink)
def rain(v,t):
 for i,(a,b,x,y,dx,dy,l,r,c) in enumerate(LANES):
  if not a<t<b:continue
  phase=res(t,a,b)
  amt=S(phase,0.,.259)*S(phase,1.,.566)
  z=x+1j*y+(t-a)*(dx+1j*dy)
  # Avoid leaving a bright stroke in the text.
  if z.real>1073. and 235.<z.imag<822.:
   amt*=1.-.96*S(z.imag,235.,381.)*S(z.imag,816.,695.)
  if amt<.01:continue
  d=(dx+1j*dy)/hypot(dx,dy)
  end=z-d*min(l,.91*(t-a)*hypot(dx,dy))
  line(v,z,end,r,c,amt)
  point(v,z,amt*r,c,amt)
  if r>17.:
   for g in range(5):
    q=phase*7.31+i*2.44-g*1.759
    v.dot(*xy(z-d*(27.+23.*g)+1j*d*11.*sin(q)),2.34-.17*g,c,amt*(.512+.3*cos(q)))
IMPACT=144.362
WAKE=142.216
@lru_cache(1)
def root():
 from stardrift import perched
 t=IMPACT
 h=.0003
 return perched(t)[0],(perched(t+h)[0]-perched(t-h)[0])/(2.*h)
def place(t):
 if t<=WAKE:return 1526.-58.j
 if t>IMPACT:
  from stardrift import perched
  return perched(t)[0]
 p,m=root()
 route=((WAKE,1526.-58.j,-503.+382.j),(142.861,1191.+179.j,-503.+291.j),
       (143.263,978.+260.j,-506.+183.j),(143.574,859.+321.j,-223.+205.j),
       (143.812,801.+372.j,-330.+232.j),(144.128,682.+450.j,-367.+216.j),(IMPACT,p,m))
 def q(fn):return keys(t,[(a,fn(b),fn(c))for a,b,c in route])
 return q(lambda z:z.real)+1j*q(lambda z:z.imag)
def wish(v,t):
 if t<=WAKE or t>IMPACT+.324:return
 z=place(t)
 p=place(t-.385)
 speed=S(t,WAKE,WAKE+.57)
 star=breath(t,142.883,143.477,144.291)
 click=breath(t,IMPACT-.196,IMPACT+.039,IMPACT+.316)
 fade=1.-S(t,IMPACT-.255,IMPACT+.135)
 k=18.1+star*9.+click*3.2
 line(v,z,p,k,BEAD,fade*speed,.867)
 if t<IMPACT:
  from stardrift import SIZE
  r=lerp(k,SIZE(t),S(t,IMPACT-.296,IMPACT))
  point(v,z,speed*r,BEAD,speed,.0,19.*star)
 if click>.01:haze(v,z,74.*click,BEAD,.173*click)
BEAD=0xffffd36b
