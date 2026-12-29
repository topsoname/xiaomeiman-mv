"""A lift of cotton, right to left. Keep her still until the leading fold covers the pillow."""
from paper import *
from clothesline import contour
def profile(t,x,style=1):
 span=(1920.-x)/1920.
 if style==0:
  p=(t-74.7-.158*span)/.47
  y=1204.-1468.*sc(p)
  w=152.
  return y+(sin(.0043*x+7.42*(t-75.))*78.),w
 if style==1:
  p=(t-74.622-.237*span-.027*sin(pi*span)**2)/.602
  lift=sc(p)
  y=1243.-1577.*lift
  w=96.+125.*sin(pi*lift)
 else:
  p=(t-74.571-.202*span)/.59
  lift=sc(p)
  y=1226.-1512.*lift
  w=72.+111.*sin(pi*lift)**.7
 z=.0056*x+6.84*(t-75.)+.17
 ripple=sin(z)*59.-cos(z*1.58)*16.
 return y+ripple,w*(.92+.13*cos(z-.3))
def curves(t,style=1):
 xs=np.linspace(-208.,2128.,31)
 y,w=np.asarray([profile(t,x,style) for x in xs]).T
 def edge(r):return np.stack([xs,y+r*w],axis=1)
 def area(r):
  a=edge(r)
  path=contour([a[0],a])
  path.lineTo(2132.,2021.);path.lineTo(-285.,2021.);path.close()
  return path
 return area,edge
def breeze(v,s,A,Z,style=1):
 from cut import drawshot
 area,edge=curves(v.t,style)
 if s<.994:drawshot(v,A)
 else:v.all(C)
 v.path(area(.0),C)
 if style!=2:
  v.path(area(.21),0xffc1dfee)
  v.path(area(.269),C)
 v.path(area(.85),0xffd7eaf7)
 with v.at():
  v.clipshape(area(1.))
  drawshot(v,Z)
