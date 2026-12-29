"""The enamel keeps its real outline. Light moves out from the little
stitch marks, across the top lobe, into both eyes, then onto the hair."""
from spangle36 import *
import spangle36 as lens
from functools import lru_cache
@lru_cache(2)
def template(sewn):
 if sewn:
  p=sk.Path(rim.PETALS);p.offset(-745.78,-232.71)
  tips=tuple(72.96*turn(d)for d in (-93.8,-21.5,46.65,122.3,190.88))
  return p,tips,34.06
 w=72.55
 petal=sk.Path()
 petal.addOval(sk.Rect.MakeXYWH(-w*.3475,-w*1.01,w*.695,w*1.06))
 op=sk.Path()
 for j in range(5):
  curve=sk.Path(petal)
  curve.transform(sk.Matrix.RotateDeg(j*72.))
  op=sk.Op(op,curve,sk.PathOp.kUnion_PathOp)
 return op,tuple(w*turn(j*72.-90.)for j in range(5)),.448*w
def cliplight(v,t,d):
 f=t*60.
 strength=S(f,7356.,7373.)
 if strength<.002:return
 amp=.71+.314*event(f,7355.,35.78)+.23*event(f,7395.,33.)
 strength*=amp
 pos,k,theta=rim.rise(t)
 lap=S(f,7397.64,7405.62)
 rays=sample(f)[1]
 # The light and the projected specular point are local to each convex
 # leaf of Thimble01. Press a narrow tapered stroke along it, never a ring.
 for phase,opacity in [(False,1.-lap),(True,lap)]:
  if opacity<.001:continue
  r=theta-(.0 if phase else 3.412)
  alpha=strength*opacity
  path,teeth,dia=template(phase)
  with v.at(*xy(pos),k,r):
   l=rays[-1,0]
   d2=complex(l[0],-l[1]);d2/=max(.001,abs(d2))
   u=rays[-1,2]
   H=complex(u[0],-u[1])*.754
   if d.line>.001:
    clip.edge(v,path,4.319*d2,0xffb5272b,d.line*alpha*.72)
    clip.edge(v,path,-3.16*d2,0xffffbb72,d.line*alpha*.663)
   with v.at():
    v.clipshape(path)
    for j,tip in enumerate(teeth):
     dx,dy,dz=rays[j,2]
     energy=S(dy,-.194,.88)
     s,tan=abs(tip),degrees(math.atan2(tip.imag,tip.real))
     with v.at(.0,.0,s,tan+90.):
      a=min(1.,d.limb*alpha)
      for side in (1.,-1.):
       with v.at(.0,.0,side,.0,1.):
        v.curve([(.051,-.215),(.12,-.23,.229,-.31,.258,-.429),
            (.216,-.262,.183,-.223,.161,-.164),()],0xffb5302a,a=.27*a*(.5-.5*side*dx))
      if energy<.015:continue
      skel=degrees(math.atan2(dx,1.04+.31*dy))
      with v.at(.19*dx,-.568-.242*dy,.922+.11*dy,skel):
       v.curve([(-.23,.05),(-.182,-.167,.117,-.229,.21,-.055),
          (.087,-.115,-.076,-.158,-.23,.05),()],0xffffa860,a=energy*a)
       v.curve([(-.176,-.021),(-.096,-.128,.011,-.116,.054,-.102),
          (.0,-.095,-.086,-.088,-.176,-.021),()],0xffffefb4,a=energy*a*.973)
   clip.bead(v,.0j,(dia,dia),d2,H,d.limb*alpha)
def needle(v,t,d):
 a=rim.breath(t,122.579,122.93,123.316)
 if a<=.0:return
 # It rests on the rim of a lobe. Only the pre-existing single star.
 direction=S(t,122.583,123.319)
 phi=-49.36-23.6*direction
 k=turn(phi)
 # Screen intersection of a ray with the actual ellipse of the upper lobe.
 x=sin(radians(phi+73.))
 y=cos(radians(phi+73.))
 a1=(x/.3475)**2+(y/.53)**2
 b=-2.*y*.48/.53**2;c=(.48/.53)**2-1.
 reach=(-b+sqrt(max(.0,b*b-4.*a1*c)))/(2.*a1)
 z=h.FLOWER+k*51.*reach
 h1=d.star
 v.star(*xy(z),27.5*a*h1,0xfff16d39,.97,5.*a,1.17)
 v.star(*xy(z),20.21*a*h1,0xfffffff7,1.,5.*a,1.17)
def install():
 if getattr(rim,'_bodkin36',False):return
 lens.install();rim._bodkin36=True
 flat=spool.flower;sewn=rim.pin;bright=rim.glint
 def stem(v,t):
  flat(v,t)
  if lens.design and 7355.9<t*60.<7397.65:cliplight(v,t,lens.design)
 def stone(v,t):
  sewn(v,t)
  if lens.design and 123.294<t<124.119:cliplight(v,t,lens.design)
 def spark(v,t):
  if lens.design is None or lens.design.star<.0:return bright(v,t)
  needle(v,t,lens.design)
 spool.flower=stem;rim.pin=stone;rim.glint=spark
