"""Curve the edge of the index nail and let the pad settle. Keep fingertips
in the second shot's palette without changing the shutter's timing."""
from math import atan2,degrees
from paper import S, WH, sk
import sunhands as grip, daybox, dayfinger as finger

def amount(t):
 return S(t,12.331,13.678)*(1.-S(t,15.032,15.385))

def pose(q):
 gap=q.drop-getattr(q,'pad',q.drop)
 rest=S(q.finger,.786,.965)*(1.-S(gap,.14,6.69))
 stress=rest*S(q.drop,.0,4.81)
 return rest,stress

def pad(v,q,f,a):
 rest,stress=pose(q)
 _,_,j,k=f.screen(q)
 ray=grip.unit(k-j)
 # Foreshorten the crescent and follow the roll of the last joint.
 slant=degrees(atan2(ray.imag,ray.real))
 scale=abs(k-j)/float(finger.DIST[2])
 z=scale**.48
 with v.at(k.real,k.imag,z,slant,.871*z+.092*rest):
  v.curve([(-12.02,-.46),(-10.5,-5.05,-2.78,-7.94,4.93,-2.63),
           (-1.87,-5.56,-7.14,-4.85,-12.02,-.46),()],0xff995d50,0.,a*.606)
  v.curve([(-10.,-.63),(-8.1,-5.33,-.53,-6.51,4.88,-1.55),
           (6.12,.78,1.67,3.69,-3.92,3.06),(-7.37,2.8,-10.36,.84,-10.,-.63),()],0xfff5c8ad,0.,a*(.589-.116*stress))
  v.oval(-3.02,-2.25,6.02+.73*stress,1.74,WH,a*(.552+.256*stress))
 if rest>.001:
  under=sk.Path(grip.index(f,q))
  under.offset(.0,-2.04)
  with v.at():
   v.clipshape(under)
   v.oval(k.real-3.92,k.imag+6.64,20.8,2.37,0xffdf825b,a*rest*(.196+.193*stress))
 with v.at(j.real,j.imag,z,slant):
  v.curve([(-5.7,-4.53),(-4.36,-2.54,-2.16,-2.82,.81,-5.32),
           (-1.36,-2.04,-4.58,-1.14,-5.7,-4.53),()],0xffbd745a,0.,a*(.296+.114*stress))

def shade(v,q,a):
 # A narrow ellipse fits inside the top of the shutter. Its contact
 # edge tightens to the index as the little gap closes.
 rest,stress=pose(q)
 if rest<.001:return
 m=daybox.Plate(q.box,409.)
 y=finger.CAP+q.drop
 center=m(538.4,y+1.37)
 axis=m(548.4,y+1.37)-center
 u=abs(axis)*.1
 with v.at(center.real,center.imag,u,degrees(atan2(axis.imag,axis.real))):
  v.oval(-1.4,.0,32.8-6.14*rest,2.237,0xff802723,a*rest*(.079+.065*stress))
  if rest>.02:v.oval(-1.,-.16,21.+4.*stress,1.85,0xff772521,a*rest*(.063+.101*stress))

def oval_contact(path,q,p):
 # All positions here are measured in the moving shutter plane.
 # Keep the old first and second joints. Roll the soft tip outward
 # while the two lower curves spread along the cap as it moves down.
 data=list(path)
 if len(data)<11 or any(data[i][0]!=sk.Path.kCubic_Verb for i in (7,8,9)):return path
 m=grip.Plate(q.box,409.)
 x=538.24;y=finger.CAP+q.drop-.137
 origin=m(x,y)
 axis=(m(x+10.,y)-origin)*.1
 shift={7:(7.61-17.4j,10.56-11.97j,9.711-7.32j),
        8:(8.91-2.37j,7.18-.154j,3.84-.154j),
        9:(.211-.154j,-11.84-.428j,-19.23-1.143j)}
 out=sk.Path()
 for i,(verb,pts) in enumerate(data):
  tail=[complex(a.x(),a.y()) for a in pts[(0 if verb==sk.Path.kMove_Verb else 1):]]
  if i in shift:
   tail=[a+p*(origin+axis*b-a) for a,b in zip(tail,shift[i])]
  coords=[part for z in tail for part in (z.real,z.imag)]
  if verb==sk.Path.kMove_Verb:out.moveTo(*coords)
  elif verb==sk.Path.kLine_Verb:out.lineTo(*coords)
  elif verb==sk.Path.kQuad_Verb:out.quadTo(*coords)
  elif verb==sk.Path.kCubic_Verb:out.cubicTo(*coords)
  elif verb==sk.Path.kClose_Verb:out.close()
  else:return path
 return out

def install():
 detail0=grip.detail
 if getattr(detail0,'_noon14',False):return
 plate0=daybox.camera
 index0=grip.index
 class Arm(grip.Arm):
  def show(self,v,sheets=()):
   if self.f is None or not 14.392<v.t<15.385:return super().show(v,sheets)
   self.f._press14=amount(v.t)*S(self.q.drop,.0,4.883)
   try:return super().show(v,sheets)
   finally:del self.f._press14
 def index(f,q,*args,**kwargs):
  shape=index0(f,q,*args,**kwargs)
  p=getattr(f,'_press14',.0)
  return oval_contact(shape,q,p) if p>.0001 else shape
 def detail(v,m,q,j,f):
  detail0(v,m,q,j,f)
  if not j and 12.331<v.t<15.385:
   a=amount(v.t)
   if a>.002:pad(v,q,f,a)
 def camera(v,q):
  result=plate0(v,q)
  if 12.331<v.t<15.385:
   a=amount(v.t)
   if a>.002:shade(v,q,a)
  return result
 detail._noon14=True
 grip.detail=detail
 grip.Arm=Arm
 grip.index=index
 daybox.camera=camera
