"""One print turns, from the morning bell to the whale at dusk.
The exposed negative is a chronology of the first three minutes, without
the first set of words. See study/openhands/keepplace, summerprint and summerroll.
"""
from paper import *
import brighten as joy, lowtide as drop
from brises import wash

@lru_cache(1)
def reel():
 from laterprint104 import turn
 return turn()
@lru_cache(7)
def frame(index):
 encoded=sk.Data.MakeWithCopy(reel().read(str(index)))
 return sk.Image.MakeFromEncoded(encoded).makeRasterImage()

def layout(t):
 # Start small beside the cat; let the image open once its tail has cleared.
 e=1.-S(t,197.289,197.941)
 u=S(t,197.41,200.8)
 j=S(t,200.957,201.479)
 s=236.*(.693+.307*u)*(1.-e*.227)*(1.-j*.18)
 return 334.-e*109.+u*11.,664.+36.*e-42.*j,s,(-4.93-4.8*e+3.04*u)*(1.-.29*j)

def printcard(v,t):
 alpha=S(t,197.226,197.567)*(1.-S(t,201.136,201.429))
 if alpha<=.0:return
 x,y,s,r=layout(t)
 i=min(248,max(0,round((t-197.25)*60.)))
 with wash(v,alpha):
  with v.at(x,y,1.,r):
   v.sq(9.,9.,2.142*s,2.282*s,N,6.,.119)
   v.sq(.0,.0,2.142*s,2.282*s,C,3.)
   v.c.drawImageRect(frame(i),xywh(.0,-.068*s,1.993*s,1.993*s),sampler('best'))
   v.sq(.0,.0,2.142*s,2.282*s,N,3.,1.,5.1)
   v.sq(.0,-.068*s,1.994*s,1.993*s,N,.0,.827,1.68)
   v.line(-.905*s,1.037*s,.559*s,1.037*s,N,2.53)
   v.flower(.809*s,s*1.034,15.,R,C,-11.)

def letters(v,t):
 a=S(t,198.925,199.083)
 with v.at(338.,186.,.941):
  v.c.translate(-369.,-460.)
  if t<199.083:
   for j in range(3):
    v.sing('again',193.+185.*j,(455.,465.,448.)[j],(177.,157.,164.)[j],[R,N,N][j],'m900',1.13,
       j,j+1,how='rise',r=[4.,-2.,-6.][j],lead=.176,amplitude=.57,a=1.-a)
   u=S(t,198.061,198.677)
   if u:v.trace(shape((217.,588.),(246.,629.,375.,651.,471.,602.)),u,R,5.96)
   v.flower(495.,592.,26.*fly(t,198.605,.293),R,C,32.*(t-197.))
  else:drop.recede(v,t)
  if t>=199.035:drop.letters(v,t)

def develop(v,t):
 v.all(C)
 if t<199.083:joy.paint(v,t)
 else:drop.printface(v,t,False)
 letters(v,t)
 printcard(v,t)
