"""The dark planet turns into the moon. The lit edge follows the hand
to the girl, the cloud shelf and finally the tip of the whale's tail."""
from paper import *
def lunar(t):
 # Carry the position and the first derivative of the planet's radius.
 x=938.-18.*(t/3.03)
 y=415.+28.*(t/3.03)
 a=S(t,-.021,.404)
 r=370.+10.*sin(2.317*(t+1.6))
 return lerp(960.,x,a),lerp(529.,y,a),lerp(r,349.,a),.64*S(t,.249,.509)
def ramp(v,a,b,L,H):
 p=sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kDstIn)
 x=tuple(lerp(i,j,a) for i,j in zip(L,H))
 y=tuple(lerp(i,j,b) for i,j in zip(L,H))
 p.setShader(sk.GradientShader.MakeLinear([x,y],[0xffffffff,0xb2ffffff,0x46ffffff,0],[0.,.372,.643,1.]))
 v.c.drawPaint(p)
def iris(v,t,x,y,r):
 pen=sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kDstIn)
 q=S(t,.161,.729)
 a=lerp(r-1.,1229.,q)
 b=lerp(r+2.,1544.,min(1.,1.63*q))
 pen.setShader(sk.GradientShader.MakeRadial((x,y),1721.,[0xffffffff,0xffffffff,0,0],[0.,a/1721.,b/1721.,1.]))
 v.c.drawPaint(pen)
 p=1.69*S(t,-.122,.584)+.424*S(t,.379,.701)
 ramp(v,p-.663,p,(682.,65.),(1178.,1134.))
def disk(v,u,x,y,r,a,b,edge,body):
 import eclipse
 # Bring up the arc on the far side first, then the side facing us.
 with v.at(x,y,r/372.):
  if a>0.:
   if a<1.:v.c.saveLayerAlpha(None,round(255.*a))
   eclipse.trail(v,u,False)
   if a<1.:v.end()
  v.dot(0.,0.,379.,C,.125*edge)
  v.dot(0.,0.,372.,C,edge)
  v.dot(0.,0.,372.-6.*edge,N,body)
  if b>0.:
   if b<1.:v.c.saveLayerAlpha(None,round(255.*b))
   for j in range(6):
    xx,yy=pt(0.,0.,338.,21.+u*35.+j*60.)
    v.star(xx,yy,10.+4.*sin(6.*u+j),C,.8)
   eclipse.trail(v,u,True)
   if b<1.:v.end()
def unroll(v,t):
 import voyage
 u=t+1.6
 v.all(U)
 coords=lunar(t)
 if t<.601:
  voyage.night(v,u,-104*u,87*u,amount=.79*(1.-S(t,.046,.571)),avoid=((477,75,1459,937),))
 if t<.453:
  disk(v,u,*coords[:3],1.-S(t,-.076,.304),1.-S(t,-.034,.153),
       1.-S(t,.093,.317),1.-S(t,.232,.453))
 if t>-.122:
  if t<.73:v.c.saveLayer(None,None)
  voyage.openair(v,t,t/3.03,False,coords)
  if t<.73:
   iris(v,t,*coords[:3])
   v.end()
