"""One gaze comes to rest before the next is exposed.
Give the paper and the actors their own, independently timed mattes.
"""
from dataclasses import dataclass,replace
from paper import S,lerp, mix,res,C,sk
import corolla206 as m
import calico36 as c
import stitch_warmth as director
from calico36 import p,h,xy,spool,fade
@dataclass(frozen=True)
class Exchange:
 glass:str='G'
 start:float=7413.84
 end:float=7421.47
 travel:float=.09
 slack:float=.6
 core:float=.0
 pause:float=.0
 shade:float=.0
 press:float=.0
 dark:float=.0
 def trim(self,**kw):return replace(self,**kw)
a=Exchange()
studies={
 'O':None,'M':a,
 'N':a.trim(glass='H',start=7414.71,end=7421.53,travel=0.,slack=.0),
 'P':a.trim(glass='I',start=7414.36,end=7421.08,travel=.0,slack=-.6),
 'Q':a.trim(glass='J',start=7414.54,end=7421.88,slack=1.,travel=.06),
 'R':a.trim(glass='K',start=7414.2,end=7422.21,travel=.022,slack=.0),
 'S':a.trim(glass='L',start=7414.2,end=7421.47,travel=.035,slack=.0)}
studies.update({
 'T':a.trim(glass='J',start=7413.8,end=7421.25,travel=.051,core=1.),
 'U':a.trim(glass='H',start=7413.21,end=7420.89,travel=.028,core=1.),
 'V':a.trim(glass='I',start=7414.52,end=7421.23,travel=.041,core=1.),
 'W':a.trim(glass='L',start=7413.4,end=7421.25,travel=.049,core=1.),
 'X':a.trim(glass='K',start=7414.16,end=7421.34,travel=.0,core=1.),
 'Y':a.trim(glass='G',start=7413.68,end=7421.15,travel=.016,core=1.)})
b=a.trim(start=7412.05,end=7421.18,travel=.019,core=1.,shade=.68)
studies.update({
 'a':b.trim(glass='a'),
 'b':b.trim(glass='b',start=7412.33,end=7421.55,travel=.013,shade=.59),
 'c':b.trim(glass='c',start=7412.33,end=7421.54,travel=0.,shade=.86),
 'd':b.trim(glass='d',start=7412.17,end=7421.84,travel=.067,shade=.79),
 'e':b.trim(glass='e',start=7412.77,end=7421.57,travel=.047,shade=.713),
 'f':b.trim(glass='f',start=7411.69,end=7421.8,travel=.027,shade=.562)})
g=b.trim(start=7411.94,end=7420.81,travel=.029,core=1.,shade=.84,press=.81)
studies.update({
 'g':g.trim(glass='g'),
 'h':g.trim(glass='h',start=7412.48,end=7421.13,shade=.823,travel=.039),
 'i':g.trim(glass='i',start=7412.28,end=7421.04,press=1.,shade=.924,travel=.0),
 'j':g.trim(glass='j',start=7412.35,end=7421.06,press=1.,shade=.877,travel=.0),
 'k':g.trim(glass='k',start=7412.32,end=7421.02,press=.89,shade=.942,travel=.046),
 'l':g.trim(glass='l',start=7412.23,end=7420.97,press=.94,shade=.877,travel=.025)})
studies.update({
 'm':g.trim(glass='m',start=7412.18,end=7421.06,shade=.816,press=.478,travel=0.),
 'n':g.trim(glass='n',start=7412.33,end=7420.9,shade=.937,press=.627,travel=0.),
 'o':g.trim(glass='o',start=7412.2,end=7421.18,shade=.861,press=.343,travel=0.),
 'p':g.trim(glass='p',start=7412.56,end=7421.23,shade=.821,press=.327,travel=0.)})
tag='m'
def select(ch):
 global tag
 tag=ch
 m.select(studies[ch].glass if studies[ch] else 'O')
def scene(v,t):
 d=studies[tag]
 f=t*60.
 if not d or f<7410.75 or f>7430.:return c.field(v,t)
 q=c.chosen
 u=t-h.ZERO
 k=S(t,123.451,124.066)
 center=lerp(h.HOOP,1261.+559.j,k)
 r=lerp(h.RADIUS,479.+65.*res(t,p.ZERO,p.DAWN),k)
 v.all(mix(C,p.sky(t),S(t,123.373,123.995)))
 v.dot(*xy(center),r,C)
 if d.shade>0.:
  pigment=d.shade*S(f,7411.25,7419.77)*S(f,7429.66,7420.75)
  if pigment>.0001:
   if d.press>.001:
    with v.at():
     v.disc(*xy(center),r)
     sky=sk.Paint()
     sky.setAlphaf(pigment)
     warm=mix(0xffffd891,0xffffcb5e,d.press)
     clear=mix(0xffffd891,0xffffefdf,d.press)
     sky.setShader(sk.GradientShader.MakeLinear([(901.,959.),(1652.,120.)],[warm,0xffffdc94,clear],[0.,.53,1.]))
     v.c.drawPaint(sky)
   else:v.dot(*xy(center),r,0xffffd891,pigment)
 tail=1.-S(f,7412.,7424.34+q.card)
 card=1.-S(f,7414.72,7414.72+q.old)
 leave=S(f,d.start,d.end)
 drift=S(f,7412.,7426.)*d.travel
 base=1.-leave*d.core
 if base>.0001:
  with fade(v,base):
   if card>.0001:
    with fade(v,card):
     with v.at(*xy(center),r/h.RADIUS):
      v.c.translate(*xy(-h.HOOP))
      if tail>.0001:
       with fade(v,tail):spool.strand(v,t)
      h.hoop(v,u)
     m.flower(v,t,q,True)
   if leave<.99999:
    with fade(v,(1.-leave)/base):
     aim=lerp(center,1118.+706.j,drift)
     with v.at(*xy(aim),(r/h.RADIUS)*(1.-.35*drift)):
      v.c.translate(*xy(-h.HOOP))
      h.display(v,u)
 with fade(v,S(t,123.558,123.93)):p.lights(v,t)
 writing=1.-S(t,123.418,123.708)
 if writing>.0:
  with fade(v,writing):h.labels(v,u)
def install():
 m.install()
 director.stage=scene;select(tag)
