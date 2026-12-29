"""Today accompanies tomorrow. One boat travels through the two prints."""
from paper import *
from accordions import START
import straightsea as h
import seafold as w

def draw(v,t):
 import i_close
 v.all(C)
 q=1.-S(t,190.778,190.917)
 if q:i_close.borderframe(v,7,N,q)
 e=1.-S(t,190.855,191.092)
 if e:v.sing('both',1528,530,176,[U,N,N],'m900',1.05,3,6,how='rise',a=e,lead=(.164,.173,.178),amplitude=.68)
 w.tide(v,t)
 h.views(v,t)
 w.bow(v,t)
 letters(v)

def letters(v,a=1.):
 v.sing('today',456,159,157,N,'m900',1.21,0,2,how='rise',amplitude=.52,a=a)
 v.sing('today',959,175,99,N,'m650',1.21,2,4,how='bloom',a=a)
 v.sing('today',1464,159,157,R,'m900',1.21,4,6,how='rise',amplitude=.53,a=a)
 v.sing('today',960,539,111,N,'m800',1.15,6,9,True,how='bloom',a=a)
