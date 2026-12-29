"""Shadows cast from the lifted cat onto the postcard, limited by its die cut."""
from functools import wraps
import tender,catline
from paper import Paper,sk,S
inks=[None,
 (.097,-.047,.099,1560.,.053,0xff394170,0),
 (.165,-.091,.144,2370.,.081,0xff34366b,0),
 (.173,-.062,.087,1280.,.053,0xff3a487c,1),
 (.134,-.092,.107,1380.,.043,0xff293063,0),
 (.186,-.135,.22,1800.,.076,0xff5b4466,0),
 (.168,-.09,.133,1360.,.063,0xff344687,2),
 (.225,-.073,.118,1430.,.042,0xff404c88,2),
 (.148,-.109,.135,1500.,.025,0xff434b81,2),
 (.185,-.059,.106,1650.,.087,0xff475595,2),
 (.167,-.069,.117,1610.,.054,0xff38467b,2),
 (.154,-.094,.102,1265.,.041,0xff35477f,2)]
pick=10
class Surface(tender.Trim):
 def __init__(self,v,w,tint):
  super().__init__(v,w)
  self.color=tint
 def path(self,p,c,sw=0,a=1):
  if sw>=1.48:
   Paper.path(self,p,self.color)
   Paper.path(self,p,self.color,sw+2.*self.w)
def shade(v,q,w,opts):
 a,ux,uy,lamp,spread,color,edge=opts
 z=1088.*(1.-1./q.s)
 # The live print and this plane use the same pinhole. Project from
 # the card surface back to space, then towards the field of light.
 e=S(v.t*60.,10624.11,10630.)*S(v.t*60.,10743.,10736.)
 height=z/max(.1,1.-z/lamp)
 k=(1.+height/lamp)/q.s
 mix=e*a*S(z,.03,38.)
 if mix<.002:return
 with v.at():
  v.clip(-239.,-269.,478.,538.,2.68)
  if edge==1:
   clip=sk.Path();clip.addRect(sk.Rect.MakeXYWH(-216.,-246.,432.,432.))
   v.clipshape(clip,True)
  r=spread*height
  p=sk.Paint()
  p.setAlphaf(min(1.,mix))
  if r>.02:p.setImageFilter(sk.ImageFilters.Blur(.8*r,r))
  v.c.saveLayer(None,p)
  with v.at(ux*height,uy*height,k):
   catline.body(Surface(v,w*.56,color),q)
  if edge==2:
   p=sk.Paint(BlendMode=sk.BlendMode.kSrcIn)
   p.setShader(sk.GradientShader.MakeRadial((94.,-113.),145.,
     [0xa9e34d29,0xafe55024,0xd3ad577a,color],[.0,.618,.73,1.]))
   v.c.drawPaint(p)
  v.end()
def install():
 before=tender.outline
 if getattr(before,'_sunpaper200',False):return
 @wraps(before)
 def shadow(v,q,w):
  if pick and 10624.11<v.t*60.<10743. and abs(q.t+176.42-v.t)<.00001:
   shade(v,q,w,inks[pick])
  return before(v,q,w)
 shadow._sunpaper200=True
 tender.outline=shadow
