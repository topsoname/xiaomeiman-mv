"""A flower waits at the top of the sky as the whale dives and the girl
swims into its wake. Song time relative to the outgoing answer at 169.39."""
from paper import *
from voyage_whale import Whale
CUT=169.39
FIRST=-1.19
LAST=.581
def glide(v,u):
 import voyage as sea
 t=u+3.25
 q=sea.swim_pose(v,t)
 begin=-1.144
 m=S(u,begin,.551);p=sat(t/3.25)
 x,y=q.xy
 # Continuous displacement, including continuation of the fifth power
 # beyond p=1. The flukes follow the nose a fraction later.
 roll=30-32*S(p,.06,1)
 roll+=-7.05*event(u,begin,1.212)+6.34*S(u,-.347,.402)
 extension=max(u,0.)
 x-=227.*S(u,begin+.098,.232)+extension*(419.*5./3.25)
 y+=960.*m
 size=q.scale+.113*m+extension*(.47*5./3.25)
 return Whale(v,x,y,size,t*.70+.02,-16+35*sc(p),-7-8*sin(pi*t/3.25),roll,1620,scull=q.scull)
def portrait(u):
 from offering import reach
 tr,tip,fl,arm=reach(u)
 x,y,h,a=tr
 if u<0:
  # Match her incoming arc in scale and speed, extending the head turn
  # before the start of the syllable without stretching the hand.
  y+=(-191.*3/1.872-27./2.4)*u
  h+=277.*u/2.4
 m=1.-S(u,-.277,.524)
 y+=10.*m
 x+=18.*m
 return arm,(x,y,h,a)
def outgoing(v,u):
 a=1.-S(u,-.398,-.154)
 if a<=0.:return
 p=sat(1+u/3.25)
 v.sing('danswer',1578+22*p,251,224,C,'m900',start=9,stop=10,how='rise',lead=.139,amplitude=.78,a=a)
 v.sing('danswer',1701-12*p,549,224,P,'m900',start=10,how='rise',lead=.15,amplitude=.78,a=a)
def glow(v,u):
 import voyage,offering
 # Expose the profile and the moon together. A backlight brought up
 # separately reads like a transparent face.
 power=S(u,-.208,.212)
 if power<=0:return
 if power<1:v.c.saveLayerAlpha(None,round(255.*power))
 p=u/2.4
 r=401.+86.*p
 x=1412.-54.*p
 y=588.-177.*p+64.*(1.-S(u,-.578,.487))
 voyage.moon(v,x,y,r,u,.72,26.)
 offering.cel(v,*portrait(u))
 if power<1:v.end()
def sky(v,u):
 import voyage,pollen
 p=sat(u/2.4)
 bg=mix(voyage.DEEP,U,.52+sc(p)*.48)
 if u<0.:bg=mix(D,mix(voyage.DEEP,U,.52),S(1.+u/3.25,.45,1))
 v.all(bg)
 z=1.-S(u,-.474,.19)
 if z>0.:
  b=3.25+u
  voyage.night(v,b,-156*(b/3.25),126*(b/3.25),amount=z,avoid=((1399,89,1850,734),))
 if z<1.:
  if z>0.:v.c.saveLayerAlpha(None,round(255*(1.-z)))
  pollen.constellation(v,u,p,((151,231,808,839),))
  if z>0.:v.end()
def cross(v,u):
 import voyage,offering,breathingsea
 if u<-.54:
  from soundings import Channel
  c=Channel(v.t)
  c.above(v);c.shore(v)
 else:sky(v,u)
 glow(v,u)
 if u<.54:glide(v,u).draw()
 outgoing(v,u)
 if u<0.:
  breathingsea.breeze(v,u+3.25)
  f,r,h=breathingsea.flower(u+3.25)
  voyage.blossom(v,f.real,f.imag,r,h)
 else:
  tr,tip,fl,arm=offering.reach(u)
  offering.petal(v,u,tip,fl)
 v.sing('believe',316.,325.,109.,C,'m650',1.177,stop=2,how='rise',amplitude=.683)
