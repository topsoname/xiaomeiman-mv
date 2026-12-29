"""The double white line is woven continuously down to the same knot."""
from whitesail import *
def neck(v,f):
 g=f.g
 portrait.underjaw(v,g)
 r=f.stage
 b=g.breath
 t=g.t
 # Curve over each shoulder. The points of the V remain registered
 # to the knot rather than relative to the moving cuffs.
 q=f.anchor
 nose=q(.0,591.)
 outer=q(.0,643.)
 h=g.hold
 def G(x):return 1.57*x-11.9*r-3.1*h
 def edge(s):return f((210.21+7.1*r)*s,500.81+G(s),34.)
 def inner(s):return f(65.37*s,480.6,26.)
 left=inner(-1)
 right=inner(1)
 a=shape(xy(edge(-1)),A(f(-179.,464.+G(-1)),f(-99.,449.+3.*h),left),
   A(f(-48.,498.),q(-8.6,564.),nose),A(q(8.6,564.),f(48.,498.),right),
   A(f(99.,449.+3.*h),f(179.,464.+G(1)),edge(1)),
   A(f(159.,519.+G(1),62.),q(111.,608.),outer),
   A(q(-111.,608.),f(-159.,519.+G(-1),62.),edge(-1)),())
 v.path(a,NAVY)
 with v.at():
  v.clipshape(a)
  for k in (0.,1.):
   p=lambda s:f(s*(218.-23.*k),471.+G(s)-9.*k,36.)
   w=lambda s:f(s*(178.-22.*k),463.+G(s)-3.63*k,44.)
   l=lambda s:q(s*87.,570.-14.*k)
   e=q(.0,616.-14.*k)
   v.curve([xy(p(-1.)),A(w(-1.),l(-1.),e),A(l(1.),w(1.),p(1.))],WHITE,7.23-.66*k)
 for s in (-1.,1.):
  pencil(v,f(9.*s,517.-2.*b,46.),f(24.*s,499.+1.*b,46.),f(61.*s,501.-3.*r,44.),2.7)
 # Two folded panels enter a single knot from above.
 for s in (1.,-1.):
  q=f.anchor
  a=q(147.*s,544.-4.5*r);n=q(.0,619.);e=q(.0,636.)
  l=[xy(a),A(q(s*102.,577.-2.2*r),q(s*51.,603.),n),xy(e),
      A(q(s*94.,649.),q(s*112.,613.),a),()]
  v.curve(l,CORAL);v.curve(l,INK,3.06)
  pencil(v,q(s*75.,602.),q(s*51.,619.),q(s*8.,627.),4.38)
def tie(v,F):
 from longing import paint
 paint(v,F)
def act(v,g,texture=None):
 f=Frame(g)
 shirt(v,f)
 sleeves=[Sleeve(Arm(g,s))for s in (-1,1)]
 for k in sleeves:k.under(v)
 for k in sleeves:k.sleeve(v)
 neck(v,f)
 with v.at():
  # The tie is free in front of the blouse. The elbows pass in front
  # of it, including the cap beyond the wrist's split plane.
  for k in sleeves:v.clipshape(k.limb.full,True)
  tie(v,f)
 portrait.scalp().draw(v,g,texture)
 for k in sleeves:k.front(v)
