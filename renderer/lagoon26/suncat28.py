"""Layered lift. A reflected star comes to rest at the centre of the
actual photograph's sun. A single solid kitten always occludes the sun.
Develop the hue of the emulsion, never the alpha of individual features.
"""
from dialprint28 import *
import dialprint28 as base
from brises import wash as fade
from sunlace import fade as dissolve
from indicate import turn
def printcat(v,t,p,glow,alpha):
 if alpha<=.001:return
 s=sk.Paint();h=1.-glow
 # Warm highlights and the faint violet of the first darkroom lines.
 s.setColorFilter(sk.ColorFilters.Matrix([
   glow,0.,0.,0.,1.*h,0.,glow,0.,0.,.958*h,0.,0.,glow,0.,.886*h,0.,0.,0.,1.,0.]))
 with dissolve(v,alpha):
  v.c.saveLayer(None,s)
  portrait.kitten(v,p)
  v.end()
def answer(v,t,p,r,method,k):
 if method!=4 or t>=85.477:return ORIGINAL(v,t,p,r,method)
 z=r/500.;pt=complex(316.,272.-22.*S(p,-.1,1.899))
 sun=(pt-500.-500j)*z
 focus=lerp(sun,.0j,S(t,84.98,85.376))
 if k==1:
  u=S(t,84.938,85.362);q=S(t,84.927,85.234)
  a=S(t,84.96,85.30)
  outer=247.+634.*u;delta=161.+133.*sin(pi*u)
 elif k==2:
  u=S(t,84.929,85.285);q=S(t,84.91,85.197)
  a=S(t,84.941,85.247)
  outer=244.+467.*u;delta=158.+201.*sin(pi*u)
 elif k==3:
  u=S(t,84.953,85.353);q=S(t,84.936,85.263)
  a=S(t,84.963,85.241)
  outer=242.+502.*u;delta=181.+121.*sin(pi*u)
 elif k==4:
  u=S(t,84.957,85.452);q=S(t,84.938,85.27)
  a=S(t,84.982,85.326)
  outer=312.+521.*u;delta=214.+108.*sin(pi*u)
 elif k==5:
  u=S(t,84.947,85.413);q=S(t,84.922,85.257)
  a=S(t,84.967,85.281)
  outer=266.+595.*u;delta=217.+167.*sin(pi*u)
 elif k in (6,7,8,9,10):
  # While the dial traverses the screen, keep most of the ink pale.
  # The ear is just dark enough to read against the sun, and the last
  # quarter of the contrast comes in as the frame arrives.
  a1,b1,c1,d1,e1,f1=[
   (84.945,85.416,85.045,85.415,.18,85.392),
   (85.000,85.419,85.075,85.391,.254,85.377),
   (84.974,85.420,85.157,85.413,.251,85.416),
   (84.961,85.421,85.123,85.417,.163,85.427),
   (84.955,85.383,85.125,85.426,.217,85.421)][k-6]
  u=S(t,a1,b1);q=e1*S(t,84.925,85.041)+(1.-e1)*S(t,c1,d1)
  a=S(t,84.975,f1)
  outer=269.+512.*u;delta=195.+184.*sin(pi*u)
 else:raise ValueError(k)
 Rg=lerp(390.,r,S(t,84.97,85.172))
 with v.at():
  v.disc(.0,.0,Rg)
  if a>.0001:
   imprint=outer-delta<Rg+abs(focus) or a<1.
   if imprint:v.c.saveLayer(sk.Rect.MakeLTRB(-Rg-1.,-Rg-1.,Rg+1.,Rg+1.),None)
   with v.at(-r,-r,z):
    v.all(L)
    # Below a full exposure keep only the single clock-hand silhouette.
    if t<85.061:
     v.dot(*xy(dawn.tip(t)/z+500.+500j),143.*S(t,84.859,85.062),R)
    else:v.dot(*xy(pt),143.,R)
    portrait.cloud(v,785.-27.*p,119.,341.,C)
    with dissolve(v,1.):portrait.breakers(v,p)
   if imprint:
    mask(v,focus,outer-delta,outer,a)
    v.end()
  # One coat of ink over the entire cat. The watch hand fades behind
  # the ear before the eye opens, even at one-eighth of a frame.
  with v.at(-r,-r,z):
   mist=S(t,84.925,84.986)
   tint=q
   if k in (3,5):
    tint=.174*S(t,84.926,85.042)+.826*q
   printcat(v,t,p,tint,mist)
   v.star(486.,187.,16.*dawn.breath(p,.052,.35,.53),C,1.,.0,1.19)
def sit(k):
 dial.fit(1)
 dawn.proof=lambda v,t,p,r,m:answer(v,t,p,r,m,k)
def install():sit(1)
