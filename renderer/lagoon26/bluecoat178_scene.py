"""A pulse passes through starlight already present in the dog's coat.
The bright line has no moving endpoint. The underlying dog, air, meteors
and the wipe to the pair of leaves retain their original positions and timing.
"""
from paper import sk,S,P,WH,sin,cos,exp,C
from functools import wraps,lru_cache
from relay import pool
from indicate import xy,stamp
import ns_sky as sky
from noon10_trace import Threads
from littlewish import SCALE

START,END=142.393,143.93
def episode(t,a,b,c):return S(t,a,b)*(1.-S(t,b,c))

from paper import shape,pm
@lru_cache(None)
def indigo():
 from noon10_trace import ORIGINAL
 from pupseat import BIB,ANKLE,CUFF,FLAG,HEEL,TURNBACK,HAUNCH_LIGHT
 from nightpaw import unit
 m=ORIGINAL.sky.base
 s=m.dog
 f=m.foot
 # Composite the actual cut-outs in their printed order. A mask can
 # neither darken the pale bib nor erase the black taper of the heel.
 def add(a,b):return sk.Op(a,b,sk.PathOp.kUnion_PathOp)
 def skip(a,b):return sk.Op(a,b,sk.PathOp.kDifference_PathOp)
 def highlight(subject,plan,white):
  under=skip(subject,plan)
  return add(under,skip(plan,white))
 def outline(p,width=8.):
  r=sk.Path();pm(C,1.,width).getFillPath(p,r);return r
 torso,fore,hip,back,tail,collar=s.outline
 coat=skip(back,s.heel.path(ANKLE))
 coat=highlight(coat,tail,s.flag.path(FLAG))
 coat=skip(coat,s.flag.path(TURNBACK))
 forearm=f.outline
 axis=unit(f.axis+unit(f.b-f.e))
 x=f.b;mid=x-axis*53.
 paw=shape(xy(mid-axis*20.+110.j*axis),stamp(mid-52.j*axis+axis*58.,mid-50.*axis-37.j*axis,mid-110.j*axis),
     xy(x+181.*axis-130.j*axis),xy(x+181.*axis+130.j*axis),())
 coat=highlight(coat,forearm,paw)
 coat=highlight(coat,torso,add(s.body.path(BIB),s.body.path(HAUNCH_LIGHT)))
 coat=highlight(coat,hip,s.hip.path(HEEL))
 coat=highlight(coat,fore,s.leg.path(CUFF))
 coat=skip(coat,collar)
 coat=skip(coat,s.face.outline())
 for p in [torso,hip,fore,collar,tail,forearm,back]:
  border=outline(p,9.5)
  if p is back:border=skip(border,add(add(torso,fore),hip))
  if p is torso:border=skip(border,add(hip,fore))
  if p is hip:border=skip(border,fore)
  if p is tail or p is forearm:border=skip(border,torso)
  coat=skip(coat,border)
 coat.transform(sk.Matrix.MakeAll(m.size*SCALE,.0,m.view(0j).real,.0,m.size*SCALE,m.view(0j).imag,.0,.0,1.))
 return coat

@lru_cache(None)
def chart():
 import noon10_trace as trace
 o=trace.ORIGINAL
 m=o.sky.base
 dots=[]
 for n,(z,r,col,v,tail) in enumerate(o.layers):
  if tail not in (.926,1.,.988,.864,.969,.921):continue
  # Extend the exposure of dust already in the frame on the narrow band
  # continuing the milky way behind the drawing. Keep the face clear.
  y=z.imag+.503*(z.real-361.)-542.
  a=exp(-.5*(y/110.)**2)
  if a<.055 or r*v*a<.078:continue
  dots.append((z,r,v*a,col,2.56*sin(n*37.11)))
 mdl=o.sky.bear.pattern;a=Threads(mdl)
 d=a.detail
 knots=[d['curl'][0],d['tail'][1],d['tail'][2],d['tail'][-1],*d['collar'][:3],m.guide['badge']]
 # These are the same knots as in the opening line drawing.
 return dots,knots,mdl.curves[1]

def ice(v,p,r,col,level,an=0.,slim=1.22):
 if level<.008:return
 x,y=xy(p)
 pool(v,x,y,2.89*r,2.35*r,col,.266*level)
 v.star(x,y,r*1.3,col,.88*level,an,slim)
 v.star(x,y,r*.872,WH,.97*level,an,slim)
 v.dot(x,y,r*.196,WH,.93*level)

def draw(v,t):
 dots,knots,eye=chart()
 stars,cloud,jewels,shine,light=1.24,1.07,1.06,.62,.91
 a=S(t,START,142.769)*(1.-S(t,143.411,END))
 if a<.001:return
 x=episode(t,142.599,143.009,143.646)
 with v.at():
  v.clipshape(indigo())
  if cloud:
   with v.at(374.,535.,1.,-27.):
    pool(v,0.,129.,448.,160.,0xff182859,.495*cloud*a)
    pool(v,0.,-55.,509.,149.,0xff16337d,.44*cloud*a)
    pool(v,-22.,4.,379.,124.,0xff8191f0,.344*cloud*a)
    pool(v,-.0,-9.,328.,51.,0xffb0daff,.285*cloud*a*x)
  if stars:
   for z,r,w,color,ph in dots:
    k=.815+.161*cos((t-142.4)*4.56+ph)
    v.dot(*xy(z),r*(1.18+.2*x),color,stars*k*w*a*1.33)
  if light:
   z=sky.stream.place(t)
   # Grazing warm reflection on the same side as the moving meteor.
   y=sky.FIRING
   level=episode(t,y-.52,y-.084,y+.17)*a*light
   p=694.+411.j
   lamp=p+(z-p)*.51
   if level>.005:
    pool(v,*xy(lamp),202.,138.,0xffffdf9f,.629*level)
    pool(v,*xy(lamp),83.,101.,0xfffffcf2,.717*level)
 if jewels:
  for i,p in enumerate(knots[:5]):
   delay=(0.,.089,.142,.219,.291,.356,.421)[i]
   s=episode(t,142.435+delay,142.772+delay,143.231+delay)
   value=a*(.311+.689*s)
   if i in (0,2,3):
    size=(15.,0.,7.,10.,0.,13.,0.)[i]*(.611+.389*s)
    ice(v,p,size,P if i%3==0 else 0xffcee2ff,value*jewels,-6.-8.*s)
 if shine:
  # The exact point at which the eye was first drawn in stars.
  pulse=episode(t,142.819,143.173,143.468)
  if pulse:
   ice(v,eye,9.28*(.59+.41*pulse),0xffd5f2ff,pulse*shine,-9.+18.*S(t,142.891,143.376),1.17)
   pool(v,*xy(eye),13.,15.,0xffffea90,.127*shine*pulse)
def install():
 prior=sky.Watch.body
 if getattr(prior,'_bluecoat178',False):return
 @wraps(prior)
 def exposed(self,v,t):
  prior(self,v,t)
  if START<t<END:draw(v,t)
 exposed._bluecoat178=True
 sky.Watch.body=exposed
