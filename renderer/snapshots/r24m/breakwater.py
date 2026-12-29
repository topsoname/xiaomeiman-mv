"""Moving water and the breach of a whale, in the low camera."""
from graphics import *
from wavelet import circles
from voyage import DEEP,PALE
from voyage_whale import pathxy

@lru_cache(1)
def abscissa():return np.arange(-160.,2091.,6.)
def bell(x):return np.exp(-x*x)
class Swell:
 def __init__(self,ch):
  self.ch=ch
  self.t=t=ch.b
  self.level=ch.oy+117*S(t,.25,2.34)
  self.strength=q=S(t,-.141,.117)
  self.live=-.141<t<2.
  if not self.live:return
  # A lift just before impact, an opening in its center, two shoulders
  # and a smaller return wave at the falling curtain of spray.
  x=abscissa()
  self.x=x
  r=sat(t+.12)
  force=event(t,-.346,1.606)
  back=event(t,.527,1.139)
  h=158+74*r
  L0=582.-361.*t
  R0=683.+738.*t
  dx=x-656.
  left=bell((x-L0)/(h*.8))
  right=bell((x-R0)/h)
  lift=bell(dx/(112.+423*r))
  raised=-39*event(t,-.31,.739)*lift
  far=-23*back*(bell((x-199.)/183.)+.62*bell((x-1341.)/153.))
  raised+=force*(28*lift-35*left-24*right)+far
  wobble=np.sin((x+174*t)*tau/847.7+.238)+.33*np.cos((x-203*t)*tau/514.)+.146*np.sin((x-77*t)*tau/313.+2.)
  self.crest=self.level+q*((15+8*force)*wobble+raised)
  # Thin the foreshortened edge at the trough. A second curl grows out
  # of each shoulder. Their front edges have different speeds.
  white=12.6+2.8*np.cos(x*.011+3*t)+7*force*(.26+left+right)
  blue=13.4-3.1*np.sin(x*.016-3*t)+6.4*force+7*back
  self.white=self.crest+white*q
  self.blue=self.white+blue*q
 def level_at(self,x,band='crest'):
  return float(np.interp(x,self.x,getattr(self,band)))
 def reflection(self,v):
  c=self.ch
  if self.t<.63:
   circles(v,c.u,c.horizon,(c.ox,c.oy),c)
 def paint(self,v):
  if not self.live:return
  x=self.x
  q=self.strength
  def slab(y,ink,a):
   v.path(pathxy(np.c_[np.r_[x,2098,-195],np.r_[y,1520,1520]],True),ink,0,a)
  # Draw overprinting bands. Repeating an antialiased edge in blue
  # under the cream leaves a graphite line across a light body.
  if q<1.:v.c.saveLayerAlpha(None,round(q*255))
  slab(self.crest,C,1.)
  slab(self.white,J,1.)
  slab(self.blue,DEEP,1.)
  if q<1.:v.end()
  self.trim(v)
 def trim(self,v):
  t=self.t
  x=self.x
  a=self.strength
  light=event(t,-.26,1.93)
  for j,(u,w) in enumerate(((83,254),(485,501),(1181,377),(1703,489))):
   mid=u-145*t+161*sin(t*(1+j*.38)+4.3*j)
   d=mid+.5*w*np.linspace(-1.,1.,71)
   z=.5*(1+np.cos(np.linspace(-pi,pi,71)))
   g=17.+(7.8+4*j)*z+7*np.sin(d*.01-2.4*t)
   y=np.interp(d,x,self.blue)+g
   v.path(pathxy(np.c_[np.r_[d,d[::-1]],np.r_[y,(y+(5.7+3*light)*z)[::-1]]],True),J,0,a*.64)
  if t>=.053:
   for j in range(7):
    at=.055+.019*j
    fade=event(t,at,.77+.14*sin(j*2.4))
    if fade<=.002:continue
    px=618+29*sin(j*5.)+(-1)**j*(132+49*j+(t-at)*(143+19*j))
    py=self.level_at(px,'blue')+34.+23*sin(4*j+3*t)+11*j
    v.bar(px,py,(39+23*sin(3*j))*fade,0,J,3.1,fade*.68)
