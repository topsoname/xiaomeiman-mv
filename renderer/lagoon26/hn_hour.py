"""The moon fills its own face. Carry the glass reflection from bubble to clock.
The star at the end of the hand is also the centre of the next photograph.
"""
from hn_tint import *
import sandthought as day
from indicate import turn,xy

_previous=day.ring
GAP,STAR,LARGE,SMALL=10.18,6.32,11.92,1.72
def reserve(t):return 1.-S(t,84.119,84.379)

def sweep(v,t,bright):
 a=day.clock_phase(t)
 arrive=S(t,82.013,82.421)
 if arrive<=.001:return
 slow=S(t,84.344,84.975)
 r=(lerp(324.,abs(complex(-184.,-228.)*431./500.),slow)-GAP*reserve(t))*arrive
 old=day.clock_phase(t-.145)
 arc=a-old
 k=bright*arrive
 with v.at(.0,.0,1.,a):
  if arc>.01:
   tail=[pt(0.,0.,r*.971,-arc*i/16.) for i in range(17)]
   p=polygon([(.0,.0),*tail,(.0,.0)])
   # The recent arc is strongest against the leading edge. Its angular
   # extent follows the real speed of the hand, not a second timing curve.
   alpha=arrive*S(arc,.26,2.61)
   wash(v,tail[-1],tail[0],[op(R,(.121-.119*bright)*alpha),
       op(R,(.121-.051*bright)*alpha),op(R,(.121+.057*bright)*alpha)],
       [.0,.48,1.],p)
  needle=shape((-66.*arrive,.0),(-44.*arrive,-6.*arrive),(.33*r,-6.*arrive),
            (r,-3.42*arrive),(r,3.62*arrive),(.33*r,5.6*arrive),(-44.*arrive,6.21*arrive),())
  with v.at(*xy(complex(-3.,6.)*turn(-a))):
   v.path(needle,0xffaa6d4d,.0,.152*k)
  v.path(needle,R,.0,arrive)
  if r>82.:v.line(54.,-1.9,r-24.,-1.25,0xffffc687,1.82,.63*k)
 v.flower(-2.*k,5.*k,47.3*arrive,0xffb67153,None,a*.173,.149*k)
 v.flower(.0,.0,47.3*arrive,R,C,a*.173,arrive)
 z=r*turn(a)
 pool(v,*xy(z),66.*arrive,66.*arrive,0xffffc565,.361*k)
 v.star(*xy(z),(38.-STAR*reserve(t))*arrive,R,1.,.26*a,1.037)
 v.star(*xy(z),12.3*arrive,C,.664*k,.26*a,1.037)

def dial(v,t,bright):
 dialink=S(t,82.034,82.42)
 a=day.clock_phase(t)
 sense=S(t,82.249,82.413)*bright
 for i in range(60):
  angle=-90.+6.*i
  major=i%5==0
  f=S(dialink,.0+.32*(i%15)/15.,.65+.35*(i%15)/15.)
  if f<.001:continue
  delta=(a-angle+180.)%360.-180.
  touch=S(abs(delta),8.4,1.43)*sense
  # Fix the printed lengths. Only the glint of colour follows the hand.
  length=41.-LARGE*reserve(t) if major else 16.-SMALL*reserve(t)
  v.line(*pt(.0,.0,385.-length*f,angle),*pt(.0,.0,385.,angle),
       mix(N,R,touch*.783),(7.16 if major else 3.73)*f,f)
 v.dot(.0,.0,398.,N,dialink,2.49)
 sweep(v,t,bright)

def crystal(v,t,m,radius,bright):
 # Window light crosses only the bevel. Keep a matte field under the hand.
 strength=bright*S(t,81.866,82.339)
 if strength<.001:return
 with v.at(*xy(m),radius/409.):
  p=sk.Paint(AntiAlias=True)
  p.setShader(sk.GradientShader.MakeRadial((0.,0.),409.,
   [op(0xfffff8e8,.0),op(0xffffeab9,.081*strength),op(0xff86bae9,.11*strength),
     op(0xff7093c6,.254*strength)],[.0,.701,.952,1.]))
  v.c.drawCircle(.0,.0,409.,p)
  c=sk.Path();c.addCircle(.0,.0,396.)
  with v.at():
   v.clipshape(c)
   offset=39.*S(t,82.228,84.052)
   wash(v,(-132.,-372.),(-243.,139.),[op(WH,.675*strength),op(WH,.0)],None,
        polygon([(-400.+offset,-499.),(-41.+offset,-499.),(-510.+offset,448.),(-864.+offset,448.)]))
   wash(v,(-72.,-397.),(-183.,114.),[op(WH,.684*strength),op(WH,.0)],None,
        polygon([(-4.+offset,-499.),(42.+offset,-499.),(-427.+offset,448.),(-473.+offset,448.)]))
  v.arc(.0,.0,402.,25.,89.,0xffc29368,4.01,.416*strength)
  v.arc(.0,.0,403.,198.,58.,WH,3.66,.992*strength)

def ring(v,t,h):
 if not 80.005<t<84.379:return _previous(v,t,h)
 if h.x<=.03:return
 z=S(t,81.831,82.294)
 q=S(t,81.888,82.413)
 bright=1.-S(t,83.893,84.379)
 with v.at(*xy(h.z),h.x/350.,h.angle):
  m=lerp(94.-154j,.0j,z)
  hue=mix(P,C,z)
  radius=lerp(51.,409.*350./431.,q)
  if t>81.82:
   with v.at():
    k=h.y*350./h.x
    edge=sk.Path();edge.addOval(sk.Rect.MakeLTRB(-350.,-k,350.,k))
    v.clipshape(edge)
    a=S(t,81.82,82.044)*bright
    rim=q*q
    pool(v,*xy(m),2.418*radius,2.418*radius,0xffffe491,.253*a*(1.-rim))
    v.arc(.0,.0,341.,203.,41.,0xff8eb9ea,10.,.501*rim*a)
    v.arc(.0,.0,341.,247.,6.,0xffcadcf8,8.7,.613*rim*a)
    v.arc(.0,.0,341.,46.,32.,0xff84a9d5,3.7,.51*rim*a)
  with v.at():
   if z<.61:
    d=m-(.925+.38j)*radius*(.628+1.411*S(z,.0,.599))
    v.disc(*xy(d),radius,True)
   v.dot(*xy(m),radius,hue)
   crystal(v,t,m,radius,bright)
  if q>.12:
   # The graduations are on the lit face throughout its drift to centre.
   with v.at(*xy(m),radius/409.):
    dial(v,t,bright)

_letters=day.lyrics
class Impression:
 # Preserve the original word, weight, cue, opacity curve and resting layout
 # from Paper.sing. On a quick repeated stamp, register the new ink against
 # the last visible mark instead of expanding through the previous glyph.
 def __init__(self,v):self.v=v
 def __getattr__(self,name):return getattr(self.v,name)
 def sing(self,*args,**kw):
  if kw.get('how')!='stamp':return self.v.sing(*args,**kw)
  self.size=args[3]
  self.edge=-1.e6
  return Paper.sing(self,*args,**kw)
 def char(self,ch,x,y,size,col,style,*args):
  if size>self.size:
   base=glyph(ch,style)[3]*self.size/256.
   size=self.size+.682*(size-self.size)
   w=size*base/self.size
   offset=(w-base)*.365
   x=max(x+offset,self.edge+11.72+.5*w)
   self.edge=x+.5*w
  else:
   self.edge=x+.5*glyph(ch,style)[3]*size/256.
  self.v.char(ch,x,y,size,col,style,*args)

def labels(v,t,*args,**kw):
 return _letters(Impression(v) if 82.929<t<83.802 else v,t,*args,**kw)

def install():
 day.ring=ring
 day.lyrics=labels
