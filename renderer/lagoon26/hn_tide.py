"""Two thoughts float up. One catches the last sunlight, the other the moon."""
from hn_tint import *
from hn_heat import waterline
import sandthought as sea
from indicate import xy,turn
from harbour import INK,FUR,DARK,FOLD,PINNA,stroke as hairs
from peepstage import kerchief,tails,collar,knot

_base_actor=sea.actor
_base_words=sea.text_and_tide

def reflected(v,day,night):
 # Light falls towards the nose on the look left, then reverses direction.
 # Keep the two accent colours out of the eyes and the pen line.
 if day>.002:
  pool(v,-162.,-115.,203.,294.,0xffffb04f,.36*day)
  pool(v,-195.,-28.,113.,112.,0xffffe67c,.26*day)
 if night>.002:
  pool(v,184.,-127.,251.,326.,0xff8ed1ff,.369*night)
  pool(v,216.,12.,105.,121.,0xffabdaff,.28*night)

def actor(v,b):
 t=v.t
 if not 78.715<t<82.424:return _base_actor(v,b)
 sun=sea.thought(t,0)
 moon=sea.thought(t,1)
 u=S(t,80.021,80.665)
 day=sun.opacity*(1.-.61*u)
 night=u*(1.-S(t,81.871,82.238))
 o=b.bust
 with v.at(*xy(b.centre),b.camera):
  z=o.center
  chest=shape((z.real-100.,84.),(-148.,175.,-164.,229.,-174.,367.),
             (166.,391.),(151.,219.,157.,175.,z.real+106.,85.),())
  v.path(chest,FUR)
  with v.at():
   v.clipshape(chest)
   pool(v,-33.,133.,263.,153.,0xffca8973,.23)
   pool(v,-173.,153.,121.,248.,P,.226*day)
   pool(v,166.,166.,115.,240.,J,.248*night)
  v.path(chest,INK,8.08)
  for s in (-1.,1.):
   v.curve([(89.*s,226.),(84.*s,241.,95.*s,303.,83.*s,336.),
           (79.*s,317.,76.*s,249.,89.*s,226.)],N)
  with v.at(*xy(o.center),o.size):
   c=kerchief(o.pose,o.breeze,o.slip,o.angle,o.short)
   tails(v,c)
   collar(v,c,.0j,1.019)
   knot(v,c)
   head=o.head
   for s in (-1,1):
    e=head.ears(s)
    p=e.path(PINNA)
    v.path(p,FUR)
    with v.at():
     v.clipshape(p)
     reflected(v,day,night)
     e.mark(v,DARK if s<0 else FOLD)
    v.path(p,INK,o.pen)
   v.path(head.contour,FUR)
   with v.at():
    v.clipshape(head.contour)
    reflected(v,day,night)
    # A sliver of reflected light along the inside of the outer cheek.
    if day>.003 or night>.003:
     for sign,amt in ((1.,day),(-1.,night)):
      if amt<.003:continue
      with v.at(12.5*sign,8.6):
       v.clipshape(head.contour,True)
       v.all(WH,.596*amt)
   v.path(head.contour,INK,o.pen)
   head.features(v)
   for origin,root,tip,width in head.whiskers():hairs(v,origin,root,tip,width)

def inside(v,j,k,a):
 # Each wave has the same period and phase as the original white hem.
 # Reading through either drop, one can still see the sea behind the cat.
 t=v.t
 rim=sk.Path()
 rim.addOval(sk.Rect.MakeLTRB(-350.,-k,350.,k))
 v.clipshape(rim)
 if j:
  wash(v,(.0,-k),(.0,k),[op(0xff34599a,.785*a),op(0xff233d72,.12*a),
       op(0xff315291,.883*a)],[.0,.489,1.])
  pool(v,94.,-154.,113.,117.,0xffffdc89,.264*a)
 else:
  pool(v,29.,-155.,109.,106.,0xfffbd481,.26*a*S(t,79.182,79.448))
 for q,(y,amp,per,sp,ph) in enumerate(((174.,16.,481.,34.,1.),(208.,13.,503.,62.,.0))):
  bank=polygon([(x,waterline(t,x,y,amp,per,sp,ph)) for x in range(-373,390,13)]+
               [(388.,k+22.),(-389.,k+22.)])
  if j:
   top=0xff5c85d6 if not q else 0xff2e5191
   base=0xff243c74 if not q else 0xff172d5f
  else:
   top=0xfffdb057 if not q else 0xffeb743e
   base=0xfffa753b if not q else 0xffe6392b
  wash(v,(0.,y-amp),(0.,k),[op(top,.66*a),op(base,.81*a)],None,bank)
 # A wavering reflection directly beneath the single sparkle.
 x=119.
 y=waterline(t,x,174.,16.,481.,34.,1.)
 pool(v,x,y+20.,122.,104.,P,.239*a)
 for i in range(5):
  phase=t*4.42+i*2.91
  dx=17.*sin(phase*.592)
  v.bar(x+dx,y+9.+i*11.3,41.+19.*cos(phase),.0,0xffffecad,
        3.39-.182*i,(.62+.153*sin(phase))*a)
 pulse=event(t,80.639,.837) if j else event(t,79.36,.793)
 pool(v,119.,140.,42.+24.*pulse,44.+22.*pulse,WH,(.183+.345*pulse)*a)
 if j:
  # The crescent and a few stars light up successively after the glance.
  for x,y,w,lag in ((-98.,-155.,3.1,.0),(-58.,-219.,4.41,.07),
                    (169.,-173.,2.91,.28),(211.,-88.,3.12,.43)):
   v.dot(x,y,w,C,(.52+.38*event(t,80.462+lag,.79))*a)

def waters(v,j,h,alpha,pin=True):
 if 78.926<v.t<82.011 and h.x>.241 and alpha>.002:
  k=h.y*350./h.x
  with v.at(*xy(h.z),h.x/350.,h.angle):
   inside(v,j,k,alpha)
 _base_words(v,j,h,alpha,pin)

def install():
 sea.actor=actor
 sea.text_and_tide=waters
