"""The eyelid seen in both close-ups. The low light dies before the main
glint. The pupil fills the narrowing gap before its last exposed curve."""
from paper import *
from kitlook import INK,GLOW
def close(v,s,open_,look,bliss=0.):
 a=sat(open_)
 shut=S(a,.69,0.)
 y=3.54*(1.-a)+.37
 x=11.59+1.38*a
 g=2.04+10.4*a
 inside=S(a,.17,.805)
 bridge=1.-S(a,.292,.558)
 i=(-x,y+1.18)
 o=(x+.27,y-.99*shut)
 p=(-x+.68+4.6*shut,y-1.21*g)
 q=(x-.95-4.6*shut,y-1.20*g)
 r=4.9+1.32*shut
 top=(p[0]-.2,p[1]-r,q[0]+.56,q[1]-r,*o)
 bottom=(lerp(q[0],x-2.42,inside),lerp(q[1],y+g*.451,inside),
         lerp(p[0],-x+4.,inside),lerp(p[1],y+g*.451,inside),*i)
 lid=[i,top,(*q,*p,*i),()]
 with v.at(0.,0.,float(s),0.,1.):
  # At the last few degrees the silhouette and the pupil are one shape.
  full=shape(i,top,bottom,())
  if a<.29:
   v.path(full,INK)
   return
  with v.at():
   gap=shape(i,(p[0],p[1]-1.53,q[0],q[1]-1.53,*o),bottom,())
   v.clipshape(gap)
   v.path(gap,GLOW)
   px=look.real*3.95*s
   py=look.imag*1.6-2.84
   v.oval(px,py,18.66+24.*bridge,24.85+9.17*bridge,INK)
   d=S(a,.354,.742)
   e=S(a,.46,.798)
   v.oval(px+3.42*s,max(py-2.44,(-6.66*a)*S(a,.387,.97)-1.43*(1.-S(a,.387,.97))),5.4*d*a**.52,6.37*d*a**.59,GLOW)
   v.oval(px-5.1*s,py+2.88,3.22*e*a**.65,3.68*e*a**.65,GLOW)
  v.curve(lid,INK)
