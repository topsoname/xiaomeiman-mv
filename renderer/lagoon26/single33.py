"""Camera assembly. The ink in the engraved shoulder and the face of
the release belong to a single moving piece of metal all the way through.
No dissolve between two different deck heights.
"""
from paper import *
import math
import firstroll as roll,shutterpost as deck,softstop26 as track,sunprint as sun
import stopper33 as setup
from contextlib import contextmanager
from indicate import turn
chosen=[None]
active=[setup.pose]
tests=setup.tests
def use(d):chosen[0]=d
def isolate(v,w,h,t,key,f):
 v.sq(0.,0.,2.*w,2.*h,C,37.)
 with v.at():
  v.clip(-w,-h,2.*w,2.*h,37.)
  # Emerge from behind the barrel along the top edge. Keep the glazed
  # window seated and the two lamps unbroken even on a shallow board.
  # Separate the viewfinder glass from the shoulder, even when
  # the vertical opening is smaller than the width of its bevel.
  bare=max(0.,(h-91.)/99.5)
  z=bare*key.window+(1.-key.window)*S(t,1.888,2.282)
  d=h-190.5
  with v.at(w-324.,-d*51.5/99.5):
   with v.at(215.,-136.,z):
    v.sq(0.,0.,111.,66.,N,8.)
    v.sq(-1.,0.,88.,41.,C,2.)
    if f:
     with v.at(-215.,136.):
      v.clip(170.,-156.,88.,40.)
      v.poly([(166,-102),(193,-162),(216,-162),(188,-102)],L,0.,.79*f,True)
      v.poly([(200,-102),(227,-162),(234,-162),(206,-102)],L,0.,.79*f,True)
   v.sq(159.5-13.5*z,-136.-19.*z,13.*z,28.*z,N,3.)
  with v.at(324.-w,-d*50.5/99.5):
   k=S(t,1.864,2.253)
   v.dot(-255.,-135.,20.*k,R)
   v.dot(-196.,-134.,12.*k,N)
   v.dot(-261.,-140.,7.,C,.56*f)
   v.dot(-199.,-137.,3.,L,.77*f)
  v.sq(0.,40.,2.*w,249.,N)
  with v.at(324.-w,0.):
   for i in range(4):v.sq(-261.+i*15.,33.,6.,128.,C,2.,.58)
  v.line(-282.,169.,282.,169.,L,2.,f*.5)
 v.sq(0.,0.,2.*w,2.*h,N,37.,1.,13.)
def mask(v,m,level):
  points=[deck.xy(m.p(x,-66.,z))for x,z in ((-355.,381.),(355.,381.),(355.,level),(-355.,level))]
  v.clipshape(shape(*points,()))
def metal(v,t,m,parts):
 w,h,z0,z1,*rest=parts
 with v.at():
  # A projected edge masks the metal until it rises above the shoulder.
  mask(v,m,h+5.96-35.*S(t,2.305,2.416))
  f=m.room
  q=m.p(-223.,-1.,z0)
  up=m.p(-223.,-1.,z1)
  if z1+4.>=h:
   deck.cylinder(v,q,85.,20.,max(6.,m.pitch*85.),N,N,2.*f,6.)
   a=max(5.,m.pitch*66.)
   with v.at():
    # The red collar rises through its seat instead of being raised
    # from under the body with two coincident outlines.
    v.clip(-324.,-346.,221.,346.+q.imag-2.92+11.07*S(t,2.184,2.389))
    deck.cylinder(v,up,65.,max(4.,q.imag-up.imag+1.),a,mix(R,P,.18*f),R,1.8*f,7.)
   if f<=0.:return
   v.line(q.real-32.,q.imag+1.,q.real-32.,up.imag,C,2.,f)
   v.line(q.real+32.,q.imag+1.,q.real+32.,up.imag,C,2.,f)
   if f>.0:
    v.curve([(q.real-32.,q.imag+.36),
       (q.real-27.,q.imag+7.8,q.real+24.,q.imag+8.,q.real+32.,q.imag+.36)],C,2.7,f)
def wheels(v,t,m,parts):
 w,h,_,_,z0,a0,z1,a1=parts
 f=m.room
 with v.at():
  mask(v,m,h+5.96-35.*S(t,2.286,2.396))
  for x,width,z,a in [(-110.,75.,z0,a0),(239.,95.,z1,a1)]:
   q=m.p(x+(.882*(w-324.)if x>0 else .0),.0,z)
   b=q.imag;X=q.real;ax=lerp(4.,width*m.pitch,f)
   if z<h-3.:continue
   deck.cylinder(v,q,width,24.,ax,mix(N,U,.083*f),N,1.66*f)
   n=5 if x<0 else 6
   for j in range(n):
    mark=(-28.+j*14.)if x<0 else(-32.+j*13.)
    alpha=1. if x<0 else .67*f
    if not alpha:continue
    r=width*.5
    ang=math.asin(mark/r)+radians(a)
    px=X+r*sin(ang)
    v.line(px,b+5.+ax*.42,px,b+16.+ax*.42,C,2. if x<0 else 1.8,alpha)
def begin(preset):
 use(preset)
 original=deck.machine
 oldcase=roll.case
 stage=roll.stage
 def placement(t,design=0):
  d=chosen[0]
  if not d or design or not 2.065<t<2.184:return stage(t,design)
  z,y,a=sun.normal(t,design)
  yy=540.+147.*S(t,2.113,2.761)
  return z,yy,a
 def case(v,t,u):
  d=chosen[0]
  if not d or not 1.76<t<2.414:return oldcase(v,t,u)
  parts=active[0](t,d)
  isolate(v,*parts[:2],t,d,0.)
 def shot(v,t,u,z,r):
  d=chosen[0]
  if not d or t>=2.501:return original(v,t,u,z,r)
  m=deck.Projector(t)
  parts=active[0](t,d)
  deck.beams(v,t,m)
  if t>=2.287:
   deck.rear(v,t,m)
   deck.paint_front(v,m)
  else:
   with m.plane(v):isolate(v,*parts[:2],t,d,m.room)
  metal(v,t,m,parts)
  # Let the ears appear from behind the two dials, not through them.
  orig=deck.dials
  deck.dials=lambda v,m:None
  try:deck.lead(v,t,m)
  finally:deck.dials=orig
  wheels(v,t,m,parts)
  deck.details(v,t,m)
  with m.plane(v,y=-138.,z=-16.):roll.optic(v,t,u,z,r)
 roll.stage=placement
 roll.case=case
 deck.machine=shot
def install():begin(tests[7])
