"""Let each bark finish before the light reaches the leaf. Keep the response of
the puppy, trail and the next word independent of the main line."""
from paper import *
from copy import copy

def slide(v,t,delay):
 import turnleaf as tr
 u=t-tr.printday.T0
 if t<=62.511 or t>=62.952:
  return _right(v,t)
 # The final accent carries the darker red of the leaf lettering
 # through the release, even across the exposure boundary.
 def script():
  p=copy(v)
  def sing(key,x,y,h,c,*rest,**kw):
   if key=='pup' and rest[2]==5:
    c=mix(0xfff14934,0xffd62d23,S(v.t,62.049,62.818))
   return v.sing(key,x,y,h,c,*rest,**kw)
  p.sing=sing
  return tr.printday.words(p,u)
 a0=62.511+delay
 if t<=a0:return script()
 dt=62.511+(t-a0)*1.25
 if dt>=62.821:return
 k=S(dt,62.511,62.816)
 z=lerp(948.,2493.,k)
 a=1.-S(dt,62.561,62.821)
 p=sk.Paint(BlendMode=sk.BlendMode.kDstIn)
 p.setShader(sk.GradientShader.MakeLinear([(z-914.,553.),(z,494.)],[0x00ffffff,WH],[.0,1.]))
 v.c.saveLayer(None,pm(WH,a))
 script()
 v.c.drawPaint(p);v.end()

def pulse(v,u,delay):
 # Let the top row disappear in time for the next line.
 t=v.t
 if t<=143.588 or t>144:return _words(v,u)
 p=copy(v)
 def upper(key,x,y,h,c,*args,**kw):
  if key!='dpup' or args[2]==0:return v.sing(key,x,y,h,c,*args,**kw)
 p.sing=upper
 _words(p,u)
 for j in range(4):
  lag=delay*(1.07-j*.057)
  alpha=1.-S(t-lag,143.593+.017*j,143.732+.014*j)
  if alpha<=.0:continue
  x=1411.+192.*(j-1.5)
  v.sing('dpup',x,566.-12.*(j==3)+14.*(1.-alpha),171.+11.*(j==3),C if j!=3 else P,'m900',1.08,
        j+2,j+3,r=.0 if j<3 else -6.,how='rise' if j<3 else 'hit',a=alpha,
        amplitude=.56 if j<3 else .312,lead=.192 if j<3 else .239)

def align(v,key,x,y,h,c=N,style='m900',gap=1.04,start=0,stop=None,*args,**kw):
 # Front of the accent blooms a little earlier without anticipating
 # the vocal onset or bringing the dog's movement forward.
 if start==5 and key in ('pup','dpup') and 'lead' in kw:
  t=v.t-Q[key][1][5]+kw['lead']
  if 0<t<.135:
   kw["a"]=kw.get("a",1.)*S(t,0.,.105)/S(t,0.,.135)
 return _sing(v,key,x,y,h,c,style,gap,start,stop,*args,**kw)
def bridge(a=.074,b=.031):
 global _right,_words,_sing
 import turnleaf,prismdog
 _right=turnleaf.right
 _sing=Paper.sing
 Paper.sing=align
 _words=prismdog.words
 turnleaf.right=lambda v,t:slide(v,t,a)
 prismdog.words=lambda v,u:pulse(v,u,b)
def install():
 if Paper.sing is align:return
 bridge()
