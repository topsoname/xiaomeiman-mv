"""Neighbour of the harbour cat. The golden dot under the dark collar
is the pivot for the little four-point star in both skies. The front pose
is an oblique view, so the two ears and eyes do not have the same width."""
from paper import *
from stagebody import local,project,vec,Rxyz,Bone,lerp3,smooth,bend
from nestline import Plate,Fabric,ink,un,unit,taper
from indicate import xy,stamp,turn,keys
from acting_curves import Curve as K
from dataclasses import dataclass
from cmath import phase
from functools import lru_cache

@dataclass(frozen=True)
class Coat:
 line:int=N
 back:int=0xfffa5d37
 face:int=0xfffff2de
 inner:int=0xffffa887
 collar:int=N
 gleam:int=0xfffff9eb
 blush:int=0xffff8562
 lip:int=0xff65233b
 tongue:int=0xfffa523e
 eye:int=N
 bead:int=P
 shade:int=0xffffd7b7
DAY=Coat()
def weld(v,p,col,w=7.4,style=DAY):
 v.path(p,col)
 if w:v.path(p,style.line,w)

def sparkle(v,x,y,r,tilt=0.,foreshorten=1.,style=DAY):
 # Draw in collar space. One rounded lower point is longer and heavier.
 with v.at(x,y,r/40.*foreshorten,tilt,r/40.):
  weld(v,shape((.0,-39.4),(-9.,-39.4,-12.1,-26.6,-16.03,-15.38),
    (-30.66,-10.86,-39.24,-6.37,-39.24,.28),
    (-39.24,8.3,-31.87,11.8,-15.6,15.1),
    (-10.3,30.6,-8.4,40.3,.0,40.3),(8.4,40.3,10.3,30.6,15.6,15.1),
    (29.93,11.8,39.24,8.3,39.24,.28),(39.24,-6.37,30.66,-10.86,16.03,-15.38),
    (12.1,-26.6,9.,-39.4,.0,-39.4),()),style.bead,5.,style)
  v.curve([(-2.,-30.),(-6.,-27.,-6.4,-18.,-10.55,-11.1),(-16.,-7.,-24.,-7.,-29.,-1.),
     (-19.,-4.,-12.,-4.,-7.,-9.),(-3.,-15.,-2.,-18.,-2.,-30.)],style.gleam,0.,.81)

# Shared eye. The pupil moves below the lids and the highlights stay
# clipped to the pupil. During a slow blink the lower cheek lifts too.
def almond(v,s,k,target,style=DAY,size=1.):
 col=style
 k=sat(k)
 y=9.2-1.8*k
 a=-53.+y*1j;d=51.+y*1j
 h=14.+92.*k
 b=-42.+(y-h)*1j
 c=33.+(y-h-2.5)*1j
 e=40.+(y-14.+30.*k)*1j
 f=-40.+(y-14.+30.*k)*1j
 aperture=shape(xy(a),stamp(b,c,d),stamp(e,f,a),())
 sclera=col.face
 v.path(aperture,sclera)
 with v.at():
  v.clipshape(aperture)
  x=target.real
  y=-29.+target.imag
  with v.at(x,y,32.8*size,5.+s*3.,37.12*size):
   p=shape((-.94,-.1),(-.91,-.83,-.42,-1.03,.02,-1.03),
       (.61,-1.01,.957,-.522,.957,.04),(.957,.627,.677,.994,.08,1.),
       (-.51,.997,-.99,.607,-.94,-.1),())
   v.path(p,col.eye)
   with v.at():
    v.clipshape(p)
    v.oval(.249,-.385,.649,.77,col.gleam)
    v.oval(-.477,.374,.243,.247,col.gleam)
 # Load is on the outer arc. A fine tip at the inside corner leaves
 # a sliver of warm muzzle between the far eye and the nose leather.
 def border(x,h):
  z=((a*(1.-x)+3.*b*x)*(1.-x)+3.*c*x*x)*(1.-x)+d*x**3
  u=unit((b-a)*(1.-x)**2+2.*x*(1.-x)*(c-b)+x*x*(d-c))
  far=x if s>0 else 1.-x
  w=(6.4+.94*k)*(sin(x*pi)**.69)*(.46+.97*far)*(.99+.38*cos(2.*x*pi))
  return z+u*w*h*1.j
 pts=np.linspace(.0,1.,37)
 v.curve([xy(border(x,-.586))for x in pts]+[xy(border(x,.589))for x in pts[::-1]]+[()],col.eye)

# The right edge starts at the base of the far ear. Both ear bases and
# the arc of the crown are shared landmarks in all views.
CRANIUM=((542.,312.),(552.,325.,562.,340.,571.,359.),
 (582.,365.,592.,368.,607.,369.),(594.,379.),
 (615.,385.,628.,395.,640.,409.),(616.,408.),
 (639.,432.,649.,456.,650.,479.),(637.,470.),
 (641.,522.,586.,583.,529.,618.),
 (481.,655.,413.,686.,327.,671.),(296.,665.,260.,645.,226.,635.),
 (206.,631.,185.,620.,176.,607.),(160.,621.),
 (154.,603.,153.,586.,161.,567.),(123.,580.),
 (130.,556.,143.,543.,156.,526.),(121.,525.),
 (144.,515.,152.,501.,157.,493.))
CHEEKS=((177.,558.),(210.,508.,256.,473.,305.,474.),
 (316.,439.,362.,418.,394.,440.),(415.,411.,448.,387.,483.,392.),
 (503.,390.,519.,377.,551.,365.),(554.,376.,554.,388.,551.5,396.),(576.,377.,611.,392.,643.,402.),
 (637.,407.),(605.,405.),(619.,414.,658.,428.,672.,480.),
 (669.,551.,624.,618.,510.,658.),(350.,725.),(266.,676.),
 (297.,654.),(328.,653.),(283.,645.,238.,620.,202.,598.),
 (201.,579.,208.,559.,216.,547.),())
# Ear hinges continue the skull at both ends. The tips and pink lining
# follow the ear bones. The pinna cannot extend out past its hinge.
EAR1=((157.,493.),(134.,445.,100.,327.,134.,259.),(143.,235.,157.,232.,186.,240.),
 (218.,247.,262.,273.,284.,290.))
EAR2=((368.,255.),(384.,218.,435.,122.,462.,125.),
 (485.,128.,534.,216.,542.,312.))
INNER1=((177.,434.),(149.,374.,139.,273.,160.,262.),
 (175.,256.,225.,294.,255.,330.),(213.,356.,192.,400.,177.,434.))
INNER2=((434.,253.),(438.,210.,448.,155.,464.,146.),
 (483.,139.,522.,229.,532.,300.),(499.,270.,465.,253.,434.,253.))
SEAM1=((215.,289.),(230.,310.,243.,319.,250.,330.),
 (214.,362.,191.,390.,178.,424.),(164.,396.,157.,372.,151.,338.),
 (154.,371.,162.,405.,179.,438.),(196.,392.,227.,359.,260.,331.),
 (245.,312.,228.,297.,215.,289.))
SEAM2=((460.,147.),(447.,177.,442.,215.,441.,249.),
 (478.,252.,521.,284.,545.,312.),
 (509.,286.,477.,255.,413.,255.),(417.,252.,426.,251.,432.,250.),
 (437.,203.,449.,171.,460.,147.))

def natural(x,y):
 return 90.+99.*np.maximum(0.,1.-((x-381.)/324.)**2-((y-487.)/254.)**2)**.8
def facepoint(x,y):
 return natural(x,y)+41.*np.exp(-.5*(((x-479.)/84.)**2+((y-428.)/64.)**2))

@dataclass(frozen=True)
class Turn:
 dx:float=.0
 dy:float=.0
 roll:float=.0
 yaw:float=.0
 pitch:float=.0
 near:float=.0
 rear:float=.0
 eye:complex=9.-1.j
 lid:float=1.
 brow:float=.0
 voice:float=1.
 breath:float=.0

POLL=local(367.,576.,74.)
CENTRE=local(187.,406.,38.)
MAST=local(476.,277.,-20.)
class Peep:
 def __init__(self,g,style=DAY):
  self.g=g
  self.style=style
  self.root=bone=Bone(POLL,Rxyz(g.pitch,g.yaw,g.roll),POLL+vec(g.dx,g.dy,g.breath*9.5))
  near=bone.joint(CENTRE,Rxyz(-1.85*g.near,1.24*g.near,g.near))
  rear=bone.joint(MAST,Rxyz(-1.28*g.rear,1.54*g.rear,g.rear))
  def w(x,y):return smooth(y,477.,268.)*smooth(x,284.,166.)
  def z(x,y):return smooth(y,312.,151.)*smooth(x,368.,431.)
  def forward(p):return lerp3(bone(p),near(p),w(*project(p).T))
  def behind(p):return lerp3(bone(p),rear(p),z(*project(p).T))
  self.first=Fabric(forward,lambda x,y:natural(x,y)-55.*w(x,y))
  self.rear=Fabric(behind,lambda x,y:natural(x,y)-110.*z(x,y))
  self.sil=Fabric(self.skull,natural)
  self.pelt=Fabric(self.planes,facepoint)
  self.bow=Plate(bone,facepoint)
  self.nose=self.bow(480.,423.)
  self.jaw=self.bow(490.,477.)
 def skull(self,A):
  # Lower contour follows the mandible. The semicircular cheeks stay
  # pinned to the two upper corners of the smile.
  x,y=project(A).T
  w=smooth(y,487.,647.)*smooth(x,198.,364.)*smooth(x,648.,533.)
  d=1.-self.g.voice
  A[...,1]-=(15.*d+3.*self.g.breath)*w
  A[...,0]-=w*d*4.6
  A[...,2]+=w*d*5.88
  return self.root(A)
 def planes(self,A):
  x,y=project(A).T
  a=smooth(y,592.,464.)*smooth(y,371.,417.)
  A[...,1]-=a*(2.7*(1.-self.g.lid)+1.1*self.g.breath)
  return self.skull(A)
 def outline(self):
  base=self.sil.controls(CRANIUM)
  left=self.first.controls(EAR1)
  yoke=self.sil.controls(((284.,290.),(309.,275.,335.,263.,368.,255.)))
  right=self.rear.controls(EAR2)
  # Share endpoints and translate the last handle by the same amount.
  def to(last,q):
   b,c,d=map(lambda k:complex(*last[k:k+2]),(0,2,4))
   return stamp(b,c+(q-d),q)
  left[-1]=to(left[-1],complex(*yoke[0]))
  right[-1]=to(right[-1],complex(*base[0]))
  return shape(*base,*left[1:],*yoke[1:],*right[1:],())
 def ears(self,v):
  m,n=self.first,self.rear
  g=self.style
  m.mark(v,INNER1,g.inner)
  n.mark(v,INNER2,g.inner)
  m.mark(v,SEAM1,g.line)
  n.mark(v,SEAM2,g.line)
  self.sil.mark(v,[(282.,287.),(287.,291.,293.,296.,294.,303.),
      (285.,300.,275.,290.,264.,281.)],g.line)
 def look(self,v,s):
  q=self.g;style=self.style
  left=s<0
  x,y=(345.,452.) if left else (521.2,376.1)
  p=self.bow(x,y)
  u=self.bow(x+10.,y)-self.bow(x-10.,y)
  pose=degrees(phase(u))+(-18.8 if left else -16.1)
  k=abs(u)/20.
  scale=(.993 if left else .731)*k*(1.+q.yaw*(.005 if left else -.011))
  with v.at(*xy(p),scale,pose,k*(.943 if left else .914)):
   almond(v,s,q.lid,q.eye+(.0 if left else -1.74),style)
  bx,by=(342.,350.) if left else (454.5,312.)
  by-=q.brow*(6.57 if left else 4.21)
  base=self.bow(bx,by)
  with v.at(*xy(base),k,pose+(23.1 if left else -49.)-q.brow*7.5*s):
   w=1. if left else .81
   with v.at(.0,.0,w):
    v.curve([(-27.,2.),(-27.,-11.,-15.,-18.,-5.,-18.),
      (12.,-18.,27.,-7.,27.,5.),(27.,24.,-27.,22.,-27.,2.),()],style.face)
 def freckles(self,v,s):
  m=self.pelt
  if s<0:pts=[(288.,518.,-9.,15.),(309.,508.,-7.,13.),(328.,508.,-7.,15.)]
  else:pts=[(572.,430.,11.,9.3),(591.,424.,9.7,8.5)]
  for x,y,h,k in pts:
   d=-2.98+1.j*h/k*2.98
   p=complex(x,y)
   a=complex(h,k)
   m.mark(v,[xy(p+a),stamp(p+a+d*1.63,p-a+d*1.47,p-a),
      stamp(p-a-d*1.53,p+a-d*1.61,p+a)],self.style.blush)
 def lips(self,v):
  m=self.bow
  q=self.g
  col=self.style
  p=m(491.,475.)
  u=(m(532.,463.)-m(448.,490.))/88.21
  k=abs(u)
  a=degrees(phase(u))
  with v.at(*xy(p),k,a):
   mouth(v,q.voice,col)
   v.curve([(12.,-33.),(13.,-20.,10.,-12.,6.,-6.),
         (13.,-8.5,15.,-26.,12.,-33.)],col.line)
  with v.at(*xy(self.nose),k,a):
   nose(v,col)
 def draw(self,v):
  p=self.outline()
  c=self.style
  v.path(p,c.back)
  with v.at():
   v.clipshape(p)
   self.ears(v)
   self.pelt.mark(v,CHEEKS,c.face)
   for s in (-1,1):
    self.freckles(v,s)
    self.look(v,s)
   self.lips(v)
  v.path(p,c.line,7.91)
  # Sharper accents on the near side, quieter on the receding cheek.
  self.sil.mark(v,[(157.,493.),(164.,483.,167.,479.,170.,473.),
      (167.,490.,151.,510.,134.,518.),(157.,493.)],c.line)
  self.sil.mark(v,[(527.,615.),(503.,633.,480.,636.,459.,644.),
       (496.,645.,504.,637.,527.,623.)],c.line)
def nose(v,style=DAY):
 v.curve([(-34.,-5.),(-32.,-24.,31.,-27.,34.,-8.),
          (37.,3.,15.,26.,5.,26.),(-3.,26.,-35.,7.,-34.,-5.)],style.line)
 v.curve([(-24.,-7.),(-21.,-13.,-6.,-17.,4.,-15.),
          (-.5,-12.,-18.,-10.,-24.,-7.)],style.face,0.,.84)
def mouth(v,voice,style=DAY):
 h=voice
 l=-75.-h*2.
 r=43.+7.*h
 c=6.-6.j
 a=l+1j*(-12.38+1.53*h)
 b=r-1j*(10.8+1.99*h)
 top=[xy(a),stamp(a+11.+16.j,-14.+5.7j,c),stamp(19.+2.8j,b-10.+18.j,b)]
 if h>.003:
  with v.at():
   ph=5.11+84.7*h
   A=complex(-24.-8.2*h,ph)
   t=complex(-62.-8.7*h,7.1+63.4*h)
   u=complex(24.+6.7*h,6.7+66.7*h)
   side=[stamp(u,A+(28.+11.*h),A),stamp(A-24.-4.1*h,t,a)]
   inner=shape(*top,*side,())
   alpha=S(h,.003,.089)
   v.path(inner,style.lip,0.,alpha)
   with v.at():
    v.clipshape(inner)
    v.curve([(-86.,13.+5.6*h),(-63.,4.6*h-3.,-19.,-10.+14.*h,-4.,8.2*h),
           (14.,9.+13.*h,20.,29.+21.*h,23.5,54.+19.*h),
           (29.,103.),(-88.,103.),()],style.tongue,0.,alpha)
    v.curve([(-23.,16.),(-17.,24.,-15.,33.,-17.,43.),
           (-18.,28.,-23.,22.,-23.,16.)],style.lip,0.,.37*S(h,.51,.93))
   v.curve([xy(b),*side],style.line,4.2*S(h,.0,.08))
 v.curve(top,style.line,6.6)
