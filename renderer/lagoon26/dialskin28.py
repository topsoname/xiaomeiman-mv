"""Re-ink MilkDial02 on a cel. The clock, paper and next photograph have
the same optical centre. Lighting, window reflection, rotation and cast
widths are projections from the little three-dimensional watch.
"""
from hn_tint import *
from indicate import xy,turn
import redmorning as dawn
import sandthought as day
import hn_hour as hours
from pathlib import Path
from functools import lru_cache
import hashlib,json
path=Path(__file__).parent/'blender'/'MilkDial02-paths.json'
d=path.read_bytes()
assert hashlib.sha256(d).hexdigest()=='d51fe1734fe7febbfd0559e77cc85f78aa97325b7c5920287b3f6cd3104fba3d'
stage=json.loads(d)
assert stage['projection_error']<.001 and len(stage['samples'])==205
deck={int(j):q for j,q in stage['samples'].items()}
@lru_cache(13)
def lighting(t):
 f=t*60.;a=int(f);u=f-a
 x,y=deck[a],deck[a+1]
 def p(A,B):return lerp(complex(*A),complex(*B),u)
 panel=[[xy(p(q,r))for q,r in zip(A,B)]for A,B in zip(x['panel'],y['panel'])]
 return dict(panel=panel,light=lerp(x['bearing'],y['bearing'],u),hub=p(x['hub'],y['hub']),
             blade=p(x['blade'],y['blade']),tip=p(x['tip'],y['tip']),shade=p(x['shadow'],y['shadow']))
def arcwash(v,c,r,w,b,s,h,color,a):
 # Raise and lower the reflection along an enamel rim without dotted ends.
 clip=sk.Path()
 clip.addCircle(.0,.0,r+w*.5)
 clip.addCircle(.0,.0,r-w*.5,sk.PathDirection.kCCW)
 p=sk.Paint(AntiAlias=True)
 d=r*turn(b);q=r*turn(b+90.)
 p.setShader(sk.GradientShader.MakeRadial(xy(d),s,
   [op(color,a),op(color,.75*a),op(color,.193*a),op(color,0.)],[0.,.421,.821,1.]))
 v.c.drawPath(clip,p)
def field(v,t,L,k,level):
 if k<.001:return
 s=L['light']
 # Shadow on the dial where it touches the rolled wall.
 c=sk.Paint(AntiAlias=True)
 c.setShader(sk.GradientShader.MakeRadial((0.,0.),409.,
    [op(0xffffedbc,.0),op(0xfff4b36b,.06*k),op(0xff8db4e4,.137*k),
     op(0xff6f93c5,.232*k),op(0xff244576,.429*k)],[.0,.639,.907,.962,1.]))
 v.c.drawCircle(0.,0.,409.,c)
 v.arc(0.,0.,406.8,.0,359.99,0xffbb854a,2.65,.747*k)
 v.arc(0.,0.,405.1,.0,359.99,0xffffd78e,1.8,.889*k)
 arcwash(v,None,418.,12.,s,399.,0.,0xff75a8ce,.416*k)
 arcwash(v,None,418.,9.,s+181.,316.,0.,0xffa1a8bd,.315*k)
 arcwash(v,None,426.3,2.79,s,336.,0.,0xffd9f4ff,.906*k)
 arcwash(v,None,426.3,2.79,s+157.,289.,0.,0xffc6d6ec,.774*k)
 arcwash(v,None,405.8,2.9,s,273.,0.,0xfffff9e4,.997*k)
 arcwash(v,None,406.,3.1,s+166.,302.,0.,0xfffae3b4,.877*k)
 # The blue band outside the printed ring should stay quite narrow.
 v.arc(0.,0.,411.88,0.,359.99,0xff3a6690,2.37,.58*k)
 if level==2:
  v.dot(0.,0.,307.,0xffcdac78,.20*k,1.5)
  v.arc(0.,0.,307.,s-33.,77.,C,1.87,.68*k)
 # A light from the high left makes the inside bevel darker on that side.
 arcwash(v,None,403.3,7.12,s,462.,0.,0xff22497f,.145*k)
def window(v,t,L,k,level,top=False):
 if k<.001:return
 d=turn(L['light'])
 strips=L['panel']
 with v.at():
  v.disc(0.,0.,398.)
  for j,size in ((0,.735),(2,.861)):
   p=strips[j]+strips[j+1][::-1]
   a,b=complex(*strips[j][8]),complex(*strips[j+1][8])
   # The light falls off along the length of the studio card.
   tangent=complex(*strips[j][2])-complex(*strips[j][14])
   tangent/=abs(tangent)
   mid=(a+b)*.5
   lo=mid+362.*tangent;hi=mid-472.*tangent
   x=k*size*(.235 if top else .875)
   if level==1:x*=.85
   wash(v,xy(lo),xy(hi),[op(WH,x),op(WH,x*.663),op(WH,x*.122),op(WH,.0)],
        [0.,.331,.767,1.],polygon(p))
def marks(v,t,L,k,level):
 a=day.clock_phase(t)
 # A small contact shadow under each minute. Only the tip briefly warms.
 for i in range(60):
  angle=-90.+i*6.
  major=i%5==0
  f=1. if t<=84.70 else S(t,85.129+.053*sin(radians(angle)),84.764+.053*sin(radians(angle)))
  if f<.002:continue
  delta=(a-angle+180.)%360.-180.
  touch=S(abs(delta),8.4,1.43)*k*(1.-S(t,84.487,84.939))
  power=(11.92 if major else 1.72)*hours.reserve(t)
  length=(41. if major else 16.)-power
  u=turn(angle)
  A=(385.-length*f)*u;B=385.*u
  w=(7.16 if major else 3.73)*f
  if major and k>.003:
   shade=.361*L['blade']
   v.line(*xy(A+shade),*xy(B+shade),0xff806553,w+1.7,.224*k*f)
  v.line(*xy(A),*xy(B),mix(N,R,touch*.789),w,f)
  if major and k>.003:
   p=A+1.5*u-.92*u*1j
   z=lerp(A,B,.665)-.92*u*1j
   v.line(*xy(p),*xy(z),WH,1.41,.233*k*f)
   if level==2:v.dot(*xy(320.*u),2.96,mix(N,R,touch),.61*k*f)
 v.dot(.0,.0,398.,N,1.-S(t,84.79,85.172),2.49)
def polygonal(shift,z,bend=1.):
 d=z-shift
 u=d/abs(d);n=1j*u
 return [xy(q)for q in (shift-66.*u,shift-44.*u-6.*n,shift+.33*d-6.*n,
   z-3.42*n,z+3.62*n,shift+.33*d+5.6*n,shift-44.*u+6.21*n)]
def hand(v,t,L,k,level):
 # One hand, with a restrained translucent tail made from its real speed.
 a=day.clock_phase(t)
 arc=a-day.clock_phase(t-.145)
 u=turn(a)
 size=1.-S(t,84.638,85.022)
 r=abs(L['tip'])
 head=L['tip']
 if t>84.379:head=dawn.tip(t);r=abs(head)
 spin=.173*a
 if arc>.016 and size>.001:
  tail=[pt(0.,0.,r*.966,-arc*i/24.+a) for i in range(25)]
  p=polygon([(.0,.0),*tail,(.0,.0)])
  alpha=size*S(arc,.281,2.619)
  wash(v,tail[-1],tail[0],[op(R,.0),op(R,.044*alpha),op(R,.148*alpha)],
      [.0,.52,1.],p)
 if size>.001:
  if k>.003:
   # Cast origin and tip are different offsets; join them on the watch.
   b=L['blade'];h=L['shade']
   v.path(polygon(polygonal(1.46*b,lerp(head,h,1.39))),0xffc78c65,.0,.167*k*size)
   v.path(polygon(polygonal(b,h)),0xff95512c,.0,.228*k*size)
  v.path(polygon(polygonal(0j,head)),R,0.,size)
  v.line(*xy(54.*u-2.2j*u),*xy(head-(23.+1.32j)*u),0xfffeb460,1.76,.905*k*size)
  if k>.003:
   v.flower(*xy(L['hub']),46.8,0xff8d543d,None,spin,.227*size*k)
  v.flower(.0,.0,47.3,R,C,spin,size)
  for i in range(5):
   h=turn(spin-90.+i*72.)
   ref=S((h.conjugate()*turn(L['light'])).real,-.7,1.)
   c=23.*h
   with v.at(*xy(c),1.,spin+i*72.):
    halo(v,-4.,-9.,13.1,0xffffac63,k*size*(.13+.541*ref))
    v.arc(.0,-1.,13.,218.,52.,0xffffd07e,1.93,(.013+.562*ref)*k*size)
  v.dot(0.,0.,11.8,0xffec992f,.816*k*size,3.4)
  v.dot(-1.64,-1.95,7.85,WH,.998*k*size)
 # The contact point, colour and final star still coincide with the sun.
 radius=38.-hours.STAR*hours.reserve(t)
 w=k*(1.-S(t,84.737,84.97))
 pool(v,*xy(head),66.,66.,0xffffc565,.319*w)
 if w>.003:v.star(*xy(L['shade']),radius,0xffa46d30,.252*w,.26*a,1.037)
 v.star(*xy(head),radius,R,1.,.26*a,1.037)
 v.star(*xy(head),12.26,C,.744*w,.26*a,1.037)
def face(v,t,level=1):
 hold=1.-S(t,84.704,85.153);L=lighting(t)
 field(v,t,L,hold,level)
 window(v,t,L,hold,level)
 marks(v,t,L,hold,level)
 hand(v,t,L,hold,level)
 window(v,t,L,hold,level,True)
def fit(level=1):
 ring0=day.ring
 old=dawn.dial_layer
 def ring(v,t,h):
  if t<=82.352:return ring0(v,t,h)
  s=S(t,82.352,82.617)
  if s<1.:ring0(v,t,h)
  with v.at(*xy(h.z),1.,h.angle):
   def draw():
    v.dot(.0,.0,431.,N)
    v.dot(.0,.0,409.,C)
    face(v,t,level)
   if s<1.:
    with dawn.fade(v,s):draw()
   else:draw()
 def transition(v,t,r):
  if t>=85.193:return old(v,t,r)
  m=S(t,84.787,85.231);k=1.-S(t,84.79,85.172)
  v.dot(.0,.0,r+19.*m,C)
  v.dot(.0,.0,431.,N,k)
  v.dot(.0,.0,409.,C)
  face(v,t,level)
 day.ring=ring
 dawn.dial_layer=transition
def install():fit(1)
