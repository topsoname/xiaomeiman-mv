"""A breath folds the edge of the candy. Follow one bit of its warm
highlight to the star on the emerging whale's shoulder. Coordinates in
the cotton cel are transformed along with its grip until the release.
"""
from copy import copy
from functools import lru_cache
from cmath import phase
from math import degrees, exp
import numpy as np
from paper import S,lerp,sk,N,WH
from relay import pool,ray
import acting_ink as ink
import acting_eyes as eyes
import cottoncloud as cotton
import sugarloft as loft
import bluecalf26 as blue
import wx_candy as wx

def ramp(t,a,b,c):
 return S(t,a,b)*(1.-S(t,b,c))

# Retrace the existing smile with matching cubic handles so its corners
# can draw inwards in a single stroke, without a second lip or red fill.
def smile(t):
 d,x,y,a,w,depth,bend,r=ink.SMALL['floss']
 k=ink.SMILE['floss'](t)
 v=ink.MOUTH['floss'](t)
 size=w*(.739+.261*k)
 b=k*bend
 u,d=b-.28*depth*v,b+.8*depth*v
 pts=np.array([
 (-size,0.),(-size,-r*.68),(-.86*size,.22*u),(-.67*size,.57*u),
 (-.34*size,1.12*u),(.27*size,u*1.2),(.79*size,.27*u),
 (.934*size,-.038*u),(size,-.7*r),(size,-.07*r),
 (size,.17*r),(.965*size,.66*r),(.78*size,.35*d+.69*r),
 (.46*size,d+.81*r),(.05*size,d+.82*r),(-.17*size,d+.77*r),
 (-.49*size,.91*d+.91*r),(-size,.6*d+r),(-size,0.)])
 return (x+.83*(1-k),y+bend*.86*(1-k)),a+1.23*(1.-k),pts

BREATH=np.array([
 (-9.8,.2),(-8.,-.4),(-6.,-.2),(-4.,-1.9),
 (-2.,-3.7),(.0,-6.2),(3.1,-5.8),(6.,-5.4),(7.,-2.7),(7.,-.3),
 (7.,3.6),(5.4,6.),(1.1,5.8),(-.5,5.8),(-2.7,4.5),(-4.,3.6),
 (-6.,2.3),(-8.,1.2),(-9.8,.2)])

def round_mouth(c,t,gain):
 at,rot,regular=smile(t)
 pos=lerp(np.array(at),np.array((882.8,467.)),gain)
 angle=lerp(rot,-.5,gain)
 pts=lerp(regular,BREATH,gain)
 c.save()
 c.translate(*pos)
 c.rotate(angle)
 ink.fill(c,ink.INK,tuple(pts[0]),*[tuple(row) for row in pts[1:].reshape(-1,6)])
 c.restore()

def wave(t):
 # Bend each of the original cubic lobes according to its own location;
 # do not chew the silhouette up with a succession of independent circles.
 def bow(x,y):
  xh=S(x,908.,1219.)
  lead=38.741+.108*xh+.016*S(y,508.,574.)
  q=S(t,lead,lead+.102)*(1.-S(t,lead+.102,39.011))
  q*=.981
  f=exp(-((y-444.)/81.)**2)
  r=exp(-((x-1091.)/96.)**2)
  l=1.-S(x,915.,1095.)
  u=S(x,1140.,1236.)
  crown=1.-S(y,308.,436.)
  h=1.-S(y,500.,575.)
  return x+q*h*(l*(5.2+15.8*f)+4.39*u*f), y-q*(h*(4.2*f*l+9.27*crown*r)-4.83*S(y,434.,519.))
 return bow

def reink(field,bow):
 out=sk.Path()
 for op,pts in field:
  xy=[f for p in pts for f in bow(*p)]
  if op==sk.Path.kMove_Verb:out.moveTo(*xy[:2])
  elif op==sk.Path.kLine_Verb:out.lineTo(*xy[-2:])
  elif op==sk.Path.kCubic_Verb:out.cubicTo(*xy[-6:])
  elif op==sk.Path.kQuad_Verb:out.quadTo(*xy[-4:])
  elif op==sk.Path.kClose_Verb:out.close()
  else:raise ValueError(str(op))
 return out

def tracing(v,t):
 # Pressure peak arrives at the cheek-side edge before the top of the tuft.
 q=cotton.SQUISH(t)
 with v.at(1013.5,644.5,1.,cotton.ANGLE(t)):
  v.line(-12.16,60.,30.71,-151.5,N,22.7)
  v.line(-12.16,60.,30.71,-151.5,cotton.FROST,14.25)
  v.c.translate(-1013.5,-644.5)
  with v.at(1064.,420.,1.-.014*q,.0,1.+.024*q):
   v.c.translate(-1064.,-420.)
   bow=wave(t)
   rim=reink(cotton.puff(q),bow)
   v.path(rim,cotton.FROST)
   with v.at():
    v.clipshape(rim)
    with v.at(*cotton.CENTER):wx.tuft(v,1.,q)
   wx.trim(v,rim,1.)
   v.path(rim,N,5.13)
   pin=copy(v)
   def wrinkle(pts,*args,**kw):
    return v.curve([tuple(y for pair in zip(item[::2],item[1::2]) for y in bow(*pair)) for item in pts],*args,**kw)
   pin.curve=wrinkle
   cotton.folds(pin,s=q)

def ribbon(v,p,sw,c,a):
 if len(p)<3 or a<.001:return
 delta=np.gradient(p)
 normal=1j*delta/np.maximum(.001,np.abs(delta))
 h=sw*np.sin(np.linspace(.0,np.pi,len(p)))**.869
 z=np.r_[p+normal*h,(p-normal*h)[::-1]]
 poly=sk.Path()
 poly.moveTo(z[0].real,z[0].imag)
 for u in z[1:]:poly.lineTo(u.real,u.imag)
 poly.close()
 v.path(poly,c,0.,float(a))

def lines(t):
 # A matched, short pressure cone. Stagger the two strokes to avoid a burst.
 for j in (0,1):
  a=t-j*.031
  z=ramp(a,38.707,38.821,38.933)
  if z<.003:continue
  phase=S(a,38.708,38.839)
  ending=S(a,38.856,38.939)
  left=925.4+8.2*phase+8.2*ending+j*3.
  right=max(left+2.,933.4+22.9*phase-10.9*ending-j*1.9)
  center=466.-6.*phase+j*12.2
  eta=np.linspace(-.5,.5,33)
  shape=(1. if j else -1.)*(eta*9.1+eta*eta*5.52)-2.84*eta
  pts=left+(.5+eta)*(right-left)+(center+shape)*1j
  yield pts,2.81*z**.55*1.14,0xffe49461,min(1.,z**.65*1.14)

@lru_cache(1)
def bead():
 # Arc length along the lower swirl of spun sugar.
 bank=(-136.+39j,-98.+51j,-84.+71j,-36.+48j,2.+30j,-12.-46j,25.-61j)
 u=np.linspace(.0,1.,60)
 w=np.stack(((1-u)**3,3.*u*(1.-u)**2,3.*u*u*(1.-u),u**3))
 z=np.concatenate([np.sum(np.array(bank[i:i+4])[:,None]*w,axis=0) for i in (0,3)])
 dist=np.r_[.0,np.cumsum(np.abs(np.diff(z)))]
 return np.interp(np.linspace(.0,1.,141),dist/dist[-1],z)

# Use the morph's own meridians and the existing shoulder mark. The
# coincident stars remain aligned at all shutter samples as the fin grows.
def mark(t):
 pl,pos,ax=loft.shift(t)
 w=loft.puppy(None,t,pl)
 A,j=loft.tuft()
 b=pos+np.r_[A[:j+1],A[j:],A[:1]]*ax
 curve=lerp(b,loft.contour(w),S(t,39.174,39.556))
 return blue.silk(w,curve,j),pos,ax

def glimmer(v,a,s,base):
 t=v.t
 if t<=38.683 or t>=39.437:return base(v,a,s)
 # Gently close the first glint; there is always a single read.
 p=copy(v)
 p.t=t+.319*S(t,38.682,38.838)
 strength=ramp(t,38.783,38.972,39.25)*.773
 rise=ramp(t,38.856,39.061,39.333)*.773
 with v.at(16.*strength,-14.5*rise,1.,-9.51*strength):base(p,a,s)
 if t<38.783 or t>=39.43:return
 b=S(t,38.786,39.289)
 hit=S(t,38.785,38.941)*(1.-S(t,39.346,39.427))
 if hit<.001:return
 zz=bead()
 pts=np.interp(np.linspace(max(0.,b-.354),b,39),np.linspace(.0,1.,len(zz)),zz)
 h=S(t,39.144,39.304)
 rad=13.6
 rt=-12.+18.*b
 if h>0.:
  w,c,ax=mark(t)
  star=(complex(*w.skin(-14.,-.31))-c)/ax
  pts+=h*(star-zz[-1])
  rt=lerp(rt,11.-degrees(phase(ax)),h)
  rad=lerp(rad,22.*w.scale/(1.24*abs(ax)),h)
 light=.602*hit*(1.-S(t,39.055,39.312))
 if light>.002:
  ribbon(v,pts+3.93j,1.89,0xffdb9459,.746*light)
  ribbon(v,pts,3.22,WH,.926*light)
 z=pts[-1]
 if hit>.003:
  pool(v,z.real,z.imag,51.,36.,0xffffd77c,.43*hit)
  pool(v,z.real,z.imag,34.,25.,WH,.754*hit)
  ray(v,z.real,z.imag,rad*S(t,38.789,38.932),.95*hit,rt,1.346)

def install():
 if getattr(cotton,'_shore18',False):return
 oldlip,oldlook=ink.gentle,eyes.gaze
 angle,lamp,bath=cotton.ANGLE,cotton.lamp,wx.tuft
 def mouth(c,n,t):
  if n!='floss' or not 38.587<t<39.016:return oldlip(c,n,t)
  return round_mouth(c,t,.912*S(t,38.587,38.738)*(1.-S(t,38.877,39.016)))
 def focus(n,t,strength=1.):
  x,y=oldlook(n,t,strength)
  if n!='floss' or not 38.504<t<39.237:return x,y
  near=S(t,38.504,38.669)*(1.-S(t,38.897,39.032))
  up=S(t,38.958-.038,38.958+.116)*(1.-S(t,39.113,39.237))
  return x+strength*.83*(1.2*up-1.7*near),y+strength*.83*(4.4*near-6.1*up)
 def sway(t):
  a=angle(t)
  if not 38.755<t<39.291:return a
  return a+2.347*ramp(t,38.755,38.933,39.159)-.227*ramp(t,38.941,39.166,39.291)
 def active(v):
  if not 38.677<v.t<39.014:return lamp(v)
  for args in lines(v.t):ribbon(v,*args)
  return tracing(v,v.t)
 def spun(v,a,s=0.):
  return glimmer(v,a,s,bath)
 ink.gentle,eyes.gaze=mouth,focus
 cotton.ANGLE,cotton.lamp,wx.tuft=sway,active,spun
 cotton._shore18=True
