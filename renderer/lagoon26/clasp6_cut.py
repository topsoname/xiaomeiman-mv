"""Small contact accents in the chest-level pose. Use with both the water
reveal and the relay exposure. Body animation and the lens stay upstream.
Install after recall+dew6_scene below frame 12240, after relay above.
Every sleeve class is restored on return, also for failed draws."""
import nautical as suit
from paper import sk,S,pm,shape,op
from functools import wraps
from nautical import xy,A,direction,camera

# Thin washes over (255, 241, 224) skin make a #F9D6BA contact core.
APRICOT=0xfff9e1d3
# The soft side of the contact rolls off into the receiving surface.
RINGS=((1.,.051),(.917,.081),(.833,.119),(.746,.153),(.661,.166),
       (.58,.171),(.493,.159),(.406,.099),(.321,.061))
def wash(v,mask,a,axis,u,profile,tint=APRICOT):
 if a<=.001:return
 colors=[op(tint,float(w)) for w in profile]
 if isinstance(axis[1],complex):
  sh=sk.GradientShader.MakeLinear([sk.Point(*xy(z))for z in axis],colors,u)
 else:
  sh=sk.GradientShader.MakeRadial(sk.Point(*xy(axis[0])),float(axis[1]),colors,u)
 p=sk.Paint(pm(tint,float(a)))
 p.setBlendMode(sk.BlendMode.kMultiply)
 p.setShader(sh)
 v.c.drawPath(mask,p)
def edge(mask,d):
 q=sk.Path()
 mask.offset(float(d.real),float(d.imag),q)
 return q
def hem(v,k,amt):
 if amt<.002:return
 a,b=k.top,k.bottom
 u=k.u2
 n=k.n2
 left=a-u*(1.33333*k.radius2)
 right=b-u*(1.33333*k.radius2)
 # The two ends of this curved hem meet the very same seam.
 # The sloping underside is deeper on the inside of the sleeve.
 axis=(k.center+n*(k.radius*.66),k.center-n*(k.radius*.79))
 with v.at():
  v.clipshape(k.limb.full)
  v.clipshape(k.limb.upper)
  v.clipshape(k.round)
  v.clipshape(k.limb.front,True)
  for d,w in RINGS:
   c=shape(xy(a),k.near,A(right+d*17.6*u,left+d*8.4*u,a),())
   wash(v,c,w*amt,axis,[.0,.21,.49,.7,1.],[.0,.46,.97,1.,.24])
def cloth(v,F,pair,amt):
 if amt<.002:return
 # Only the lower hand bears against the garment, and only under the
 # heel of the palm / the knot. No outlining around raised fingertips.
 q=F.anchor(-42.,659.)
 with v.at():
  for k in pair:v.clipshape(k.limb.full,True)
  r=pair[0]
  for d,w in RINGS:
   c=edge(r.limb.front,d*(2.97+8.74j))
   wash(v,c,w*amt,(q,134.),[.0,.45,.78,1.],[1.,.9,.34,.0],0xfff8e6d9)
def clasp(v,pair,amt):
 if amt<.002:return
 a,b=pair
 wrist=camera(a.a.wrist)
 # Direction across the radius: reduce the occlusion as the back
 # of the wrist rolls away, instead of shading a traced hand outline.
 n=1.j*direction(a.limb.d[2].points[0]-wrist)
 e=(wrist-45.*n,wrist+53.*n)
 move=direction(b.limb.d[4].tip-b.limb.d[1].tip)*8.96+.55
 with v.at():
  v.clipshape(a.limb.front)
  v.clipshape(b.limb.front,True)
  for d,w in RINGS:
   ink=edge(b.limb.front,d*move)
   wash(v,ink,w*amt,e,[.0,.21,.4,.65,.87,1.],[.0,.62,1.,1.,.37,.0])
def lip(v,pair,amt):
 a,b=pair
 if amt<.002:return
 first=b.limb.d[1]
 # A short high-pressure point at the radial side of the forefinger.
 # It has its own endpoints both inside the back hand.
 h=first.high
 u=direction(h[0]-h[-1])
 n=-1j*u
 across=h[-1]-.1*u,h[0]-3.*u
 with v.at():
  v.clipshape(a.limb.front)
  v.clipshape(b.limb.front,True)
  for d,w in RINGS:
   p=edge(first.path,d*8.1*n)
   wash(v,p,amt*w,across,[0.,.21,.57,.79,1.],[.0,.71,1.,.49,.0])
def pad(v,k,amt):
 if amt<.002:return
 # The small bevel of a thumb folded behind an index.
 # Occupy only the visible part of the distal section of the thumb.
 finger,index=k.limb.d[:2]
 tip=finger.tip
 r=finger.r[-1]
 with v.at():
  v.clipshape(k.limb.front)
  v.clipshape(finger.path)
  v.clipshape(index.path,True)
  x=index.high[0];u=direction(index.high[1]-x)
  n=1j*u*k.a.s
  for d,w in RINGS:
   c=edge(index.path,d*n*(8.54 if k.a.s==1 else 10.76))
   wash(v,c,w*amt,(tip-finger.axis[-1]*(r*.827),r*1.54),[.0,.31,.77,1.],[1.,.9,.47,.0])
def elbow(v,k,amt):
 # At the point where the stroke runs out in the crook of the arm,
 # match its tangent for a taper ten units long. No joint displacement.
 if amt<.002:return
 e=k.end;w=camera(k.a.wrist)
 n=direction(w-e)
 h=1.j*n*k.a.s
 x=e+n*max(25.,min(41.,.31*abs(w-e)))
 def point(offset):
  low,high=24.,61.
  u=x+offset*n
  for _ in range(10):
   d=.5*(low+high)
   if k.limb.front.contains(*xy(u+d*h)):low=d
   else:high=d
  return u+.5*(low+high)*h
 q=point(.0);u=direction(point(5.)-q)
 side=1j*u*k.a.s
 a0=S(amt,.0,.12)
 amt=max(.04,(amt-.08)/.92)
 p=q-9.4*amt*u-.65*amt*side
 a=q+.84*u+1.41*side
 b=q+.84*u-1.41*side
 c=shape(xy(a),A(a-(4.32*amt+.51)*u,p+amt*(3.72*u+.62*side),p),A(p+amt*(3.47*u-.55*side),b-(4.22*amt+.52)*u,b),())
 with v.at():
  v.clipshape(k.limb.full)
  v.path(c,suit.INK,.0,a0)
  # Overlay only the short registration seam between both brush passes.
  v.line(*xy(point(.47)),*xy(point(6.21)),suit.INK,1.31,a=a0)

A0,B0=202.46,205.532
def mount(before):
 @wraps(before)
 def frame(v,g,*args,**kwargs):
  t=g.t
  if not A0<t<B0:return before(v,g,*args,**kwargs)
  entry=S(t,A0,202.708)
  weight=entry*(.785+.215*g.hold)
  cuff=entry*S(t,B0,205.084)
  stuck=weight*S(t,205.331,205.053)
  old=suit.Sleeve
  pair=[]
  # Let the original actor construct all its own pieces. Both sleeves
  # exist before the front layer draws the crossed palms, rear first.
  class Rest(old):
   def under(self,v):
    super().under(v)
    pair.append(self)
    hem(v,self,cuff)
   def front(self,v):
    rear=self.a.s<0
    if rear:
     # Wrist recedes from the blouse before the fingers let go.
     cloth(v,self.F,pair,.64*weight*S(self.a.wrist[2],202.,151.))
    else:
     clasp(v,pair,stuck)
     lip(v,pair,.899*stuck)
    super().front(v)
    pad(v,self,(.65 if rear else .68)*cuff)
    elbow(v,self,cuff)
  try:
   suit.Sleeve=Rest
   return before(v,g,*args,**kwargs)
  finally:
   suit.Sleeve=old
   pair.clear()
 return frame
def install():
 if getattr(suit,'_clasp6_cut',False):return
 suit.act=mount(suit.act)
 suit._clasp6_cut=True
