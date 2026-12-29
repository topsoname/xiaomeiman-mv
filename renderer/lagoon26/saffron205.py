"""Read the closing arm overlap in the same two colours as the cuff.
All masks come from the posed armature and the final smooth outer contour.
"""
import nautical as dress
import handlight as pen
from paper import sk,S,pm,WH,shape,lerp
from indicate import xy
from relay import tint
from math import sqrt,atan2
# Strength of occlusion, reach on the upper arm, underside light, cloth
studies=[None,
 (.51,13.9,0.,0.),(.33,21.2,.62,.2),(.61,18.8,.28,.44),
 (.27,15.3,.77,.34),(.0,0.,.89,0.),
 (.445,12.8,.58,.39),(.58,15.2,.613,.281),(.622,9.67,.631,.471),
 (.5,12.,.499,.235),(.67,17.33,.71,.337)]
pick=7
def alpha(s):
 f=60.*s.a.g.t
 return S(f,12328.5,12343.)*S(f,12426.,12384.)
def coords(s):
 z=s.a
 end=s.end
 w=pen.camera(z.wrist)
 u=pen.direction(w-end)
 h=(z.wrist[2]-z.elbow[2])/230.
 angle=(s.root-end)*u.conjugate()
 # No side change at the crossed silhouette. The actual clipping mask
 # tells us which edge is visible, even when both are visible for a beat.
 return end,w,u,h,angle
def roll(v,base,u,colour,stops,base_alpha=1.,blend=sk.BlendMode.kSrcATop):
 stamp=sk.Paint(AntiAlias=True)
 stamp.setBlendMode(blend)
 stamp.setShader(sk.GradientShader.MakeLinear([xy(base),xy(base+u)],
   [tint(colour,base_alpha*min(1.,max(0.,val)))for x,val in stops],[x for x,val in stops]))
 v.c.drawPaint(stamp)
def ribbon(v,s,p,full,scale,lift,colour,soft):
 if scale<=.003:return
 e,w,u,h,angle=coords(s)
 width=lift*(.44+.56*h)
 x=max(25.,min(41.,.31*abs(w-e)))
 # Keep the crook at skin tone, and lay the soft side of the cast
 # along the proximal side of the wrist. Work behind the common outline.
 with v.at():
  v.clipshape(p)
  if full:v.clipshape(s.limb.full)
  v.clipshape(s.limb.front,True)
  if pick>=6:
   # Flatten the shadow toward the tangent at the crook and let it
   # thicken where the wrist points at the viewer.
   q=sk.Matrix()
   angle=atan2(u.imag,u.real)*180./3.14159265359
   base=e+u*x
   q.setRotate(-angle,base.real,base.imag)
   q.postTranslate(-base.real,-base.imag)
   q.postScale(1.+.00169*width,1.+width/42.)
   q.postTranslate(base.real,base.imag)
   q.postRotate(angle,base.real,base.imag)
   with v.at():
    r=sk.Path(s.limb.front)
    r.transform(q)
    v.clipshape(r)
    k=13.2 if pick in (6,8) else 20.
    fn=0xfff9b891 if full else 0xffedb58f
    roll(v,base-u*k,u*179.,fn,[(.0,.0),(.076,.041),(.157,.85),(.29,.957),(.87,.68),(1.,.44)],scale)
   if pick==9:return
   width*=.555 if pick in (6,8) else .351
   scale*=.683 if pick in (7,10) else .473
  rim=sk.Path()
  pm(WH,1.,2.*width).getFillPath(s.limb.front,rim)
  v.clipshape(rim)
  roll(v,e+u*(x-24.),u*193.,colour,[(0.,.0),(.067,.21),(.136,.91),(.22,.96),(.48,.67),(.82,.43),(1.,.25)],scale)
  if soft>0.:
   near=sk.Path()
   pm(WH,1.,2.*width*.472).getFillPath(s.limb.front,near)
   v.clipshape(near)
   roll(v,e+u*(x-13.),u*112.,0xffcf6966,[(0.,0.),(.27,.74),(.47,.86),(.81,.57),(1.,.34)],.54*scale*soft)
def crook(v,s,opts,k):
 if k<.001:return
 a,w,b,cloth=opts
 ribbon(v,s,s.limb.upper,True,k*a,w,0xffedaf8b,.673)
def lip(v,s,opts,k):
 if k<.001:return
 a,w,b,cloth=opts
 if cloth>0.:
  ribbon(v,s,s.skin,False,.61*k*cloth,w*.795,0xffe6a073,.46)
def form(v,s,opts,k):
 a,w,b,cloth=opts
 if k*b<=.001:return
 e,j,u,h,angle=coords(s)
 path=s.limb.front
 shift=-(6.73+4.48*h)*1j-1.98*s.a.s
 edge=sk.Path(path);edge.offset(*xy(shift))
 with v.at():
  v.clipshape(s.limb.full)
  v.clipshape(path)
  v.clipshape(edge,True)
  # Skin turns down near the elbow. Taper the plane into the wrist.
  run=abs(j-e)+79.
  roll(v,e-u*51.,u*run,0xfff6bc91,[(.0,.26),(.145,.72),(.327,.83),(.49,.53),(.768,.19),(1.,.0)],k*b*.718)
class Fill:
 def __init__(self,v,s):
  self.v=v;self.s=s
  self.k=alpha(s)
 def __getattr__(self,tag):return getattr(self.v,tag)
 def path(self,p,c,sw=0.,a=1.):
  v=self.v
  v.path(p,c,sw,a)
  if sw or not a:return
  s=self.s
  if c==pen.SKIN and p is s.limb.full:
   crook(v,s,studies[pick],self.k)
   form(v,s,studies[pick],self.k)
  elif c==pen.SKIN and p is s.limb.front:
   form(v,s,studies[pick],self.k)
  elif p is s.skin and c==dress.CLOTH:
   lip(v,s,studies[pick],self.k)
def ink(v,s):
 return Fill(v,s) if pick and alpha(s)>.001 else v
def install():
 base=dress.Sleeve
 if getattr(base,'_saffron205',False):return
 class Film(base):
  _saffron205=True
  def under(self,v):super().under(ink(v,self))
  def sleeve(self,v):super().sleeve(ink(v,self))
  def front(self,v):super().front(ink(v,self))
 dress.Sleeve=Film
