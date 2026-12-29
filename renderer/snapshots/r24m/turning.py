"""One projected staging of '越要轻轻地旋转'. The orbiting cards share the
same plate scale, but have a longer lens than the centre figure.
"""
from bob import *
def draw(v):
 s=Dance(v.t-179.52)
 figure=ready(s)
 img=studio().image(figure,4.18)
 x,y,m=s.position
 with v.at(x-474*m,y-1528*m,m):
  v.c.drawImageRect(img,rect4(*VIEW),sampler('best'))
