"""An intake of breath as the flower settles, a smile as it lets go.
Local time on the blue reverse shot. Draw on the face before the wind.
"""
from paper import *
from acting_curves import Curve as K
from indicate import turn,xy,stamp
ZERO=169.39
INK=0xff152646
SKIN=0xfffef0de
MELON=0xfffa563c
BITE=0xfffff9ef
EDGE=0xfffcf1e0
# The last vowel opens well after the consonant.
BREATH=K(-.096,.006,.085,.031,.28,.36,.486,.19,.625,.55,.742,.52,
         .857,.16,.922,.26,1.042,.91,1.14,.84,1.236,.34,
         1.325,.145,1.441,.36,1.507,.19,1.643,.614,1.784,.599,1.988,.579,
         2.069,.0,2.142,.0,2.234,.75,2.33,.64,2.6,.38)
SMILE=K(-.2,.31,.125,.57,.393,.68,.683,.48,.912,.91,
        1.114,.995,1.459,.87,1.7,.68,1.994,.62,2.244,.908,2.712,.66)
def clear(v,ops):
 # Only cut through the alpha beyond the silhouette.
 paint=sk.Paint(AntiAlias=True)
 paint.setBlendMode(sk.BlendMode.kClear)
 v.c.drawPath(shape(*ops),paint)

ROUND=K(.243,0.,.48,1.,.624,.48,.748,.04,.996,0.,1.432,0.,
        1.497,.52,1.659,.03,1.878,.08,2.182,.51,2.294,.33,2.581,.08)
SHADE=.458
def lower(v,a,joy,variant=1,purse=0.):
 # Keep the tip of the nose. The jaw rotates about the point just
 # in front of the ear. A larger opening also pulls the chin back.
 H=493.+269j
 def move(z):return H+turn((1.-a)*6.1)*(z-H)+(2.14-4.37j)*(1.-a)
 chin=move(379.22+298.2j)
 jaw=move(383.46+288.53j)
 hem=move(390.46+310.13j)
 x=389.58-.9*joy-1.32*purse
 y=249.52-1.89*joy-.37*a
 top=complex(x,y)
 bot=top+complex(-.42-.66*a,29.6*a)
 start=392.67+229.78j
 hollow=387.12+242.3j
 # With the ear fixed, the soft plane beneath the jaw narrows as
 # the chin lifts. Its curved edge is also the front of the neck.
 q=410.43+316.68j-(2.08+9.82j)*(1.-a)
 back=434.83+354.05j
 lead=[xy(start),stamp(392.64+236.04j,387.25+236.16j,hollow),
       stamp(hollow-.14+2.18j,top-.06-2.67j,top)]
 join=bot-1.2+5.6j
 t=(1.-a)
 skin=[stamp(bot-1.71*t+1.67j,join-1.32*t-1.82j,join),
       stamp(join+1.28*t+2.42j,jaw+.82-2.8j,jaw),
       stamp(jaw-1.11+3.96j,chin-.15-3.6j,chin),
       stamp(chin+.24+6.j,hem-5.5-2.62j,hem),
       stamp(hem+8.3+4.11j,q-8.-(2.1+1.53*t)*1j,q),
       stamp(q+17.84+(4.7+3.41*t)*1j,back-2.65-(29.+5.22*t)*1j,back)]
 clear(v,[(351.,229.94),(394.22,229.94),(396.,240.),(395.,278.),
          (387.,291.),(439.,299.),(444.,324.),(439.2,351.42),(400.,351.42),
          (385.5,321.),(351.,320.),()])
 plane=lead+[xy(bot)]+skin+[(444.,354.),(451.,315.),(432.,276.),(432.,232.),
             (398.,229.57),(393.4,229.57),()]
 v.curve(plane,SKIN)
 with v.at():
  v.clipshape(shape(*plane[:len(lead)+1+len(skin)],(493.,354.),(500.,213.),(393.,219.),()))
  v.curve([xy(q-8.+7j),xy(q-7.-3j),
    stamp(q+9.+5j,q+26.+3.1j,q+46.8-3.71j),
    stamp(q+33.+7.53j,q+31.4+12.12j,q+19.7+17.87j),()],0xfff4cbae,a=SHADE)
 # The contour is drawn once even while the mouth is at rest.
 d=(4.54 if variant==1 else .01 if variant==0 else 3.72*(1.-S(a,.03,.77)))
 l=top+d
 r=bot+d+.39
 center=bot-top
 v.curve(lead+[stamp(top+center*.38+.95*a,bot-center*.14+.64*a,bot)]+skin,INK,2.19)
 tip=l+complex(18.97+8.91*joy-.39*variant-6.91*purse,-.91+5.1*a-.94*joy+2.2*purse)
 stroke=stamp(l+7.58+(1.74-1.77*a-.7*purse)*1j,tip-6.2+(3.54-4.66*a)*1j,tip)
 if a>.001:
  # Lower tooth line follows the hinge, tongue follows the lower jaw.
  edge=stamp(tip-6.2+(3.54-4.66*a)*1j+a*(4.+12.j),
             l+7.58+(1.74-1.77*a-.7*purse)*1j+a*(1.8+32.7j),r)
  mouth=shape(xy(l),stroke,edge,())
  v.path(mouth,INK)
  with v.at():
   v.clipshape(mouth)
   depth=bot.imag-top.imag
   with v.at(r.real+15.6,r.imag-2.93*a,1.,-23.):
    v.oval(0.,0.,32.+5.*a,max(.23,1.57*depth-.36),MELON,S(a,.04,.21))
   b=3.36+2.39*a
   v.curve([xy(l+.54-2j),xy(l+.9+b*1j),
        stamp(l+6.+(b+.67)*1j,tip-9.3+.91j,tip-5.1-.09j),xy(tip-4.-5.2j),()],BITE,a=S(a,.057,.284))
  v.path(mouth,INK,1.69)
 else:
  v.curve([xy(l),stroke],INK,1.69)

# On 'xiang', let the flower touch while she can still see the rim.
# The hand floats back out of the blink a little before the upper lid.
OPEN=K(-.13,.76,.153,.88,.392,.98,.77,1.,.881,.977,.925,.546,
       .971,0.,1.042,0.,1.09,.21,1.184,.818,1.304,1.,1.486,.946,
       1.852,.952,2.24,.835,2.587,.903)
NOD=K(-.26,-1.8,.16,2.07,.432,1.55,.894,-1.27,1.081,-2.45,
      1.504,1.74,1.79,1.44,2.317,-1.68,2.73,-.78)
GLANCE=K(-.07,.71,.386,1.,.51,1.,.593,.21,.724,.33,.884,.61,
         .988,.98,1.247,1.,1.614,.968,2.044,1.,2.48,1.)
def angle(u):
 from offering import reach,place
 tr,tip,fl,p=reach(u)
 g=np.array(place(tr,np.array([455.,210.])))
 mark=lerp(np.array(tip),np.array(fl[:2]),GLANCE(u))
 return degrees(atan2(*(g-mark)[::-1]))-tr[3]-NOD(u)
def gaze(v,u,a):
 g=angle(u)
 # With an almost full profile, a frontal circle foreshortens to a thin
 # ellipse. Let the highlights move less than the projected iris.
 with v.at(471.29,218.46,1.,g):
  v.oval(-16.72,0.,18.14,43.7,INK)
  v.oval(-16.67,11.,10.84,13.18,0xff304a7e)
  v.oval(-16.34,10.96,6.91,8.57,0xff638bd0)
  v.oval(-16.84,-1.04,11.2,19.,INK)
  v.oval(-20.41+.043*(g-23),-5.25+.091*(g-23),5.23,7.65,C)
  v.oval(-11.8,-.3,3.56,4.02,C)
  v.dot(-16.7,11.78,1.9,C)
  f=event(u,.622,.32)+event(u,1.147,.44)
  if f:v.star(-14.91,5.1,5.26*f,C,1.,52.-g,1.137)
def tip(v,p,k,s,w):
 z=complex(*p) if not isinstance(p,complex) else p
 f=s-z
 d=f/(abs(f)+.00001)*1j*w
 v.curve([xy(z+d),(*xy(k+.76*d),*xy(s)),(*xy(k-.76*d),*xy(z-d)),()],INK)
def upper(v,u,a):
 # Fresh patch between hair and cheek; preserve the eyebrow and the flyaway.
 v.curve([(436.,222.),(442.2,214.,449.,212.,448.8,189.),
          (451.,178.),(463.,178.5),(473.,184.),(481.6,195.),
          (487.,201.),(491.,213.),(493.,226.),(486.,231.7),
          (447.,232.),(436.,229.1),()],SKIN)
 v.curve([(440.,223.),(450.,200.),(447.2,184.3),(466.,182.),
          (471.,185.2),(480.,198.),(484.,201.5),(485.,216.),()],SKIN)
 # The near side is the hinge in this projection. The long side drifts
 # towards the nose as the eyelids close over the cornea.
 def k(q,z):return (1.-a)*np.array(z)+a*np.array(q)
 inner,h,i,c=k([[454.,198.6],[468.,194.56],[483.,223.56],[469.5,225.47]],
               [[441.,214.],[450.,207.6],[470.7,213.6],[479.,222.8]])
 outer,j,m,d=k([[454.,192.24],[473.,188.3],[487.2,221.6],[479.3,225.32]],
               [[440.39,210.6],[454.,202.8],[476.,208.071],[480.4,220.3]])
 left=k([443.22,226.2],[441.,214.])
 lid=[tuple(inner),tuple(np.r_[h,i,c])]
 if a>.005:
  q=k([456.,229.1],[456.,211.])
  cur=k([444.33,214.11],[441.,214.])
  lower=shape(*lid,(*q,*left),(*cur,*inner),())
  v.path(lower,0xfffff9ee)
  with v.at():
   v.clipshape(lower)
   gaze(v,u,a)
  v.curve([tuple(left+(-4.2,-.58)),(*tuple(left+(3.2,-1.33)),*tuple(left+(8.8,1.54))),
           (*tuple(left+(3.06,1.1)),*tuple(left+(-4.22,.93))),()],INK,a=S(a,.12,.79))
  v.line(463.,226.9,465.44,227.67,INK,1.72,S(a,.62,1.))
 v.curve(lid+[tuple(d),tuple(np.r_[m,j,outer]),()],INK)
 for s,z in enumerate((-6.-9.3j,-11.8-5.1j,-12.5+.54j)):
  base=complex(*(outer*.54+inner*.46))+2.51+(s-1)*1.31j
  ray=z*(.72+.28*a)*turn(-13.*(1.-a))
  tip(v,base,base+ray*.68+2.44j,base+ray,1.56)
 for t in (.565,.741,.849):
  l=1.-t
  q=l**3*outer+3*l*l*t*j+3*l*t*t*m+t**3*d
  col=complex(*q)
  tip(v,col-.6-1.05j,col+4.09+1.5j,col+8.33*(.33+.67*a)+(t-.67)*10j-2.8j*(1.-a),.39+1.01*a)
 v.curve([tuple(d+(-4.,-4.)),tuple(d+(2.7,1.8)),tuple(c+(-1.,.1)),()],INK)
 if a>.13:
  v.curve([(outer[0]+.3,outer[1]-5.1),(*tuple(j+(2.,-6.)),*tuple(m+(1.,-7.)),*tuple(d-(-2.,5.)))],INK,1.32,S(a,.13,.84)*.97)
 # Taper the bang to meet the nose.
 v.curve([(418.4,191.1),(416.2,199.,419.1,210.,422.53,211.28),
          (427.7,208.8,431.3,200.,430.55,192.59),()],INK)
def tendril(v,u):
 # The small lock behind the ear can lift freely without exposing the
 # clipped remnants of the previous curls. Its root follows the head.
 clear(v,[(504.2,346.),(541.,343.9),(539.6,355.3),(538.4,365.5),
          (532.74,373.82),(522.05,366.91),(506.,364.7),()])
 v.curve([(513.52,368.1),(524.3,365.58,534.8,374.4,544.3,382.5),
          (539.,386.),(527.7,379.33,518.,377.3,513.52,368.1),()],0xff172746)
 bend=2.72*sin(4.04*u-.88)+1.42*NOD(u-.126)
 lift=-1.85*sin(5.73*u-.93)+.52*bend-2.14
 v.curve([(501.2,339.),(505.,354.,511.,355.,518.,357.5),
     (523.1+bend,359.16+lift,526.+bend,362.6+lift,525.2+bend,365.24+lift),
     (533.43+bend,361.8+lift,526.3,354.,524.,350.4),
     (529.,354.36,537.,358.,545.27,360.1),
     (542.6,357.,545.8,348.,544.,342.),(531.,333.),()],0xff172746)
 v.curve([(501.,329.),(496.5,342.,492.78,355.7,508.7,361.64+lift),
      (503.92,357.,504.36,350.,508.6,345.8),(516.,340.),()],0xff172746)
def draw(v,u):
 tendril(v,u)
 lower(v,BREATH(u),SMILE(u),1,ROUND(u))
 upper(v,u,OPEN(u))

def act(r):
 from acting_body import hinge,ramp
 # Upright neck at the scarf knot. The loose ends keep their own wind.
 f=r.patch((300,0,923,441),7)
 x,y=f.x,f.y
 w=ramp(412.,329.,y)*ramp(910.,762.,x)*ramp(308.,355.,x)
 hinge(f,494.,331.,w,1.,lambda t:NOD(t-ZERO))
 # Breathing changes the angle of the raised brow. Let the cheek hatching
 # rise a beat after the eyes squeeze shut.
 eye=r.patch((417,123,515,209),4)
 x,y=eye.x,eye.y
 w=ramp(154.,168.,y)*ramp(187.,173.,y)*ramp(443.,461.,x)*ramp(487.,472.,x)
 eye.pose(lambda t:(1.-OPEN(t-ZERO))-.26*SMILE(t-ZERO),.83*w,3.08*w)
 cheek=r.patch((402,212,502,277),4)
 x,y=cheek.x,cheek.y
 w=ramp(249.,239.,y)*ramp(225.,234.,y)*ramp(415.,436.,x)*ramp(488.,463.,x)
 cheek.pose(lambda t:SMILE(t-ZERO-.041)-.6+.23*(1.-OPEN(t-ZERO)),1.69*w,-4.38*w)
