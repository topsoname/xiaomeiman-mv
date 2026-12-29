"""The two loops share a fold. The heavy side settles behind the knot."""
from paper import *
from indicate import xy,turn
from dataclasses import dataclass
@dataclass(frozen=True)
class Silk:
 tone:int=R
 lean:float=.0
 lift:float=.15
 flux:float=.0
 gap:float=1.
 drawing:int=2
 @property
 def dye(self):
  return 0xff334c7f if self.tone==N else self.tone
 @property
 def depth(self):
  return mix(self.tone,0xff290925,.344) if self.tone!=N else D
 @property
 def accent(self):
  return mix(self.tone,C,.37) if self.tone!=N else 0xff6984b2
 @property
 def line(self):
  return N if self.tone!=N else D
 def wing(self,v,d,force):
  # Stretch the loop along the bisector. Compress when sewn under the paw.
  h=self.lift
  a=(-h*9.7+self.lean*5.3*d+4.*self.flux+6.5*force*(1.+d))
  k=1.+.053*self.lean*d+.056*force
  with v.at(.0,.0,k*d,d*a,1.-.084*force*(1.+d)):
   b=self.gap
   p=shape((2.,-8.),(22.,-14.,45.,-38.,74.,-44.-2.*b),
       (87.,-46.-3.*b,94.,-37.,91.,-24.),
       (88.,-7.,90.,24.,87.,33.),
       (79.,57.,46.,22.,5.,13.),())
   v.path(p,self.dye)
   if self.drawing:
    with v.at():
     v.clipshape(p)
     v.curve([(3.,4.),(39.,-14.,64.,-4.,91.,-37.),
        (86.,-16.,63.,-10.,29.,4.),(5.,8.),()], self.depth)
     v.curve([(90.,-44.),(76.,-50.,48.,-28.,31.,-19.),
        (57.,-28.,78.,-47.,90.,-32.),()], self.accent)
     v.curve([(6.,9.),(42.,11.,68.,31.,89.,29.),
        (80.,66.,24.,22.,6.,9.)],self.depth)
   if self.drawing>1:
    v.path(p,self.line,3.45)
   if self.drawing>2:
    v.curve([(10.,2.),(20.,-5.,34.,-4.,57.,6.),
          (44.,4.,27.,4.,11.,10.),()],self.line)
   elif self.drawing:
    v.curve([(9.,.0),(27.,-2.,41.,3.,56.,8.),
      (39.,4.,22.,7.,9.,9.),()],self.line if self.drawing>1 else self.depth)
   else:
    v.curve([(11.,-2.),(31.,-9.,44.,-6.,59.,-2.),
          (39.,-3.,27.,5.,11.,7.),()],self.depth)
 def core(self,v,force):
  # Upper and lower edges gather at different angles.
  with v.at(.0,.0,1.+.069*force,-3.*self.lean+5.*force,1.-.212*force):
   p=shape((-18.,-12.),(-17.,-21.,-3.,-22.,8.,-19.),
     (16.,-18.,20.,-14.,18.,-8.),(16.,1.,19.,9.,15.,15.),
     (11.,20.,-3.,22.,-13.,18.),(-20.,15.,-16.,9.,-18.,-12.),())
   v.path(p,self.dye)
   with v.at():
    v.clipshape(p)
    if self.drawing:
     v.curve([(-22.,-9.),(-15.,17.,7.,22.,18.,3.),(19.,21.),(-23.,23.),()],self.depth)
     v.curve([(-9.,-19.),(-12.,-13.,-9.,-4.,-8.,.0),(-15.,-8.,-15.,-16.,-13.,-19.),()],self.accent)
   v.path(p,self.line if self.drawing>1 else self.depth,3.41)
 def both(self,v,press=.0):
  for d in (-1.,1.):self.wing(v,d,press)
  self.core(v,press)
