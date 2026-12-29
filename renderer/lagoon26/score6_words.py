"""Keep the same lettering, entrances, colour and stage fade. Limit motion once read."""
from paper import *
import melody

class Proof:
 def __init__(self,v,m,i):
  self.v=v;self.m=m;self.i=i
 def char(self,ch,x,y,size,c,style='m900',a=1.,r=0.,*args,**kwargs):
  t=self.m.t;i=self.i
  k=S(t,101.365,101.61)*(1.-S(t,103.651,104.396))
  if a<.001 or k<.00001:return self.v.char(ch,x,y,size,c,style,a,r,*args,**kwargs)
  width=melody.SIZES[i]
  zoom=size/width
  roll=(.426 if i==1 else .573)*r
  # Let adjacent glyphs sit on the same phrase. A gentle wave and the
  # vertical accents of the last two words keep the print from sitting flat.
  base=melody.UPPER[i]
  target=(317.,280.,276.,279.,272.,298.,327.)[i]
  up=target+.536*(y-base-61.*(1.-zoom))+36.*(1.-zoom)
  z=lerp(size,(.453+.547*zoom)*width*(1.075,1.,1.048,1.051,1.109,1.017,1.004)[i],k)
  u=x+k*(-4.,-12.,-12.,-7.,-4.,1.,13.)[i]
  y=lerp(y,up,k)
  a1=lerp(r,roll,k)
  if i==1:
   # The thin horizontal stroke was almost lost on a phone. Use a
   # small amount of the same ink to keep the original Song terminals.
   sx=1.-.049*k;sy=1.-.257*k
   self.v.char(ch,u,y,z,c,style,a*k*.959,a1,5.59,sx,sy)
   return self.v.char(ch,u,y,z,c,style,a,a1,.0,sx,sy)
  self.v.char(ch,u,y,z,c,style,a,a1)
