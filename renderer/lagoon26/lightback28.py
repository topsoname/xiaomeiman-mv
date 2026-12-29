"""Re-aim the glass behind the camera, keeping the grade and deck water."""
import postmarks,shorefocus
import mariner28 as projection
from relay import wavelet
class Clear:
 def __init__(self,v):self.v=v
 def __getattr__(self,tag):return getattr(self.v,tag)
 def bar(self,x,y,w,angle,color,width,alpha=1.):
  if w==292. and angle==0.:
   # The short high cirrus skims above the lens, never through its cap.
   return wavelet(self.v,x+46.,y-34.5,126.,4.34,color,.84*alpha)
  return self.v.bar(x,y,w,angle,color,width,alpha)
def install():
 if getattr(shorefocus,'_lightback28',False):return
 prior=postmarks.pier_sky
 def sky(v,u,slip=0.):prior(Clear(v),u,slip)
 postmarks.pier_sky=sky
 before=shorefocus.coast
 def coast(v,x,y,z,*args,**kw):
  if abs(x-94.)>.002 or abs(y-780.)>.002 or abs(z-.587)>.0002 or not 181.478<v.t<185.86:
   return before(v,x,y,z,*args,**kw)
  postmarks.deckwater(v,v.t-postmarks.MARK+2.687)
  projection.behind(v)
 shorefocus.coast=coast
 shorefocus._lightback28=True
