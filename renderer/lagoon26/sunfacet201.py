"""Locate the mirror sparkle on the rounded high edge of a single petal."""
from functools import wraps
import glassy201 as pins
import isle6_pin as two
from paper import Paper,WH,C,S,pi
from indicate import xy,turn
from relay import pool
import numpy as np
# start and end along the perimeter, inset toward the curved dome, energy, size
studies=[None,(15.41,11.68,.84,.36,.94),(17.26,9.48,.81,.5,.907),
 (14.52,13.52,.9,.64,1.),(17.04,7.47,.792,.571,.87)]
mode=1
def phase(f,tag,choice):
 m=studies[choice]
 path,light,core,row=pins.at(float(f),tag)
 a,b,inset,strength,gain=m
 # The brightest region slides as the wrist translates. Its height stays
 # bound to the base edge by the convex weights. Never in the gap.
 age=.574*S(f,6876.9,6895.5)+.426*S(f,6887.,6916.)
 u=a+(b-a)*age
 k=int(u)
 leaf=path[0,0,:,:2]
 edge=leaf[k]+(u-k)*(leaf[k+1]-leaf[k])
 center=leaf.mean(axis=0)
 z=center*(1.-inset)+inset*edge
 p=complex(*row[1:3])+row[3]*complex(*z)
 tangent=complex(*(leaf[k+1]-leaf[k-1]))
 alpha=light[0,k,1]
 return p, gain,strength,alpha,age
class Accent:
 def __init__(self,v):self.canvas=v
 def __getattr__(self,name):return getattr(self.canvas,name)
 def star(self,x,y,r,c,a=1,rot=0,thin=1):
  v=self.canvas;f=v.t*60.
  p,g,gloss,h,age=phase(f,pins.stock[pins.pick][0],mode)
  w=r/24.
  pool(v,*xy(p),42.,41.,0xffffb557,.28*gloss*w)
  pool(v,*xy(p),23.,23.,0xffffefa1,.44*gloss*w)
  v.star(*xy(p),r*g,c,a,rot-5.11+9.8*age,thin)
def install():
 paint=two.paint
 if getattr(paint,'_sunfacet201',False):return
 @wraps(paint)
 def frame(v,t):
  if pins.pick and mode and 114.6168<t<115.269:v=Accent(v)
  paint(v,t)
 frame._sunfacet201=True
 two.paint=frame
