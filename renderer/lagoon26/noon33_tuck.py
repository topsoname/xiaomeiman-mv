"""A yielding silk loop under the kitten's paw. V6 Fitting01, after stitch_cut.

The original rig owns the paw, press timing, thread, two other bows and the
exit. Pull the upper lip under the pad before the heavier fold settles. The
far loop only gets the small delayed turn carried through the knot.
"""
import stitch_palm as s
from paper import S, event, shape

def pressure(t):
 f=60.*t
 if not 7300.31<f<7379.20:return
 u=t-s.h.ZERO
 grip=s.mitten.PUSH(s.moment(u))
 pad=S(f,7300.31,7308.5)
 stop=event(f,7300.35,21.7)
 weight=event(f,7308.65,19.1)
 back=S(f,7379.20,7338.6)
 tuck=back*(pad*(.48+.20*grip)+.39*stop+.12*weight)
 hem=back*(pad*(.42+.26*grip)+.45*weight+.26*stop)
 return tuck,hem,pad*back

def contact(v,tone,k,sy,a,alpha):
 # Undo just the two local transforms. Keep the camera and any master crop.
 u=v.t-s.h.ZERO
 x,y,r,z=s.h.bows(s.moment(u))[-1]
 edge=s.arm(u).curve(s.mitten.OUTLINE)
 with v.at():
  v.c.scale(1./k,1./sy)
  v.c.rotate(-a)
  v.c.scale(1./z,1./z)
  v.c.rotate(-r)
  v.c.translate(-x+1.2,-y+3.8)
  v.path(edge,tone,12.,alpha)

def loop(self,v,force,q,g,cover):
 a=-self.lift*9.7+self.lean*5.3+4.*self.flux+13.*force
 k=1.+.053*self.lean+.056*force
 sy=1.-.168*force
 with v.at(0.,0.,k,a,sy):
  b=self.gap
  e=q+.14*cover
  # Keep both cubic joins tangent under load. The original free loop has a
  # small bend at p6. Restore its exact controls as pressure rejoins stock.
  x6,y6=91.-7.*e,-24.+2.*e
  x7,y7=88.+1.6*e,-7.+1.8*e
  x5,y5=x6-(x7-x6)*13./17.+(12./17.)*(1.-cover),y6-(y7-y6)*13./17.
  x9,y9=87.+8.85*g,33.-4.35*g
  x10,y10=79.+3.2*g,57.-4.25*g
  x8,y8=x9+(x9-x10)*.375,y9+(y9-y10)*.375
  p=shape((2.,-8.),
    (22.,-14.,45.,-38.+3.*q,74.-7.8*e,-44.-2.*b+2.2*e),
    (87.-8.8*e,-46.-3.*b+2.*e,x5,y5,x6,y6),
    (x7,y7,x8,y8,x9,y9),(x10,y10,46.-g,22.+.82*g,5.,13.),())
  v.path(p,self.dye)
  with v.at():
   v.clipshape(p)
   v.curve([(3.,4.),(39.,-14.+5.*q,64.,-4.+11.*q,91.,-37.-q),
     (86.,-16.+3.*q,63.,-10.+10.*q,29.,4.+1.5*q),(5.,8.),()],self.depth)
   v.curve([(90.,-44.),(76.,-50.,48.,-28.,31.,-19.),
     (57.,-28.,78.,-47.,90.,-32.),()],self.accent)
   v.curve([(6.,9.),(42.,11.+.82*g,68.,31.-4.25*g*.7,89.+2.*g+8.85*g,29.-4.35*g),
     (80.+5.*g,66.-4.25*g,24.,22.+3.*g,6.,9.)],self.depth)
   contact(v,self.depth,k,sy,a,.445*cover)
  v.path(p,self.line,3.45)
  v.curve([(9.,.0),(27.,-2.+1.4*q,41.+2.*g,3.+10.*q,56.+8.*q,8.+7.*q-g),
    (39.,4.+10.*q-.6*g,22.,7.+4.*q,9.,9.),()],self.line)

def install():
 if getattr(s.Pressed,'_noon33',False):return
 class Tuck(s.Pressed):
  _noon33=True
  def wing(self,v,d,force):
   if self.tone!=s.R or self.drawing!=2 or not (p:=pressure(v.t)):
    return super().wing(v,d,force)
   if d>0.:return loop(self,v,force,*p)
   f=60.*v.t
   roll=1.75*(1.9*event(f,7303.,22.22)-1.3*event(f,7314.5,16.12))
   if abs(roll)<1.e-9:return super().wing(v,d,force)
   with v.at(0.,0.,1.,roll):return super().wing(v,d,force)
  def core(self,v,force):
   if self.tone!=s.R or self.drawing!=2 or not (p:=pressure(v.t)):
    return super().core(v,force)
   q=p[0]
   with v.at(3.12*q,.75*q,1.+.144*q,-3.25*q,1.+.077*q):
    return super().core(v,force)
 s.Pressed=Tuck
