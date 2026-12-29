"""Light through cotton. Work in the 1920x1080 design plane."""
from paper import *

def stroke(a,b,colours,stops=None,mode=None):
 p=sk.Paint(AntiAlias=True)
 p.setShader(sk.GradientShader.MakeLinear([tuple(a),tuple(b)],colours,stops))
 if mode is not None:p.setBlendMode(mode)
 return p

def wash(v,a,b,colours,stops=None,path=None,mode=None):
 p=stroke(a,b,colours,stops,mode)
 if path is None:v.c.drawPaint(p)
 else:v.c.drawPath(path,p)

def pool(v,x,y,w,h,col,a):
 if a<.001 or min(w,h)<.001:return
 with v.at(x,y,w,0.,h):
  p=sk.Paint(AntiAlias=True)
  p.setShader(sk.GradientShader.MakeRadial((0.,0.),1.,
      [op(col,a),op(col,.67*a),op(col,.135*a),op(col,.0)],[.0,.261,.702,1.]))
  v.c.drawCircle(0.,0.,1.,p)

def halo(v,x,y,r,c,a):
 if a<.001 or r<1.:return
 p=sk.Paint(AntiAlias=True)
 p.setShader(sk.GradientShader.MakeRadial((x,y),r,
     [op(c,a),op(c,a),op(c,.26*a),op(c,.0)],[.0,.67,.851,1.]))
 v.c.drawCircle(x,y,r,p)
