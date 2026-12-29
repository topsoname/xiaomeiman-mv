"""Turning, profile and reverse views. The neck is the pivot of the
attitude. The eyes continue to play their authored timing on the front cel.
"""
from blouse import *
import girasole as turnaround
def plane(x0,y0,b,h,du,dv):
 X,Y=np.meshgrid(np.linspace(x0,b,du),np.linspace(y0,h,dv))
 return X,Y
def cel(w,a):
 s=w.s
 z=2.
 width,height=640,376
 m=np.zeros((int(height*z),int(width*z),4),np.uint8)
 surf=sk.Surface.MakeRasterDirect(sk.ImageInfo.Make(m.shape[1],m.shape[0],sk.ColorType.kBGRA_8888_ColorType,sk.AlphaType.kPremul_AlphaType),m,m.strides[0])
 c=surf.getCanvas()
 c.scale(z,z)
 c.translate(width*.5,height*.5)
 v=Paper(c,s.t+179.52)
 turnaround.draw(v,s,a,True)
 w.portrait=m
 x,y=plane(-width*.5,-height*.5,width*.5,height*.5,94,65)
 uv=np.stack((x/width+.5,y/height+.5),-1)
 r=np.sqrt(((x+4.)/170.)**2+((y+5.)/170.)**2)
 p=np.stack((x,y,32.+86.*(1.-smooth(r,.0,1.3))),axis=-1)
 k=rock(s.t)*.89-6.71*cos(radians(a))
 v=s.skull+vec(0,6.-1.78*cos(radians(a)),0)+p@Rxyz(.66*s.lean,0,k).T*1.01
 w.fabric(v,NAVY,60,0.,uv,2)
def view(a):
 if -6.49<=a<=47.76:return 'front'
 if abs(a)<116.:return 'profile'
 return 'back'
def head(w):
 a=delta(w.s.head)
 cel(w,a)
def ready(s):
 w=outfit(s);head(w)
 return w
