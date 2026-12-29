"""The star the lighthouse sent out. A small arc holds the puppy's
weight. It is also the line on which leaves will grow in the next cut."""
from night import *
from littlewish import actor,sit,screen,jewel,radius,glint,breath,DUSK,GOLD,START
from shibainu import xy,turn,unit
from dataclasses import replace

SKY=0xff1b305e
STRING=0xff7395e1
PUP=replace(DUSK,back=0xff4d74d5,face=0xfffff3dd,inner=0xffff9a79)
def position(x):
 return 960.-(x-492.)**2/4162.
def moonbow(v,u):
 # Strong colour on top, a thin quieter horizon below the four toes.
 v.dot(486.,546.,510.,SKY)
 pts=[(x,position(x))for x in range(-71,973,11)]
 q=shape(*pts,(1169.,855.,1536.,913.,2011.,774.))
 floor=shape(*pts,(1169.,855.,1536.,913.,2011.,774.),(2011.,1201.),(-125.,1201.),())
 v.path(floor,0xff203769)
 v.curve([(-63.,996.),(411.,1029.,852.,889.,1097.,992.),
             (1386.,1121.,1680.,923.,1986.,933.),(1986.,1298.),(-63.,1298.),()],0xff192b55)
 v.path(q,STRING,3.7)
 for j,x in enumerate([52.,201.,741.,817.,953.]):
  z=12.+6.*cos(5.14*u+j)
  v.star(x,position(x),z,C if j%2 else P,1.,-.8,1.32)
  v.dot(x-34.,position(x-34.),3.3,C)
  v.dot(x+31.,position(x+31.),3.1,P)
@lru_cache(1)
def background():
 # Outside the entire swept silhouette. Unconnected pinpricks on top
 # of an ear make it look as if a star has broken off the line.
 pts=[]
 rng=rseed(1243)
 for j in range(323):
  x=rng.uniform(12.,1906.)
  y=rng.uniform(14.,1068.)
  rad=rng.uniform(1.4,4.)
  if 1074.<x<1861. and 135.<y<821.:continue
  if x<955. and 72.<y<996.:continue
  if 858.<x<1091. and y<443.:continue
  if 45.<x<761. and y<155.:continue
  if 6.<x<1770. and 782.<y<967.:continue
  if any((a-x)**2+(b-y)**2<52.**2 for a,b,*_ in pts):continue
  pts.append((x,y,rad,rng.uniform(1.6,3.11),rng.uniform(.0,6.3)))
 pts.extend(((493.,58.,3.1,2.97,.31),(354.,78.,2.1,2.62,1.7),
   (648.,97.,3.,2.56,.67),(746.,182.,3.2,2.11,1.56),
   (74.,136.,2.71,2.3,1.1),(36.,518.,3.4,1.3,.73),
   (819.,628.,3.5,2.2,1.1),(701.,743.,3.3,2.6,2.1),
   (720.,809.,1.95,1.83,1.2),(908.,604.,2.4,1.92,4.4),
   (137.,348.,1.83,2.1,4.5),(232.,367.,2.53,1.66,4.2)))
 return tuple(pts)
def starsong(v,u):
 for x,y,r,k,j in background():
  a=.48+.22*sin(k*u+j)
  v.dot(x,y,r,C,a)
 for j,(x,y)in enumerate(((1806.,190.),(1581.,1016.),(1204.,91.),(811.,782.))):
  g=cos(3.62*u-.85*j)
  v.star(x,y,13.+4.*g,C,.616+.31*g,.0,1.33)
 pts=(87.+746.j,81.+429.j,181.+278.j,147.+169.j,217.+86.j,284.+183.j,181.+278.j)
 for j,pt in enumerate(pts):
  if j>0:v.line(*xy(pts[j-1]),*xy(pt),L,2.26,.72)
  g=sin(5.34*u-.96*j)
  if j==len(pts)-1:continue
  if j%2==0:v.star(*xy(pt),15.2+4.9*g,C,1.,-6.*g,1.18)
  else:v.dot(*xy(pt),5.+1.1*g,GOLD)
def lightbeam(v,s,u):
 # A single note guides the eye from the wag to the pendant. The
 # endpoints are attached to the curl, back and collar respectively.
 a=screen(s.flag(865.,539.))
 b=screen(s.body(993.,620.))
 c=screen(s.body(1095.,586.))
 theta=5.*sin(5.4*u)+1.6*s.g.roll
 d=screen(s.star+turn(theta)*(38.j))
 qs=[d,c,b,a]
 for j,q in enumerate(qs):
  if j==0:continue
  f=S(u,1.4+.139*(j-1),1.561+.139*(j-1))
  if f<=.0001:break
  z=qs[j-1]
  end=lerp(z,q,f)
  if j==1:
   z+=unit(q-z)*23.
   end=lerp(z,q,f)
   v.line(*xy(z),*xy(end),0xff304c93,3.,.82)
  v.line(*xy(z),*xy(end),C,1.99,.84)
  if j in(3,1):v.star(*xy(end),(14.+4.5*sin(5.*u-2.*j))*S(f,.14,.86),C,1.,8.,1.14)
  else:v.dot(*xy(end),5.9*f,P)
def sparks(v,u,s,p):
 # A light pressure pulse, with a short follow-through.
 z=jewel(u)
 c=breath(u,1.364,1.491,1.765)
 if c>.0:
  for h,l in ((-53.,26.),(-33.,33.),(-14.,23.)):
   a=turn(h)
   q=z+(48.+29.*S(u,1.384,1.797))*a
   v.line(*xy(q),*xy(q+l*a*c),P,6.3*c)
 b=breath(u,2.081,2.217,2.496)
 if b>.0:
  q=screen(s.face.nose)+44.+35.j
  heads(v,*xy(q),122.,GOLD,-16.,b,8.2)
def words(v,u):
 # Let the two rows take turns. The upper words are gone before the
 # first tree character arrives. "Bark" remains for the sustained vowel.
 t=v.t
 top=1.-S(t,143.461,143.68)
 if top>.0:
  v.sing('dpup',1256.,331.-15.*(1.-top),159.,C,'m900',1.108,0,2,r=-5.4,
        how='bloom',amplitude=.75,lead=.19,a=top)
  z=arrive(u,.398,.389)
  v.star(1488.,271.,39.*z*top,P,top,-22.+45.*z,1.17)
 for j in range(4):
  alpha=1.-S(t,143.593+.017*j,143.732+.014*j)
  if alpha<=.0:continue
  x=1411.+192.*(j-1.5)
  v.sing('dpup',x,566.-12.*(j==3)+14.*(1.-alpha),171.+11.*(j==3),C if j!=3 else P,'m900',1.08,
        j+2,j+3,r=.0 if j<3 else -6.,how='rise' if j<3 else 'hit',a=alpha,
        amplitude=.56 if j<3 else .312,lead=.192 if j<3 else .239)
 f=arrive(u,.721,1.525)
 q=shape((1107.,756.),(1319.,810.,1567.,792.,1728.,730.))
 k=1.-S(t,143.512,143.958)
 v.trace(q,f,P,4.3,k)
 if f>0. and k>.001:
  v.dot(1107.,756.,8.7*f,P,k)
  star=sk.PathMeasure(q,False)
  end=star.getPosTan(f*star.getLength())[0]
  v.star(*tuple(end),22.*S(u,.844,2.177)*k,R,k,13.*u,1.17)
def howl(v,u,model=PUP,detail=1):
 v.all(D)
 s,p=actor(u,model)
 moonbow(v,u)
 starsong(v,u)
 sit(v,s,p)
 if detail>0:lightbeam(v,s,u)
 sparks(v,u,s,p)
 glint(v,u)
 words(v,u)
