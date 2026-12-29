"""Close the same circular field the kitten saw in the viewfinder.
The flower under the type leaves the first little ring. The second is
drawn by the drop crossing the edit.
"""
from paper import *
from indicate import xy,keys
import bluehour as bh
import tearglass as tg
from tearglass import BREAK,JAW,TETHER

def carriage(t):
 start,mag=bh.pan(t)
 z=bh.mark(tg.JAW,t)
 a=start+mag*z
 scale=lerp(mag,tg.MAG,S(t,201.218,201.519))
 x=lerp(a.real,960.,S(t,200.828,201.518))+11.*event(t,200.95,.465)
 rise=S(t,200.797,201.479)
 y=lerp(a.imag,tg.HOME.imag-tg.TETHER*tg.MAG,rise)+28.*event(t,200.89,.481)
 return x+1j*y-scale*z,scale
def sky(t,d,s):
 z=d+s*bh.mark(JAW,t)
 old=1288.+511.j
 pos=lerp(old,z+TETHER*s*1j,S(t,201.01659,201.524))
 # Keep both eyes in the circle through the smile. The tilt also
 # leaves the tip of the red scarf outside the moving lower rim.
 pos-=(117.+17.j)*event(t,200.88,.654)
 radius=keys(t,((200.626,1107.,0.),(200.97,579.,-1456.),(201.11648,482.,-777.),
  (201.316,331.,-1555.),(201.428,112.,-1593.),(201.515,30.,-362.),(BREAK,14.,-652.)))
 radius-=4.*event(t,200.805,.519)
 k=event(t,200.964,.406)
 pos-=41.j*k
 radius+=6.*k
 if t>201.33:pos=lerp(pos,d+s*tg.head(t),S(t,201.33,201.515))
 w=S(t,200.879,201.55)
 return pos,radius,1288.-134.*w,511.-96.*w,578.+58.*w
def letters(v,t):
 a=1.-S(t,201.352,201.542)
 b=S(t,200.486,201.084)
 k=S(t,199.091,199.816)
 with v.at(371.-9.*b,460.,1.-.048*b):
  for j in range(3):
   x=-178.+185.*j
   y=lerp((-5.,5.,-12.)[j],(8.,-4.,3.)[j],k)
   r=lerp((4.,-2.,-6.)[j],(-3.,1.,2.5)[j],k)
   h=(177.,157.,164.)[j]
   v.sing('again',x,y,h,U if not j else N,'m900',1.13,j+3,j+4,
          how='rise',lead=.176,r=r,a=a,amplitude=(.57,.57,.51)[j])
def recede(v,t):
 fade=1.-S(t,200.319,200.972)
 if fade<=0:return
 u=S(t,199.083,199.744)
 step=S(t,199.158,199.61)
 w=S(t,199.468,200.158)
 j=event(t,199.155,.382)
 a=mix(R,U,step)
 # Split the former smile at its true halfway parameter. As its
 # curvature relaxes both halves acquire a vertical tangent at the rim.
 # de Casteljau at 1/2
 a0=217.+588.j
 a1=246.+629.j
 a2=375.+651.j
 a3=471.+602.j
 l=(a0+a1)*.5
 r=(a2+a3)*.5
 m=(a1+a2)*.5
 p=(l+m)*.5
 q=(m+r)*.5
 mid=(p+q)*.5
 e=.66*u+.34*w
 x=lerp(217.,202.,w)
 y=lerp(471.,555.,w)
 c=(x+y)*.5
 half=(y-x)*.5
 h=.552285*half
 z=15.+.75*event(t,199.43,.442)
 start=x+1j*lerp(588.,613.,u)
 end=y+1j*lerp(602.,613.,u)
 bottom=lerp(mid,c+(613.+z)*1j,e)
 pair=lambda x,y:xy(lerp(x,y,e))
 rim=shape(xy(start),(*pair(l,x+(613.+.552285*z)*1j),*pair(p,c-h+(613.+z)*1j),*xy(bottom)),
      (*pair(q,c+h+(613.+z)*1j),*pair(r,y+(613.+.552285*z)*1j),*xy(end)))
 v.path(rim,a,5.96-1.38*w,fade)
 if w>0.:
  rear=shape(xy(end),(y,613.-.552285*z,c+h,613.-z,c,613.-z),
    (c-h,613.-z,x,613.-.552285*z,*xy(start)))
  v.trace(rear,w,U,3.96,fade)
  v.oval(c,613.,206.*w,16.*w,J,fade*w,3.23)
 v.flower(495.,592.-27.*j+21.*step,26.*(1.-.32*step)*(1.-w),a,C,32.*(t-197.)+49.*u)
def color(t):
 # Through peach on the inhale, cold by the time the eye is open.
 return mix(mix(R,X,S(t,199.083,199.387)),L,S(t,199.273,199.782))
def watercolour(v,t,d,s):
 if t<=201.021:return bh.girl(v,t,d,s)
 if t>=201.44:
  v.all(C)
  return
 # Cool the ink before the paper shows through. Leave the small
 # moving bead, its reflection and the wetted trail on top.
 w=S(t,201.021,201.294)
 p=sk.Paint(Color=C,AntiAlias=True)
 p.setColorFilter(plates(mix(0xff162649,0xff7bb2ed,w),mix(0xffff573d,L,w),mix(0xfffff5e5,C,w)))
 v.c.saveLayer(None,p)
 bh.girl(v,t,d,s)
 v.end()
 v.all(C,S(t,201.152,201.44))
def printface(v,t,words=True):
 d,s=carriage(t)
 p,r,cx,cy,sz=sky(t,d,s)
 with v.at():
  v.disc(*xy(p),r)
  v.dot(cx,cy,sz,color(t))
  watercolour(v,t,d,s)
  alpha=S(t,201.032,201.274)*(1.-S(t,201.485,201.539))
  if alpha>0:v.dot(*xy(p),r-2.,J,.87*alpha,4.)
  with v.at(*xy(d),s):
   tg.onface(v,t)
   tg.neck(v,t)
 with v.at(*xy(d),s):
  tg.bead(v,tg.head(t),*tg.stretch(t))
 if words:
  letters(v,t)
  recede(v,t)
def draw(v,t):
 v.all(C)
 if t<BREAK:return printface(v,t)
 from hyacinth import receive
 receive(v,t)
