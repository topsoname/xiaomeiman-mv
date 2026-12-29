"""Keep the title legible. The drops stay whole as the two small ones
form the ends of a line and the third opens into a printed flower."""
from paper import *
from indicate import xy,turn
from sunlace import fade
import sunlace
import droplets
import e_days as days
from stitch_stage import mount
START=107.486
FOCUS=107.811
END=110.888
def medallion(t):
 u=t-FOCUS
 r=456.+8.*res(t,FOCUS,END)
 x=1381.+13.*sin(2.*u)
 return x,r
def shift(v,t):
 # Only tiny pinpricks behind the incoming lettering.
 a=1.-S(t,107.608,107.963)
 if a>.001:
  with fade(v,a):days.glints(v,960,522,1802,979,17,R,6,1.58)
def disk(t,i):
 u=t-droplets.DOWN
 return complex(448.+512.*i,544.+44.*cos(4.*u-1.3*i)),(-14.+i*13.+4.*cos(5.*u-1.5*i))
def parcel(t,i):
 pos,ang=disk(t,i)
 q=S(t,107.582+.041*i,108.049+.058*i)
 p=S(t,107.593+.039*i,108.014+.051*i)
 a=sin(pi*q)
 dst=complex(202.+582.*i,816.)
 z=lerp(pos,dst,q)+complex((-45. if not i else -14.)*a,-36.*a)
 rad=lerp(216.,5.8+19.2*i,p)+4.8*event(t,107.521+i*.041,.141)
 return z,rad,ang-16.*q-4.*a,q
def lettering(v,t,i,z,r,ang,alpha,outline=1.,body=1.):
 co=(N,R,U)[i]
 with v.at(*xy(z),r/216.,ang):
  if body>0.:v.dot(.0,.0,216.,co,body)
  if alpha>.001:
   v.arc(.0,.0,191.,209.,23.,C,14.,alpha)
   v.dot(-93.,-165.,9.,C,alpha)
   v.char(Q['collect'][0][6+i],0.,0.,223.,C,'m900',alpha)
  if outline>.001:v.arc(.0,.0,233.,-45.,136.,co,3.,.8*outline)
 u=t-droplets.DOWN;f=t-Q['collect'][1][6+i]
 if outline>.0001:
  if i!=1:
   v.star(z.real-142.*r/216.,z.imag+213.*r/216.,45.*r/216.,co,outline,f*34.)
   v.flower(z.real+179.*r/216.,z.imag-193.*r/216.,63.*r/216.,co,C,f*44.,outline)
  else:v.flower(z.real,z.imag+288.*r/216.,59.*r/216.,co,C,50.*u,outline)
def ribbon(v,t):
 if t>=108.69:
  v.line(202,816,784,816,N,2.4)
  v.dot(202.,816.,5.8,N)
  v.flower(784,816,25.,R,C,117.+38.*(t-108.107))
  return
 ends=[parcel(t,i)for i in range(2)]
 a,b=[p[0]for p in ends];dist=b-a
 # A sag under gravity. The knot comes to rest before the thread.
 tension=S(t,107.815,108.115)
 if tension>.0001:
  sag=61.*(1.-S(t,107.858,108.297))-9.*event(t,108.115,.304)+2.73*event(t,108.358,.27)
  v.curve([xy(a),(*xy(a+.28*dist+1j*sag),*xy(a+.69*dist+1j*.8*sag),*xy(b))],N,2.4,tension)
 for i,(z,r,angle,q)in enumerate(ends):
  petal=S(t,107.895,108.117)if i else 0.
  lettering(v,t,i,z,r*(1.-.69*petal),angle,1.-S(q,.47,.9),1.-S(q,.28,.78),1.)
  if petal>0.:
   k=(.411+.589*petal)+.184*event(t,108.014,.279)
   v.flower(*xy(z),r*k,R,C,117.+38.*(t-108.107)-38.*(1.-petal),petal)
def branches(v,t,x,r):
 u=t-FOCUS
 with v.at(x,518.,r/500.,7.*u):
  for i in range(18):
   # Open the leaves in small pairs from the top. Never cut a petal at the frame.
   offset=abs((20.*i+90.+180.)%360.-180.)/180.
   at=107.793+.161*offset
   appear=S(t,at,at+.274)
   if appear<.001:continue
   bud=S(t,at+.035,at+.393)
   wave=event(t,at+.203,.359)
   reach=bud+.064*wave
   angle=(1.-bud)*(-24. if i%2 else -8.)+3.3*wave
   with v.at(0.,0.,1.,i*20.):
    shy=S(t,110.081,110.331) if i==8 else .0
    edge=lerp(283.,395.,appear)
    v.line(277.,.0,lerp(edge,278.,shy),.0,N,5.,appear*(1.-shy))
    v.star(lerp(277.,335.-52.*shy,appear),0.,(13.+10.*sin(u*4.+i))*bud*(1.-shy),N)
    if i%2==0:
     if i!=8 or t<sunlace.LIFT:
      v.flower(lerp(283.,443.,reach),0.,(69.+7.*sin(u*3.+i))*reach,
               R if i%4 else U,C,i*15.+u*37.+angle)
    else:
     days.leaf(v,lerp(284.,397.,reach),6.,159.*reach,21.*sin(u*2.+i)+angle,N,C,.81)
     v.dot(lerp(283.,475.,reach),-38.*reach,10.*bud*(1.-S(t,110.089,110.209)if i==9 else 1.),R)
    v.dot(lerp(282.,300.,appear),38.*appear,10.*bud,R if i%2 else U)
def samples(t):
 if 107.548<t<108.504:return (5 if 107.684<t<108.117 else 3,.202)
def dial(v,t,x,r):
 u=t-FOCUS
 src,ang=disk(t,2)
 k=S(t,107.65,108.071)
 edge=S(t,107.718,107.981)
 z=lerp(src,x+518.j,k)
 w=lerp(216.,282.*r/500.,k)
 focus=S(t,107.759,108.056)
 # Early top petals unroll. They stay registered on the same moving rim.
 extra=.126*event(t,107.516,.833)
 with v.at(.0,z.imag-518.):
  branches(v,t+extra,z.real,w*500./282.)
 with v.at(*xy(z),w/216.,ang*(1.-edge)):
  v.dot(.0,.0,216.,mix(U,C,focus))
 if t<107.866:
  lettering(v,t,2,z,w,ang,1.-S(t,107.686,107.866),1.-S(t,107.644,107.848),.0)
 if edge>.0:
  with v.at(*xy(z),w/282.,7.*u):
   v.dot(.0,.0,282,N,edge,5)
   v.dot(.0,.0,266,R,S(t,107.799,108.104),2)
   for i in range(10):
    v.arc(.0,.0,247.,36.*i-23.*u,24.*edge,U,5.,edge)
def dawn(v,t,x):
 u=t-sunlace.ZERO
 z,r,angle=sunlace.position(t,x)
 a=S(t,110.229,110.83)
 wash=S(t,110.253,110.557)
 v.all(mix(C,P,S(t,110.307,110.812)),wash)
 if a>.001:
  q=z-sunlace.MAIN.sun(u)*a
  with v.at(*xy(q),a):
   v.c.translate(*xy(-sunlace.SITE))
   sunlace.aperture(v,u,light=False)
 sunlace.seed(v,t,x)
def fan(v):
 t=v.t;u=t-FOCUS
 p=res(t,FOCUS,END)
 x,r=medallion(t)
 v.all(C)
 shift(v,t)
 ribbon(v,t)
 dial(v,t,x,r)
 v.sing('pattern',393,381,112,N,'m700',1.19,0,2,how='bloom')
 v.sing('pattern',446,609,203,[R,R],'m900',1.08,2,4,how='bloom')
 v.sing('pattern',748,634,96,N,'m700',1,4,5,how='rise')
 v.sing('pattern',x,522,160,N,'m900',1.07,5,how='pop',r=-10+8*p)
 v.star(x+66,658,33*arrive(u,1.4,.41),R,1,tau*u)
 v.star(x-62,392,23*arrive(u,1.28,.32),U,1,tau*u)
 if t>=sunlace.LIFT:
  off=(r-(463.+17.*p))*.886*cos(radians(160.+7.*u))
  dawn(v,t,x+off)
def install():mount('bloom',START,END,fan,samples)
