"""A low, flexible sill projects the passing cat. The five upper rules stay separate."""
from paper import *
from breezy import breath
import melody,gait
from score6_cat import presence

def raised(t):
 return S(t,101.241,101.643)*(1.-S(t,103.642,104.399))
def lift(x,u,k):
 return k*(19.8+.146*(melody.water(x,u)-689.))
def upper(t,x,k):
 # The staff leaves room above the pointed ears. While he bounds up
 # the last wave the wind opens the two curves slightly further apart.
 swell=breath(t,103.472,103.711,104.076)*exp(-((x-1543.)/296.)**2)
 return 13.78*k+12.83*swell
def springs(m):
 # Project ankle forces from the unscaled cycle. Each paw creates a little
 # deflection, at a stationary x, which relaxes just before the toe leaves.
 if not 101.474<m.t<104.4:return ()
 r,q=gait.score_pose(m.u,lambda x:0.)
 result=[]
 for p in r.paws:
  if not p.planted:continue
  d=breath(p.phase,.0,.082,.237 if p.front else .234)
  result.append((p.contact[0]+3.,3.71*presence(m.t)*d))
 return tuple(result)

TINT=1.
def lip(v,m):
 t=m.t
 if t<=101.411:return
 k=raised(t)
 phase=S(t,101.399,102.031)
 # A low front runs a little ahead of the first footfall. Keep it on
 # the ground, away from the incoming stroke of the large first note.
 end=-31.+2577.*phase
 if end<=-7.:return
 points=[(x,m.rail(x)) for x in range(-7,1944,12)]
 live=S(t,101.421,101.685)
 paint=TINT*S(t,101.57,102.19)*(1.-S(t,103.813,104.413))
 if paint>.001:
  with v.at():
   v.clipshape(polygon(points+[(1951.,1092.),(-12.,1092.)]))
   height=sk.GradientShader.MakeLinear([(829.,844.),(846.,1088.)],
       [op(0xffdeeefe,.489*paint),op(L,.874*paint)],[0.,1.])
   if phase<1.:
    mask=sk.GradientShader.MakeLinear([(end-522.,927.),(end+16.,1080.)],[WH,0x00ffffff])
    height=sk.Shaders.Blend(sk.BlendMode.kDstIn,height,mask)
   p=sk.Paint(AntiAlias=True);p.setShader(height)
   v.c.drawPaint(p)
  with v.at():
   v.clip(-10.,.0,max(.0,end+10.),1080.)
   gloss=paint*S(t,101.758,102.187)
   v.poly([(x,y+8.23)for x,y in points],WH,3.9,gloss*.849)
 if phase<1.:
  points=[(x,y)for x,y in points if x<end]+[(end,m.rail(end))]
 v.poly(points,N,3.+1.24*k,live)

def ground(v,m,r,q):
 k=presence(v.t)
 if k<.001:return
 # The contact shadow follows the local tangent. Its core is only
 # strong while the foot is down, and its tail follows the wind.
 for p in r.paws:
  f=k*(1.-S(p.lift,1.,25.))
  if f<.02:continue
  x,y=p.contact
  if x<-30. or x>1950.:continue
  a=degrees(atan2(m.rail(x+2.)-m.rail(x-2.),4.))
  with v.at(x,y,1.,a):
   v.oval(2.,3.71,46.8-12.*f,7.31,N,f*.136)
   v.oval(3.8,1.72,28.7,5.7,N,.293*f*f)

class Threads:
 def __init__(self,v):self.v=v
 def __getattr__(self,k):return getattr(self.v,k)
 def poly(self,p,c,w=0,*args,**kw):
  if c==N and w==3.:return
  return self.v.poly(p,c,w,*args,**kw)
