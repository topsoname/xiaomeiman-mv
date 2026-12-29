"""History of the single amber star. Its head, size, palette and cues
are owned by the original scene. The background shower stays straight.
"""
import numpy as np
from paper import S,sat,sk,pi,sin,C,P,res,mix,lerp
from indicate import xy,turn
import forthestar as stream
import ns_sky as ns

START=142.312
STOP=144.497
MEMORY=.385
RIBBON=((.772,.169,.845),(.207,.619,.79),(.092,.987,1.))
age=np.linspace(0.,1.,37)
s=np.linspace(.0,1.,21,endpoint=False)[:,None]
basis=np.concatenate([(1-s)**3,3.*s*(1.-s)**2,3.*s*s*(1.-s),s**3],axis=1)
def cross(h,d):
 # Four cubics in a local axial plane, making a warm nib and fine point.
 b=.008*d
 raw=np.array([-.54*h,-.14*h-1j*h,-1j*h,.17*d-.707j*h,
      .42*d+1j*(.43*b-.41*h),.72*d+1j*(b-.16*h),d,
      .58*d+1j*(.27*h+b),.34*d+1j*(.4*h+b),.11*d+.67j*h,
      1j*h,-.29*h+.79j*h,-.54*h])
 return np.concatenate([basis@raw[i:i+4] for i in (0,3,6,9)])

def ink(v,z,p,r,c,alpha,strength,t):
 # Sample actual positions, including slower passages at both contacts.
 blend=S(t,START,142.798)*(1.-S(t,144.331,STOP))
 pos=np.asarray([stream.place(t-MEMORY*u) for u in age])
 chord=p-z
 width=abs(chord)
 center=pos*blend+(1.-blend)*(z+age*chord)
 tangent=np.gradient(center)
 frame=tangent/np.maximum(abs(tangent),.0001)
 reach=sum(abs(np.diff(center)))
 power=1.-.624*(1.-width/reach)
 tip=chord/width
 for size,a,length in RIBBON:
  # The bough takes up the motion at the tip. Narrow the outer haze
  # as the head settles so the inside edge never folds back on itself.
  soft=1.-.359*S(t,144.277,144.352) if size>.7 else 1.
  h=max(.49,size*r*soft)
  d=width*length
  flat=cross(h,d)
  u=flat.real/width
  ribbon=np.interp(u,age,center)
  ribbon+=np.minimum(.0,flat.real)*frame[0]
  ribbon+=1j*flat.imag*np.interp(u,age,frame)
  contour=sk.Path().addPoly([xy(w) for w in ribbon],True)
  brush=sk.Paint(AntiAlias=True,Alphaf=sat(alpha*a*strength*power))
  brush.setShader(sk.GradientShader.MakeLinear([xy(z),xy(z+d*tip)],
        [c,c,(90<<24)|(0xffffff&c),0xffffff&c],[.0,.19,.59,1.]))
  v.c.drawPath(contour,brush)

def install():
 if getattr(stream,'_noon10_trail',False):return
 stream._noon10_trail=True
 chart=ns.passby()
 # A clamped spline through the existing chords. Position and velocity
 # at the leaf still come from its own moving tip.
 smooth=(*chart[:3],
    (143.519,830.41+270.42j,-410.5+216.8j),
    (ns.FIRING,792.73+316.96j,-103.9+381.8j),
    (143.792,786.57+365.52j,-84.8+356.1j),
    (144.128,678.60+448.30j,-455.2+118.9j),
    chart[-1])
 ns.passby=lambda:smooth
 prior=stream.wish
 def single(v,t):
  if not START<t<STOP:return prior(v,t)
  return comet(v,t)
 stream.wish=single
 ns.catch=glint

def comet(v,t):
 from stardrift import SIZE
 z=stream.place(t)
 p=stream.place(t-MEMORY)
 speed=S(t,stream.WAKE,stream.WAKE+.57)
 voice=stream.breath(t,142.883,143.477,144.291)
 hit=stream.IMPACT
 click=stream.breath(t,hit-.196,hit+.039,hit+.316)
 fade=1.-S(t,hit-.255,hit+.135)
 k=18.1+voice*9.+click*3.2
 ink(v,z,p,k,stream.BEAD,fade*speed,.867,t)
 if click>.01:stream.haze(v,z,74.*click,stream.BEAD,.173*click)
 r=lerp(k,SIZE(t),S(t,hit-.296,hit))
 if t<=hit-.123:return stream.point(v,z,speed*r,stream.BEAD,speed,.0,19.*voice)
 # The falling star and the light resting on the blade have different
 # cores. Let the first take on the second's colour and keep its halo
 # for a few frames after the catch as the light travels down the vein.
 q=S(t,hit-.123,hit)
 c=mix(stream.BEAD,P,q)
 hold=(1.-.146*q)*(1.-S(t,hit,hit+.125))
 stream.haze(v,z,2.54*r,c,.297*hold)
 if t>=hit:return
 v.star(*xy(z),r,c,1.,19.*voice,1.12)
 v.star(*xy(z),lerp(.42,.331,q)*r,C,1.,19.*voice,lerp(1.13,1.12,q))
 v.dot(*xy(z),.152*r,C,1.-q)

OFFSET=148.
def glint(v,t):
 if not ns.FIRING-.318<t<ns.FIRING+.485:return
 g=stream.breath(t,ns.FIRING-.234,ns.FIRING+.011,ns.FIRING+.218)
 z=stream.place(t)
 if g>.001:
  ns.pool(v,*xy(z),91.,96.,ns.GOLD,.34*g)
  # One aspect and rotation throughout the flash. The existing flare
  # used a fixed angle, which briefly split the four tips into eight.
  slant=19.*stream.breath(t,142.883,143.477,144.291)
  ns.ray(v,*xy(z),24.6*g,g,slant,1.12)
 for j,corner in enumerate((21.,OFFSET,278.)):
  h=res(t,ns.FIRING-.032+.016*j,ns.FIRING+.413+.027*j)
  if .0<h<1.:
   # Keep the white glint from crossing through the descending star.
   p=stream.place(ns.FIRING)+(37.+57.*h)*turn(corner-16.*h)+9.6j*h*h
   v.star(*xy(p),(5.18+2.16*j)*sin(pi*h),ns.GOLD if j!=1 else C,sin(pi*h),14.*h,1.271)
