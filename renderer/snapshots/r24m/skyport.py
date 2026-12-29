"""The blue patch behind the girl becomes the bay beneath a kite.
The halo, two breakers and bank move on the same scene clock as the train."""
from paper import *
from graphics import cloud,wave
from moonwake import blend
import spunsugar as sp,upperbay as bay
def opening(t):
 a=S(t,39.078,39.835)
 x=386.+125.*a-19.*S(t,39.817,41.25)
 y=531.-10.*a
 r=lerp(444.+55.*(t-sp.FLOWER)/1.417,473.,a)
 return x,y,r
def change(t):
 ease=S(t,41.668,42.583)
 anticipation=S(t,41.379,41.975)
 return .037*anticipation+.963*ease

def window(t):
 x,y,r=opening(t)
 k=change(t)
 x+=S(t,39.245,39.933)*42.
 r+=16.*S(t,39.413,39.901)
 return x+(962.-x)*k,y+(540.-y)*k,r+744.*k
def vapour(t):
 X=t-39.68
 a,s=S(t,39.532,40.211),S(t,39.455,40.108)
 k=change(t)
 y=161.-305.*S(t,42.214,42.971)
 ax=621.-76.*X
 ax+=1081.*k
 bx=89.-62.*X-119.*S(t,41.172,42.227)-326.*S(t,42.215,42.967)
 return [(ax,y,(239.+243*k)*a,mix(L,C,k)),
  (bx,715.-116.*k-240.*S(t,42.415,42.965),(411.+143.*k)*s,L)]
def shore(v,t):
 k=change(t);a=S(t,39.553,40.226)
 if t<39.553 or t>=bay.END:return
 if 42.022<t<42.151 or 42.94<t<bay.END:
  return bay.marry(v,t,k,lambda:breakers(v,t,k,a))
 if t>=42.151:return bay.crest(v,t,k)
 breakers(v,t,k,a)
def breakers(v,t,k,a):
 height=1131.-284.*a+77.*k
 wave(v,t-41.773,height,lerp(35.,63.,k),1025.,mix(J,L,k),0.,334.)
 wave(v,t-41.773,height+54.,lerp(29.,53.,k),940.,mix(mix(L,U,S(k,.0,.59)),N,S(k,.43,1.)),0.,456.)
def setting(v,t):
 u=t-43.081
 if t>42.524:
  v.all(bay.color(u))
  shore(v,t)
 else:
  x,y,r=window(t)
  f=S(t,39.263,39.797)
  v.all(mix(C,L,S(t,41.546,42.342)))
  v.dot(x,y,r,L)
  if f>0.:
   with v.at():
    v.dot(x,y,r-27.*f,mix(L,U,f))
    v.disc(x,y,r-25.88*f)
    shore(v,t)
 # The thread disappears behind the near cloud as it falls loose.
 upper,lower=vapour(t)
 cloud(v,*upper)
def foreground(v,t):
 if t<43.143:cloud(v,*vapour(t)[1])
def letters(v,t):
 a=1.-S(t,41.573,41.822)
 if a>.0:
  with v.at(19.*S(t,41.498,41.85),-36.*S(t,41.591,41.885)):
   blend(v,a,typeface,t)

def typeface(v,t):
 if t<39.3:blend(v,1.-S(t,39.029,39.25),sp.newtype,t)
 with v.at(1464.,442.,1.074,-6.55):
  v.sing('forget',0.,-147.,124.,N,'m800',1.195,0,4,how='bloom')
  v.sing('forget',0.,76.,215.,[N,N,R],'m900',1.074,4,how='hit',amplitude=.48)
def sky(v,t):
 import kitewake,sugarloft,littlebreath
 if t>=44.731:
  v.all(bay.color(t-bay.U0))
  return
 setting(v,t)
 if t<39.92:sp.stars(v,t)
 if t<41.822:letters(v,t)
 if t<39.731:sugarloft.launch(v,t,kitewake.tow)
 else:
  w=sugarloft.puppy(v,t)
  if t<42.983:
   littlebreath.foam(v,t,w)
   kitewake.tow(v,t,w,None)
   littlebreath.stream(v,t,w)
  w.draw()
 foreground(v,t)
