"""The eye that almost disappears behind the bob in the interlude.
Keep the pupils round behind the gate and the upper fan attached at full close."""
from paper import *
from acting_ink import oval
from acting_eyes import light,cubic,SQUEEZE,MODELS,GLINT,gaze
INK=0xff142546
WHITE=0xfffff7e9
def pp(q,f):return complex(*cubic(q,f))
def xy(z):return z.real,z.imag
def draw(c,t,side,eye,closed,cleared):
 cleared()
 v=Paper(c,t)
 far=side==1
 model=MODELS[('print',side)]
 squeeze=SQUEEZE['print'](t-.018*side)
 a=squeeze*.591+(1.-squeeze*.591)*closed
 b=squeeze*.82+(1.-squeeze*.82)*closed**1.125
 end=eye.closed
 top=tuple(lerp(l,r,a) for l,r in zip(eye.opened,end))
 low=tuple(lerp(l,r,b) for l,r in zip(model.lower,end))
 # As the cheek lifts, both edges hide the bottom of the pupil.
 # At the tightest part of the blink it is wholly behind the lash.
 shut=S(a,.406,.916)
 if a<.916:
  low=tuple(lerp(l,r,shut) for l,r in zip(low,top))
  roof=tuple(x-1.12*(1.-shut) if i%2 else x for i,x in enumerate(top))
  cut=shape(roof[:2],roof[2:],low[6:],(*low[4:6],*low[2:4],*low[:2]),())
  with v.at():
   v.clipshape(cut)
   x,y,rx,ry,theta=model.pupil
   dx,dy=gaze('print',t,max(rx,.49*ry)/36.)
   dy-=closed*ry*.061
   hi=GLINT['print'](t)
   k=1.+.047*hi
   oval(c,x+dx,y+dy,k*rx,k*ry,theta,INK)
   fade=1.-S(a,.53,.813)
   for j,(sx,sy,rw,rh,rot) in enumerate(model.spots):
    if fade<.008:continue
    z=complex(sx+.91*dx,sy+.94*dy)
    oval(c,*xy(z),rw*fade*k,rh*fade*k,rot,WHITE)
    if j==0:light(c,*xy(z),k*fade*hi*rh*1.926,17.3)
  m=(2.3 if far else 3.81)*(1.-S(a,.462,.817))
  if m>.02:
   q=pp(low,.027)
   w=pp(low,.381)
   d=pp(low,.645)
   e=pp(low,.998)
   v.curve([xy(q-1.67-1.67j),(*xy(w-1j*m*.61),*xy(d-1j*m*.63),*xy(e+2.)),
    (*xy(d+1j*m*.592),*xy(w+1j*m*.674),*xy(q-1.67-1.67j)),()],INK)

 # Dark ribbon with an outer lip and a single clean taper.
 factor=1.-(.235 if far else .297)*a
 w=(6.71 if far else 13.06)*factor
 sign=-1. if far else 1.
 def blade(f,amount):
  z=pp(top,f)
  d=pp(top,f+.00025)-pp(top,f-.00025)
  normal=-1j*sign*d/abs(d)
  b=(max(0.,sin(pi*f))**.768)*(1.191-.448*f)
  return z+normal*b*w*amount
 over=shape(top[:2],top[2:])
 for j in range(29,-1,-1):
  over.lineTo(*xy(blade(j/30.,1.)))
 over.close()
 v.path(over,INK)
 if far:
  fringe=((.142,9.7,-6.),(.259,8.7,-11.))
 else:
  fringe=((.161,-18.,-6.),(.282,-13.1,-13.5),(.424,-4.4,-15.7))
 for j,(f,dx,dy) in enumerate(fringe):
  p=blade(f-.071,.64);q=blade(f+.084,.68);r=blade(f,.827)
  tip=r+complex(dx,dy)*(1.-.33*a)*(1.-.339*a*j)*complex(cos(a*.419*sign),sin(a*.419*sign))
  if not far and j==2:tip=lerp(tip,r,S(a,.375,.996))
  mid=r+.417*(tip-r)+2.4j
  v.curve([xy(p),(*xy(mid),*xy(tip)),(*xy(lerp(tip,r,.825)+.31j),*xy(q)),()],INK)
 if not far:
  # The inner fan follows the lid down, keeping each root under its margin.
  f=1.-S(a,.128,.638)
  if f>.001:
   for j,(u,z) in enumerate(((.877,9.-2.5j),(.795,15.-14.j),(.716,17.-25.j))):
    pin=blade(u,.44)
    tip=xy(pp(top,1.)+f*z)
    edge=blade(u-.021-.073*f,.644)
    contact=blade(u+.082*f,.6)
    mid=lerp(pin,complex(*tip),.41)
    v.curve([xy(edge),(*xy(mid-2.1j*f),*tip),(*xy(mid+1.36j*f),*xy(contact)),()],INK,0,f)
 # Restore thin strands and one crease just above each open lid.
 if not far:
  v.curve([(902.,320.),(927.,314.,971.,327.,989.,355.),
    (965.,328.,924.,316.1,902.,320.)],INK)
  v.curve([(962.,345.),(978.,336.,990.,319.,1005.,297.),
    (993.,324.,984.,339.,962.,345.)],INK)
 else:
  v.curve([(1027.,410.),(1037.,399.,1049.,396.,1053.,412.),
     (1053.,396.,1037.,395.,1027.,410.)],INK)
  v.curve([(1026.,449.),(1047.,418.,1054.,418.,1069.,401.),
      (1047.,431.,1030.,450.,1026.,449.)],INK)
