"""The sun describes a narrow path in the sea. The pulse travels across
the cloth and down the water. Retain the clean negative space of the two
blue planes; the path is broken into short, warm strokes."""
from broadcloth33 import *
import broadcloth33 as jig
from rp_tint import field
B=A.new(shade=.434,bloom=.041,sun=.119,grit=.832,line=.751,short=.581,
        soft=.776,ebb=.348,pearls=1.,back=.378)
tests=[None,B,B.new(grit=.914,soft=.585,sun=.22,shade=.339,line=.516,short=.46,pearls=.75),
 B.new(sun=.156,soft=.654,line=.33,short=.78,grit=.891,pearls=1.04,ebb=.3),
 B.new(sun=.103,soft=1.,back=.651,grit=.836,line=.81,short=.652,pearls=.81),
 B.new(sun=.216,soft=.0,line=.483,short=.662,grit=.89,pearls=0.,ebb=.201,back=.984),
 B.new(sun=.06,soft=.933,line=.73,short=.714,grit=.849,pearls=.99,ebb=.552,back=.29)]
def faint(v,x,y,l,h,col,a,d,s=.0):
 if a<.003 or l<.35:return
 if d.soft<.3:return v.bar(x,y,l,s,col,h,a)
 with v.at(x,y,.5*l,s,h):
  w=.39*d.soft
  v.curve([(-1.,-.08),(-.86,-.38,-w,-.5,.124,-.478),(.62,-.487,.916,-.24,1.,-.02),
           (.87,.236,.484,.47,-.125,.42),(-.716,.39,-.95,.206,-1.,-.08),()],col,.0,a)
def twist(v,p,side,lamp,d,u,t):
 n,fr,glow,high,pool,r,nx=p
 sx,sy=proj(lamp)
 x=n[:,:,0];y=n[:,:,1]
 def at(j,q,g):return float(np.interp(q,x[j],g[j]))
 if d.line:
  tones=[(0,3.38,.612),(2,2.2,.286)]
  for j,w,a in tones:
   cool=0xff83c7ff if side else 0xfffff8ed
   v.path(contour([n[j,0],n[j]]),cool,w,d.line*a)
  # The travelling meniscus draws a single fine crescent on the front
  # of each rising crest. Hover just under the moving silhouette.
  xp=x[2]
  lo=np.exp(-((xp-sx)/197.)**2)
  y0=y[3]
  energy=(y0.max()-y0)/(y0.max()-y0.min())
  width=1.37*(energy**6)*(1.+.66*lo)
  delta=width+np.maximum(0.,.4*width*glow[2])
  upper=np.stack([xp,y0-delta],axis=1)
  lower=np.stack([xp,y0+delta],axis=1)
  ink=0xff99ccfc if side else 0xfffdf6e2
  v.path(contour([upper[0],upper,lower[::-1]],True),ink,.0,d.line*.64)
 if d.short:
  for j in range(26 if not side else 16):
   i=(4+23*j+3*side)%27+2
   sp=(.61+.43*(j%7)/7.)*(.69 if side else 1.)
   point=53.+(1369*j+236*side)%1820
   phase=2.03*j+u*2.48
   q=point+17.*sin(phase*.66)+16.*u
   py=at(i,q,y)
   if py>1090.:continue
   turn=at(i,q,fr)
   k=(.578+.421*sin(phase))*(.652+.82*turn)
   h=(.77 if side else 1.)*d.short*k*(1.-.69*at(i,q,pool))
   tone=0xffb4dcff if side else 0xfff7fbff
   if j%4==1:
    tone=0xff101d41 if side else 0xff194a94
    h*=.613
   faint(v,q,py,sp*(27.+k*42.),(2.72+turn+.67*sp),tone,h,d,.61*sin(phase))
 # Integrate a strip of light along each true projected waterline. A narrow
 # window around the source keeps polar reflections on the other side dim.
 if d.grit:
  rows=(2,4,5,7,8,10,12,14,15,17,19,21,23,25,27,29,30,32,33,36)if not side else(3,6,10,14,17,22,26,31,35)
  for i,j in enumerate(rows):
   q=j/38.
   mx=x[j]
   seed=i*11.77+side*3.69
   v1=(i*37+side*11)%59/58.-.5
   phase=seed+u*(3.07+.36*sin(1.73*seed))
   desired=sx+(124.+214.*q)*v1+18.*sin(phase*.663)
   aperture=49.+19.*q
   facing=high[j]+glow[j]*.56
   strength=np.exp(-((mx-desired)/aperture)**2)
   weight=strength*(.165+facing)
   center=lerp(desired,float(np.sum(weight*mx)/np.sum(weight)),.714)
   light=float(np.sum(facing*strength)/np.sum(strength))
   py=at(j,center,y)
   if py>1098.:continue
   k=sat(.511+.356*sin(phase)+.172*light)
   span=(25.+87.*q)*k+(28.+17.*cos(phase*.5+1.3))
   h=(2.27+q*3.81+k*1.83)
   vis=d.grit*(.428+.572*k)*(.52 if side else 1.)
   tilt=.831*sin(.43*i+.41*u)
   col=mix(0xfffffcf3,0xffffd68d,(.33+.287*cos(seed))*(.658+.33*S(t,76.113,76.74)))
   faint(v,center,py,span,h,col,vis,d,tilt)
   if (i+side)%4!=0:
    faint(v,center+(span*.62+9.)*(1 if i%2 else -1),py+2.52,span*.361,h*.578,col,vis*.78,d,.41*tilt)
 if d.pearls and not side:
  for j,xo,k,r0,n0 in [(14.,32.,75.18,19.,.731),(8.,-39.,75.949,17.,.714)]:
   f=event(t,k,n0)
   if not f:continue
   i=int(j)
   cx=sx+xo+10.*sin(2.04*u)
   py=at(i,cx,y)
   z=(.857+.24*at(i,cx,glow))*f*d.pearls
   field(v,cx,py,84.,48.,0xffffdda0,.219*z)
   v.star(cx,py,z*r0,C,.978,13.*u,.96)
def start(which):
 jig.bits=twist
 begin(which)
def install():start(tests[2])
