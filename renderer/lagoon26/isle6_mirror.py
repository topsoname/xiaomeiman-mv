"""Following the glint from the sea to the mirror. Keep the knot and
the flattened ribbon clear of the lower rim until the girl looks up."""
from paper import *
from indicate import xy,turn
from relay import pool,tint
from dataclasses import replace
import vanity
import acting_eyes as ae
A=113.561
B=116.349
def setup(t):
 # Hold the silk clear of the rim as she fastens the pin. The
 # camera eases a little closer when she checks the result.
 return S(t,A,113.63)*(1.-S(t,115.118,116.331))
def frame(o,t):
 k=setup(t)
 return replace(o,x=o.x-2.9*k,y=o.y-22.8*k,height=o.height*(1.-.029*k))
_girl=vanity.Reflection.girl
def girl(o,v,u,p):
 if not (A<v.t<B and o is vanity.MODEL):return _girl(o,v,u,p)
 return _girl(frame(o,v.t),v,u,p)
_gaze=ae.gaze
def look(n,t,strength=1.):
 x,y=_gaze(n,t,strength)
 if n!='clip' or not A<t<B:return x,y
 follow=event(t,114.143,.471)
 finish=event(t,115.779,.47)
 hover=(1.-S(t,114.474,114.696))*S(t,113.719,114.082)
 return x+strength*(-1.34*hover-1.79*follow+.93*finish),y+strength*(-1.18*hover+.68*follow-.7*finish)
_ap=ae.aperture
def reflections(c,n,t,side,E,model,q,lower,close):
 if n!='clip' or not A<t<B:return _ap(c,n,t,side,E,model,q,lower,close)
 # Her pupil tracks the clasp sooner than its mirrored daylight.
 # Keep a little reflected light visible under the lifted top lid.
 before=S(t,113.654,113.741)*(1.-S(t,114.599,114.821))
 if before>0.:
  x0,y0,*r0=model.spots[0]
  spot=(x0+before*(3.1 if side else 2.38),y0+before*(7.61 if side else 6.76),*r0)
  model=replace(model,spots=(spot,)+model.spots[1:])
 _ap(c,n,t,side,E,model,q,lower,close)
 k=S(t,113.767,113.924)*(1.-S(t,115.971,116.317))*S(close,.631,.04)
 if k<.003:return
 sign=1 if q[0]<q[6] else -1
 x,y,rx,ry,angle=model.pupil
 dx,dy=ae.gaze(n,t,max(rx,.49*ry)/36.)
 dy-=close*ry*.081
 dx-=.38*close*sign
 high=ae.GLINT[n](t)
 mag=1.+.039*high+.015*close
 pulse=event(t,114.59+.014*side,.683)
 v=Paper(c,t)
 with v.at():
  inside=shape(q[:2],tuple(q[2:]),tuple(lower[6:]),
       (*lower[4:6],*lower[2:4],*lower[:2]),())
  v.clipshape(inside)
  m=c.getTotalMatrix()
  c.translate(x+dx,y+dy)
  c.rotate(angle)
  iris=sk.Path()
  iris.addOval(xywh(.0,.0,1.96*mag*rx,1.94*mag*ry))
  v.clipshape(iris)
  c.setMatrix(m)
  sun=model.spots[0]
  xx=sun[0]+.885*dx
  yy=sun[1]+.91*dy
  with v.at(x+dx,y+dy,rx,-7.86,ry):
   # One low blue crescent, its highlight before the first blink.
   v.curve([(-1.11,.47),(-.56,.142,-.04,.68,1.1,.011),
      (1.2,.68,.73,1.,.0,1.),(-.76,1.,-1.11,.88,-1.11,.47),()],
      0xff5090c6,a=k*(.158+.096*pulse))
   v.line(.044,.509,.338,.489,0xffa2c4e2,.051,.297*k)
  pool(v,xx,yy,29.6,29.6,P,(.23+.41*pulse)*k)
  v.oval(xx+.3,yy,1.734*sun[2],1.738*sun[3],0xffffecb9,(.51+.49*pulse)*k)
  v.oval(xx-1.69,yy-1.66,.966*sun[2],.97*sun[3],WH,k)
  if pulse>.001:v.star(xx-.74,yy+.344,14.69*pulse,WH,k*pulse,12.,1.141)
_mirror=vanity.Reflection.show
def surface(o,v,u,p):
 _mirror(o,v,u,p)
 t=v.t
 if not (A<t<B and o is vanity.MODEL):return
 # The same three reflections as the far blue sky. Their faint front
 # reflections travel across the glass and remain stationary to its rim.
 k=S(t,113.754,114.171)*(1.-S(t,115.887,116.349))
 if k<.001:return
 with v.at():
  # A faint reflection on the front of the glass, seen mainly
  # at the rim. Keep any change over the eyes barely perceptible.
  ink=sk.Paint(pm(WH))
  ink.setShader(sk.GradientShader.MakeRadial((.0,.0),o.r,
    [tint(C,k*a)for a in (.001,.002,.024,.058,.142)],
    [.0,.419,.673,.863,1.]))
  for i in (0,1,2):
   x=-640.+(u+1.)*178.+i*493.
   stripe=shape((x-12.,-628.),(x+139.,-628.),(x-448.,609.),(x-601.,609.),())
   v.c.drawPath(stripe,ink)
  accent=event(t,114.441,.932)
  v.arc(.0,.0,o.r-12.6,188.+6.4*p,62.,C,4.33,.647*k)
  v.arc(.0,.0,o.r-12.6,254.+6.4*p,6.,C,4.33,.723*k)
  v.arc(.0,.0,o.r-9.3,4.8-6.2*p,37.,C,3.38,.588*k)
  v.dot(.0,.0,o.r-3.09,0xff4166a9,.272*k,6.18)
  z=(o.r-10.)*turn(225.+18.*p)
  pool(v,*xy(z),98.,98.,C,(.11+.172*accent)*k)
def install():
 if getattr(ae,'_isle6_mirror',False):return
 ae._isle6_mirror=True
 ae.gaze=look
 ae.aperture=reflections
 vanity.Reflection.girl=girl
 vanity.Reflection.show=surface
