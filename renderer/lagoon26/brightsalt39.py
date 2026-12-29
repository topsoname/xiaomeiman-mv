"""Carry the carriage shadow into the daylight eye. Projection and colour
are independent so the train and moon can retain their respective lights."""
from paper import *
import sienna39 as live,saltshade39 as sea
import eyelid as eye, rested as arc
track=('SailGlass01','b6d87e7d501417742f31943bc03ac8bf34c76d796fa396d58680d9784ebdd1f7')

base=sea.Print(body=.164,base=.105,spread=1.02,hair=.097,amber=.148,guide=1.13,soften=2.81,depth=.86,ink=0xff644c60,cap=.636,multiply=True)
labs={
'A':base,
'B':base.copy(body=.167,base=.104,spread=1.071,guide=1.04,ink=0xff4d6091,amber=.154),
'C':base.copy(body=.197,base=.119,hair=.14,guide=.89,ink=0xff625d7c,amber=.196),
'D':base.copy(body=.183,base=.112,hair=.131,guide=1.055,ink=0xff556491,amber=.185),
}
edition='B'

def cast(v,low,c):
 t=v.t
 k=S(60.*t,3004.04,3010.51)*(1.-S(60.*t,3087.2,3104.8))*S(1.-c,.018,.211)
 if k<.0001:return
 d,g,a=live.pose(t)
 assert abs(c-d.c)<1.e-5,(t,c,d.c)
 rim=shape(tuple(g.k[0]),g.letter(),a.letter(False),())
 s=labs[edition]
 with v.at():
  v.clipshape(rim)
  sea.bounce(v,a,d,k,s)
  sea.rim(v,t,d,k,s,track)

def install():
 if getattr(arc,'_brightsalt39',False):return
 live.install()
 lower=eye.lowerlid
 below=arc.under
 def window(v,g,c,ink,co=1.):
  cast(v,g,c)
  return lower(v,g,c,ink,co)
 def view(v,g,c,k):
  cast(v,g,c)
  return below(v,g,c,k)
 eye.lowerlid=window
 arc.under=view
 arc._brightsalt39=True
