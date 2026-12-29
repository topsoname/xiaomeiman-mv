"""Let the two dormant signal lenses unfold with their case.

Install after noon11_glass. All clock, live red disk, cable and sun animation
is still the pre-existing one. When fully open the original housing draws.
"""
import paper as p
import lantern as l

def parts(k):
 # Share exactly 414*k units of available height. The lens nearer the red
 # light leads slightly. Centres follow the growing circles with clear rims.
 f=k+.32*k*(1.-k)
 g=2.*k-f
 y2=414.*k+102.*(1.-g)
 y1=y2-102.*f-105.*g
 def part(y,z):
  opacity=p.S(z,.208,.53)
  hinge=p.S(z,.487,.92)*p.S(414.*k,y-56.,y+16.)
  return y,z,opacity,hinge
 return part(y1,f),part(y2,g)

def draw(v,k):
 d=207.*k
 span=258.+2.*d
 v.sq(.0,d,259.,span,p.N,72.)
 pos=parts(k)
 with v.at():
  v.clip(-113.,-114.,226.,span-31.,60.)
  for y,z,a,f in reversed(pos):
   if a>.0001:
    with v.at(.0,y,z):l.blend(v,a,l.dark,.0)
 for side in (-1.,1.):
  stations=[(.0,p.S(2.*d,-56.,16.))]+[(y,f) for y,z,a,f in pos]
  for y,growth in stations:
   if growth>0.:v.sq(side*(127.+6.*growth),y,12.,72.*growth,p.N,4.)
  for a in(1.,-1.):
   v.dot(91.*side,d+(d+89.)*a,5.4,p.C)
   v.dot(91.*side,d+(d+89.)*a,2.4,p.N)
 v.sq(.0,d,241.,span-18.,p.C,63.,1.,4.92)
 v.dot(.0,.0,98.,p.N)
 v.dot(.0,.0,93.,p.mix(p.R,p.N,.28))
 l.visor(v,-12.)

def install():
 prior=l.case
 if getattr(prior,'_conch27',False):return
 def housing(v,k):
  if k>=1. or not 23.4<v.t<26.65:return prior(v,k)
  return draw(v,k)
 housing._conch27=True
 l.case=housing
