"""Two syllables on a yielding baseline, timed to the ferry's return."""
from paper import *
from pounce import LAND
HITS=(LAND,Q['weight'][1][7]-176.42)
RED=0xffdb402d
def fall(t,h,d,omega=22.61,loss=11.63):
 # Free fall until contact, then a damped line starting with the
 # same velocity. Spelling and character size remain rigid throughout.
 if t<=0:return h*(sat(1.+t/d)**2-1.)
 return (2.*h/d)*sin(omega*t)*exp(-loss*t)/omega
def wobble(t):
 if t<=0:return .0
 return exp(-8.17*t)*sin(20.667*t)
def value(t,i):
 start=HITS[i]
 u=t-start
 lead=(.178,.215)[i]
 x=(432.,661.)[i]
 y=699.+fall(u,(18.51,20.8)[i],lead)
 if i==0:y+=4.32*wobble(t-HITS[1]-.021)
 start_sway=(1.-S(u,-lead,.005))
 r=(-5.66+9.81*i)*start_sway
 return x,y,r
def under(v,t,opacity=1.):
 if t<HITS[0]-.196:return
 def base(u):
  return sum((10.7*wobble(t-hit-.066*abs(u-i))+5.33*S(t,hit,hit+.062)) *exp(-1.41*(u-i)**2) for i,hit in enumerate(HITS))
 k=out((t-HITS[0]+.137)/.374)
 if not k:return
 z=out((t-HITS[1]+.216)/.346)
 a=-k*.71
 b=k*.758+z*1.01
 p=[]
 for i in range(41):
  u=lerp(a,b,i/40.)
  x=432.+229.*u
  y=808.+base(u)
  p.append((x,y))
 v.poly(p,N,4.32,opacity)
 for i in (0,-1):v.dot(*p[i],5.26*k,N,opacity)
def title(v,t,opacity,red):
 v.sing('weight',490.,268.,147.,N,'m900',1.09,stop=4,how='track',lead=.168,amplitude=.606,a=opacity)
 v.sing('weight',352.,481.,112.,N,'m650',1.12,start=4,stop=6,how='rise',lead=.168,amplitude=.61,a=opacity)
 under(v,t,red)
 for i in range(2):
  x,y,r=value(t,i)
  lead=(.178,.215)[i]
  v.sing('weight',x,y,213.,RED,'m900',start=6+i,stop=7+i,how='fixed',
         a=red,r=r,lead=lead)

def words(v,t):
 a=S(t,3.104,2.985)
 red=S(t,3.179,3.086)
 if red<=.001:return
 with v.at(-6.7*(1.-red),0.):
  title(v,t,a,red)

def opening(u):
 # Sun and girl share a plane. Their upper edge clears the print
 # first while the shoes are still hidden behind the boat.
 s=S(u,-.195,.244)
 step=S(u,-.18,.174)
 x=lerp(1384.,961.,step)-12.68*event(u,.122,.429)
 y=lerp(617.,526.,s)-101.*event(u,-.168,.416)
 z=lerp(.393,1.,s)
 roll=lerp(10.5,.0,s)-3.67*event(u,-.109,.506)
 return x,y,z,roll
