"""Small-area ink washes shared by the rail and photographic stock."""
from paper import *

def gradient(v,a,b,colors,stops=None,p=None):
 if max(c>>24 for c in colors)==0:return
 paint=sk.Paint(AntiAlias=True)
 paint.setShader(sk.GradientShader.MakeLinear([tuple(a),tuple(b)],colors,stops))
 if p is None:v.c.drawPaint(paint)
 else:v.c.drawPath(p,paint)

def field(v,x,y,w,h,color,alpha):
 if alpha<=.001 or min(w,h)<=.1:return
 with v.at(x,y,w,0.,h):
  paint=sk.Paint(AntiAlias=True)
  paint.setShader(sk.GradientShader.MakeRadial((0.,0.),1.,
      [op(color,alpha),op(color,.73*alpha),op(color,.185*alpha),op(color,0.)],
      [0.,.237,.746,1.]))
  v.c.drawCircle(0.,0.,1.,paint)

def edge(v,p,dx,dy,col,a):
 # Masked wedge between the contour and a version shifted away from the light.
 if a<=.001:return
 q=sk.Path(p)
 q.offset(dx,dy)
 with v.at():
  v.clipshape(p)
  v.clipshape(q,True)
  v.all(col,a)

def brush(v,p,dx,dy,col,a,blur=0.,line=.0):
 if a<.001:return
 with v.at(dx,dy):
  s=pm(col,a,line)
  if blur>0.:
   # pm() shares its brush by colour. A blur only belongs to this shadow.
   s=sk.Paint(s)
   s.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,blur))
  v.c.drawPath(p,s)
