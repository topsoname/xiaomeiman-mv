"""Cache only the very low frequency light in the room.
Negative edges, masks and all contours still resolve on the master grid.
"""
from paper import *
import cv2

def lightmap(paint):
 @lru_cache(1)
 def tone(*levels):
  data,surface,c=setup(320)
  paint(Paper(c),*levels)
  return data
 def apply(v,*levels):
  w,h=round(1920.*v.k),round(1080.*v.k)
  pixels=cv2.resize(tone(*levels),(w,h),interpolation=cv2.INTER_LINEAR)
  plate=sk.Image.fromarray(pixels,colorType=sk.ColorType.kRGBA_8888_ColorType,
                           alphaType=sk.AlphaType.kOpaque_AlphaType,copy=True)
  with v.at(s=1./v.k):v.c.drawImage(plate,.0,.0)
 return apply

# Long straight paper edges permit a one-dimensional penumbra. Each side
# owns its corner up to the angle bisector. The facing card hides the core.
# Avoid filtering a screen-sized opaque shape under the print at every tap.
from rp_tint import brush

@lru_cache(64)
def shade(color,byte):
 # 1D Gaussian CDF at quarter, half and whole standard deviations.
 samples=(0.,.0062,.02275,.0668,.15865,.2266,.30854,.4013,
          .5,.5987,.69146,.7734,.84135,.9332,.97725,.9938,1.)
 positions=(.0,.083333,.166666,.25,.333333,.375,.416666,.458333,
          .5,.541667,.583333,.625,.666667,.75,.833334,.916667,1.)
 return [op(color,w*byte/255.) for w in samples],list(positions)

def quad(v,points,dx,dy,color,alpha,sigma):
 if alpha<.001:return
 q=[complex(x+dx,y+dy) for x,y in points]
 a=[q[(i+1)%4]-p for i,p in enumerate(q)]
 # A nearly edge-on print may have long sides but very little area.
 if min(abs((a[i-1].conjugate()*x).imag)/max(.001,abs(x))for i,x in enumerate(a))<10.*sigma:
  p=polygon(points);p.close()
  return brush(v,p,dx,dy,color,alpha,sigma)
 n=[-1j*dz/abs(dz) for dz in a]
 half=3.*sigma
 m=[(n[i-1]+n[i])*half/max(.14,1.+(n[i-1].conjugate()*n[i]).real)for i in range(4)]
 inn=[p-h for p,h in zip(q,m)]
 outer=[p+h for p,h in zip(q,m)]
 def point(z):return z.real,z.imag
 # The entire core is usually behind the opaque front of the print.
 if hypot(dx,dy)+3.>half:
  core=polygon([point(p)for p in inn]);core.close()
  inset=half+hypot(dx,dy)+3.
  if min(map(abs,a))>4.*inset:
   core.addPath(polygon([point(p-h*(inset/half))for p,h in zip(q,m)]))
   core.setFillType(sk.PathFillType.kEvenOdd)
  v.c.drawPath(core,sk.Paint(Color=op(color,alpha),AntiAlias=False))
 stops=shade(color,round(alpha*255.))
 ink=sk.Paint(AntiAlias=False)
 for i,k in enumerate(n):
  j=(i+1)%4
  normal=[point(q[i]+k*half),point(q[i]-k*half)]
  ink.setShader(sk.GradientShader.MakeLinear(normal,*stops))
  p=polygon(list(map(point,(outer[i],outer[j],inn[j],inn[i]))))
  v.c.drawPath(p,ink)
