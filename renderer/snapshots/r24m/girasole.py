"""Moving construction of the heroine. All measurements in the local head frame.
The eyes stay on the sphere. Lids, the cheek and jaw use the same drawing
from the first portrait to the small image in the camera lens.
"""
from turnaround import *
import curlbank
from bobwind import back,around,lightcomb
from acting_curves import MOUTH,gaze
from motion_eyes import _blink
def strand(v,p,c=P):v.curve(p+[()],c)
def glint(v,t,x,y,w,h,iris,dx,dy,closed,slope,sign):
 """Ink the upper eyelid around a stationary pupil, rolling into the smile."""
 if w<.083:return
 a=1.-closed
 with v.at(x,y,w*sign,slope,h):
  # Eyebrow follows a different arc, avoiding the lashes as the cheek lifts.
  with v.at(-1,-2.1*closed,1,4*closed,1):
   strand(v,[(-30,-23),(-18,-41,9,-42,25,-26),(12,-37,-15,-37,-30,-23)])
  v.curve([(-22,-22+5*closed),(-10,-31+8*closed,11,-28+5*closed,19,-19+4*closed)],P,1.18)
  # The lower lid rises a little. Both contours meet on an upward arc.
  rim=8.+2.*closed
  upper=-10.-a*9.
  u=[(-24,rim),(-17,upper,8,upper-8.,25,2.+8.*closed)]
  b=[(-24,rim),(-14,upper+47.*a,15,upper+36.*a,25,2.+8.*closed)]
  if a>.014:
   win=shape(*u,(*b[1][2:4],*b[1][:2],*b[0]),())
   v.path(win,G)
   with v.at():
    v.clipshape(win)
    with v.at(dx,dy,iris,5.,1):
     v.oval(0,1,33,40,P)
     v.oval(1,3,17,30,SOLES)
     v.oval(-4.7,-7.8,8.3,10.1,G)
     v.oval(4.1,11.1,13.3,7.6,B)
     v.dot(8.7,3.,2.12,G)
     v.dot(-11.,4.2,1.32,B)
   strand(v,[(-18,14-9*closed),(-4,20-18*closed,16,13-16*closed,25,3+6*closed),
              (14,14-16*closed,-10,21-18*closed,-18,14-9*closed)])
  # Broad outside corner and fine inside corner of the painted eyelash.
  strand(v,[(-33,9),(-25,7,-24,-18+10*closed,-5,-21+11*closed),
        (8,-23+12*closed,20,-14+12*closed,25,3+7*closed),
        (12,-18+9*closed,-11,-20+13*closed,-20,9),
        (-22,14,-27,16,-31,15),(-25,12)])
  for j in range(3):
   with v.at(-24+3.6*j,4.2-j*7.1+closed*(1.65+3.05*j),1.,9.*j,1):
    strand(v,[(3,-2),(-2,0,-6,-1,-10,-6),(-8,1,-2,3,3,3)])
def laugh(v,t,x,y,w,a):
 # Top teeth track the cheek. The lower curve follows a separate acting cue.
 if w<.01:return
 amount=MOUTH['turning'](179.52+t)
 lift=.13+.87*amount
 with v.at(x,y-6.8+7*amount,w,-1.-.051*a,lift):
  path=shape((-27,-13),(-22,-19,12,-18,27,-14),
             (27,-2,22,18,9,20),(-5,23,-22,3,-27,-13),())
  v.path(path,P)
  with v.at():
   v.clipshape(path)
   strand(v,[(-25,-13),(-11,-17,17,-17,24,-14),(15,-11,7,-11,-5,-11),
             (-18,-10,-22,-7,-25,-13)],G)
   strand(v,[(-24,6),(-14,-8,16,-14,24,-2),(24,31,0,30,0,23)],E)
  v.path(path,P,2.4)

def part(p,q,r,s,start,end):
 # Express the same cheek in four spans. The four join points gradually
 # become a nose, a philtrum, a lip and a chin as she turns to the side.
 p,q,r,s=map(complex,(p,q,r,s))
 at=lambda u:p*(1-u)**3+3*q*(1-u)**2*u+3*r*u*u*(1-u)+s*u**3
 speed=lambda u:(end-start)*((q-p)*(1-u)**2+2*(r-q)*u*(1-u)+(s-r)*u**2)
 a,b=at(start),at(end)
 return tuple(m for k in [a+speed(start),b-speed(end),b] for m in (k.real,k.imag))
def features_round(v,a,t,hair):
 """The visible cheek arrives at the horizon before the nose. Hide the
 mouth behind the cheek as the eyes disappear, before the back view."""
 side=1 if a>=0 else -1
 b=abs(a)
 def q(*xs):return function(xs)(b)
 # Brow, eyes, nose, jaw and ear on successive depth planes.
 ex=q(-43,-25,11,55,97,117,125,114)
 ey=q(20,20,14,9,4,2,0,-1)
 fx=q(43,59,84,116,135,150,154,154)
 fy=q(20,20,13,7,2,2,0,0)
 ear=q(-95,-84,-66,-46,-15,28,65,88)
 top=q(-80,-74,-54,-28,5,39,71,84)
 cheek=q(95,100,107,117,121,120,109,98)
 mouth=q(0,28,60,83,105,111,106,96)
 my=q(83,81,77,70,65,60,57,50)
 chin=q(0,25,55,84,100,104,95,88)
 cy=q(134,134,130,122,112,103,94,83)
 nose=q(0,34,72,108,136,134,124,107)
 ny=q(46,43,39,32,26,24,18,17)
 lift=S(b,46,79)
 bridge=lerp(cheek,nose-14,lift)
 lip=lerp(cheek,nose-10,lift)
 jaw=q(76,88,95,98,116,117,108,99)
 near=q(-84,-71,-51,-22,19,57,77,91)
 with v.at(0,0,side,0,1):
  # A single smooth jaw in front, then the changing contour of the near profile.
  p0=cheek+(ny+1)*1j
  p1=cheek-11.+(100.-16*S(b,0,51))*1j
  p2=chin+28+(cy-8)*1j
  p3=chin+7+(cy-2)*1j
  def arc(i,j,*along):
   return tuple(lerp(x,y,lift) for x,y in zip(part(p0,p1,p2,p3,i,j),along))
  skull=S(b,84,114)
  temple=lerp(min(bridge-22,top+48),23.,skull)
  # At zero yaw the three arcs on one side meet their reflected
  # counterparts. Split the long ear-to-crown arc before leaving front.
  front=1.-S(b,0,31.)
  def meet(turned,straight):
   return tuple(lerp(x,y,front) for x,y in zip(turned,straight))
  def upper(i,j):
   return part(ear+48j,ear-13-29j,lerp(top,-28.,skull)-104j,temple-114j,i,j)
  root=(ear,48.-front)
  silhouette=shape(root,
    meet(upper(0,.04),(-95,44,-95,43,-95,40)),
    meet(upper(.04,.563),(-96,32,-98,-30,-92,-51)),
    meet(upper(.563,1.),(-77,-74,-50,-117,0,-114)),
    meet((lerp(min(top+75,bridge-14),39,skull),-117,bridge-18,-74,bridge-3-13*skull,-51),(50,-117,77,-74,92,-51)),
    (bridge+3,-30,bridge+1,ny-14,bridge+5*lift,ny-6),
    (bridge+7*lift,ny-3,lerp(cheek,nose+1,lift),ny-2,lerp(cheek,nose,lift),ny+1),
    arc(0,.17,nose-2,ny+6,lip+2,ny+10,lip,my-15),
    arc(.17,.29,lip-1,my-10,lip+4,my-12,lip+2,my-7),
    arc(.29,.49,lip,my,lip+1,my+5,lip-4,my+11),
    arc(.49,1.,jaw+2,my+21,chin+19,cy-7,chin+7,cy-2),
    (chin+3,cy,chin-3,cy,chin-7,cy-2),
    (chin-28,cy-8,near,100-22*lift,*root),())
  v.path(silhouette,B)
  v.path(silhouette,P,3.14)
  with v.at():
   v.clipshape(silhouette)
   with v.at(nose-2*S(b,38,63),ny,side*(1.-S(b,52,63)),-13*side,1.):
    strand(v,[(-4,-6),(-5,-2,-2,0,0,1),(1,-3,-2,-6,-4,-6)])
    strand(v,[(0,5),(2,8,1,10,0,11),(-1,8,-1,7,0,5)])
   for j,(x,y,h,w,r) in enumerate([(ex,ey,.934,q(1.,1.04,1.02,.94,.702,.408,.04,.0),q(.926,.934,.857,.78,.71,.61,.3,.1)),
                          (fx,fy,.934-.19*S(b,22,68),q(1.,.91,.622,.0,.0,.0,.0,.0)*S(b,56,44),.926)]):
    d=1-2*j
    close=_blink('turning',t+179.52-.0044*d*side)
    gx,gy=gaze('turning',t+179.52,.72)
    nearflow=side*gx+q(.0,.0,2.,4.,6.,8.,9.,9.)
    glint(v,t,x,y,w,h,r,d*nearflow,gy,close,-4*d,d)
    if w>.1:
     with v.at(x-3*d,y+29.7-close*3,min(1.,w)*side,0,1):
      for k in (-1,0,1):v.line(9*k-3,5,9*k+3.8,-4,E,2.54)
   ww=q(.978,.977,.863,.573,.451,.272,0.,0.)
   sideview=S(b,65,94)
   girl=1.-.29*sideview
   # The smile is asymmetric. It keeps its corners even at the front.
   with v.at(0,my,side,0,girl):
    laugh(v,t,side*min(mouth,lip-8.-30*ww),0,ww*(1.-S(b,92.,115.)),a)
  if not hair:
   v.oval(ear-3,49,48,54,B)
   v.oval(ear-3,49,48,54,P,1.,3.)
 if hair:
  curlbank.ear(v,t,a,True);curlbank.ear(v,t,a,False)
  curlbank.fringe(v,t,a)
 return ear
def draw(v,s,a,hair=True):
 b=abs(a)
 if hair:back(v,a,s.t)
 if b<129:features_round(v,a,s.t,hair)
 if hair:
  around(v,s.t,a)
  lightcomb(v,s.t,a)
  clip(v,s.t,a)

# Carry the same pin around the skull. It is foreshortened obliquely
# before the farther petals slip under the hair.
CLASP=K(-75,-114,-55,-120,-37,-117,-21,-109,-8,-101,0,-98,22,-91,43,-79,64,-55,90,-16,112,28,129,63,146,85,165,87)
SLOPE=K(-68,-67,-47,-62,-30,-52,-15,-45,7,-35,24,-24,45,-14,76,7,110,33,129,51,156,71)
def clip(v,t,a):
 uv=sat((a+74.)/51.)*sat((166.-a)/70.)
 if uv<=.002:return
 import sorrel as pin
 f=pin.Model(lift=.178,shade=.95,shadow=0.)
 x=CLASP(a)+6.*S(a,11.,-34.)-3.64*S(a,62.,96.)
 y=-56.-7.*S(a,24.,-33.)+3.*sin(radians(a))**2
 y-=6.*S(a,10.,50.)*S(a,136.,104.)
 y-=4.8*S(a,-11.,-33.)+4.7*S(a,70.,112.)
 x+=1.91*S(a,21.,-32.)-5.5*S(a,50.,100.)*S(a,142.,116.)
 bank=92.+9*sin(radians(a+8))
 roll=-7.+1.66*sin(t*4.9)+6.*sin(radians(a-29))
 axes=(bank,SLOPE(a)*.897*1.013,roll)
 with v.at(x,y,1.,-5.):
  if uv<.9999:
   end=(uv-.50)*46.
   sign=1 if a<0 else -1
   v.c.scale(sign,1.)
   v.clipshape(shape((-80,-66),(end-25,-63),(end+6,-21,end+5,28,end-12,65),(-80,65),()))
   v.c.scale(sign,1.)
  pin.paint(v,0j,31.2,axes,f)
