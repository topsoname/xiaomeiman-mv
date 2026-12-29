"""Wait for the physical paper to clear its inscription.
This pass leaves the carriage, the images and the lens transport alone.
"""
from paper import S
import daystrip

def ink(n,f):
 # In the moving print's own coordinates, the inner paper edge is
 # 316 + 129.5 f. By 5489.52 there is room for the type ink as well as
 # the original growing flower. End exactly on the former last radius.
 return min(f,S(n,5489.52,5499.72))

class Margin:
 def __init__(self,v,n,t):
  self.v=v
  self.ink=ink(n,S(t,91.264,91.662))
 def __getattr__(self,k):
  return getattr(self.v,k)
 def latin(self,text,x,y,sz,c,style='mono',spacing=.1,a=1.,*args,**kw):
  if (x,y,sz)==(-330,381,33):a=self.ink
  return self.v.latin(text,x,y,sz,c,style,spacing,a,*args,**kw)
 def line(self,x,y,xx,yy,c,w=3,a=1.):
  if (x,y,xx,yy)==(-280,381,263,381):a=self.ink
  return self.v.line(x,y,xx,yy,c,w,a)
 def flower(self,x,y,r,*args,**kw):
  if (x,y)==(318,380):r=26.*self.ink
  return self.v.flower(x,y,r,*args,**kw)

def install():
 if getattr(daystrip,'_late49',False):return
 base=daystrip.release
 def release(v,t):
  n=t*60.
  if 5482.43<n<5499.72:
   v=Margin(v,n,t)
  return base(v,t)
 daystrip.release=release
 daystrip._late49=True
