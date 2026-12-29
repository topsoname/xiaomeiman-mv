"""The moon turns into the orbital centre of the six prints. A partial
lunar shadow from the right carries their rotation; for the first six
frames this lives inside the original dissolve. Screen-space trajectory
and the velocities on either side of the join agree with the old shot."""
from paper import *
import eclipse,voyage,offering,pollen
from functools import wraps
prior=eclipse.before
@wraps(prior)
def before(v,u):
 if u<=-.352 or u>=.045:return prior(v,u)
 t=u+2.4;e=sat(t/2.4)
 v.all(mix(voyage.DEEP,U,.52+sc(e)*.48))
 f=S(u,-.254,.147)
 if f>0.:v.c.saveLayerAlpha(None,round(255.*(1.-f)))
 pollen.constellation(v,t,e,((151,231,808,839),))
 if f>0.:
  v.end()
  voyage.night(v,u,-104*u,87*u,amount=.79*f,avoid=((477,75,1459,937),))
 kx=lerp(S(u,-.263,.179),S(u,-.352,.11),.147*(1.-S(u,-.124,.045)))
 x=lerp(1412.-54*e,960.,kx)
 y=lerp(588.-177.*e,529.,S(u,-.32,.198))
 r=lerp(401.+86.*e,370.+10.*sin(2.317*u),S(u,-.303,.131))
 a=S(u,-.008,.244)
 if a>0.:
  with v.at(x,y,r/372.):
   v.c.saveLayerAlpha(None,round(255.*a));eclipse.trail(v,u,False);v.end()
 # Her face and arm leave with the same exposure as the paper moon.
 g=1.-S(u,-.286,-.013)
 if g>0.:
  if g<1.:v.c.saveLayerAlpha(None,round(255.*g))
  voyage.moon(v,x,y,r,t,.72*(1.-S(u,-.235,-.087)),26.)
  tr,tip,fl,arm=offering.reach(t)
  offering.cel(v,arm,tr)
  if g<1.:v.end()
 if u>-.264:
  frame=lerp(.719*S(u,-.264,-.007),1.,S(u,-.053,.046))
  actual=1.-6.*frame/372.
  phase=res(u,-.196,.044)
  with v.at(x,y,r/372.):
   v.dot(0.,0.,379.,C,.125*frame)
   finish=S(phase,.827,1.)
   if phase>0. and finish<1.:
    with v.at(0.,0.,1.,-38.):
     v.disc(0.,0.,372.*actual-1.25*finish)
     v.dot(0.,0.,372.,N,.633*sc(phase))
     z=372.*lerp(2.29,.0,phase)
     col=mix(U,N,S(phase,.088,.692))
     v.dot(z,0.,479.88,col,S(phase,.0,.709)*(.934-.52*.633)*.984)
     v.dot(0.,0.,372.,N,S(phase,.622,1.))
     v.dot(z,0.,479.88,C,.231*event(phase,0.,1.)**.71,2.976)
   if finish<1.:v.dot(0.,0.,186.*(1.+actual)-.71*finish,C,frame*(1.-.79*g),6.*frame)
   if finish>0.:
    if finish<1.:v.c.saveLayerAlpha(None,round(255.*finish))
    v.dot(0.,0.,372.,C,frame)
    v.dot(0.,0.,372.-6.*frame,N)
    if finish<1.:v.end()
 if a>0.:
  with v.at(x,y,r/372.):
   v.c.saveLayerAlpha(None,round(255.*a))
   for j in range(6):
    xx,yy=pt(.0,.0,338.,21.+u*35.+j*60.)
    v.star(xx,yy,10.+4.*sin(6.*u+j),C,.8)
   eclipse.trail(v,u,True)
   v.end()
 if u<.041:voyage.affirm(v,t,1.-S(u,-.095,.041))
def install():eclipse.before=before
