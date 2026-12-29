"""Bend left whiskers from their roots. Rotate the spread progressively;
keep a readable gap at the top of the wrist while the cheek turns."""
from functools import cached_property
from dataclasses import dataclass,fields
from math import sin,cos,radians
from shutterpost import peep as p
from arc37 import S,e
dawn=p.dawn
def wiggle(f,i,d):
 if d.follow>0.:
  from arc37 import curve
  theta=curve(f-.21*(1-i)+d.rise,[(177.75,.0,.0),(184.,5.,1.11),
    (189.82,13.1,1.7),(194.,18.83,.628),(201.58,20.19,-.1),
    (211.,12.1,-1.17),(222.17,2.72,-.22),(232.,1.8,-.15),(241.,-2.57,.11),(244.34,.0,.0)])
  breath=e(f,185.,197.1,218.63)
  correction=(2.27*e(f,186.,193.,197.7),
        -5.24*e(f,183.4,195.58,200.7),1.86*e(f,183.4,189.,195.2)+1.94*e(f,198.,202.54,207.))[i]
  release=(-3.16,2.61,3.127)[i]*e(f,232.3,239.67,244.43)
  return (theta*d.fan/20.+d.spread*(i-1)*breath
      + d.tipfall*e(f,230.33,237.48+.14*i,244.56) +d.q*(correction+release))
 lift=S(f,180.97-.38*i+d.rise,189.41-.393*i+d.rise)*(1.-S(f,192.7+.33*i+d.rise,201.94))
 back=e(f,232.13,237.47+.43*i,244.94)
 return ((d.fan+i*d.spread)*lift + d.tipfall*back)
def curl(f,i,g,b,c,d):
 k=radians(wiggle(f,i,d))
 r=complex(cos(k),sin(k))
 u=complex(cos(k*.88),sin(k*.88))
 bow=e(f,180.,195.3,216.)+e(f,231.,238.,244.7)
 t=1.-d.tighten*bow
 # Foreshorten the fine tips slightly on the inside of the turn.
 return g,g+(b-g)*u*(.27+.73*t)-1j*d.crown*bow,g+(c-g)*r*t
class Head(p.Head):
 def whiskers(self):
  for i,(a,b,c,w)in enumerate(super().whiskers()):
   if i<3:
    a,b,c=curl(self.frame,i,a,b,c,self.style)
   yield a,b,c,w
@dataclass(frozen=True)
class Live(p.Bust):
 frame:float=.0
 style:object=None
 @cached_property
 def head(self):
  h=Head(self.pose)
  h.frame=self.frame;h.style=self.style
  return h
def reaction(u):
 import snaparc37 as paw
 d=paw.chosen
 b=dawn(u)
 f=(u+paw.roll.roll.ZERO)*60.
 if d is None or d.fan==0. or f<=177. or (d.follow<=.0 and 202.<=f<=232.) or f>=245.:return b
 return Live(*(getattr(b,k.name)for k in fields(p.Bust)),f,d)
def ink(cmds,k):
 # Trim a pair of corners and rejoin with a tangent fillet.
 if k<=.0:return p.shape(*cmds)
 ops=[cmds[0]]
 for step,(x,a,b,c,u,v)in enumerate(cmds[1:-1]):
  if step in (0,5):
   cx,cy=cmds[step+2][:2]
   p0=complex(u,v);l=complex(b,c)-p0;r=complex(cx,cy)-p0
   dist=(7.32 if step==0 else 4.65)*k
   m=p0+l*min(.812,dist/max(.01,abs(l)))
   n=p0+r*min(.812,dist/max(.01,abs(r)))
   ops.extend(((x,a,b,c,m.real,m.imag),(u,v,n.real,n.imag)))
  else:ops.append((x,a,b,c,u,v))
 return p.shape(*ops,())
