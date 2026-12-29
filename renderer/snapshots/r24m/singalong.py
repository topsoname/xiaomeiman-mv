"""One photographer, two sightings of a dog. Repeated beats let
a leaf stand in for a star. The foreground print has no station labels."""
from shibainu import *
import saltwind as wind
from breezy import T0,CLICK
def paper(v,u,loose=False):
 from prints import pawseal
 # A level horizon within a slightly turned photograph. Its frame is
 # held once placed, so that the eyes and paw are the moving accents.
 k=767./720.
 r=-4.72-1.91*(1.-S(u,-.21,.513))
 with v.at(525.-18.*(1.-S(u,-.172,.58)),496.,k,r):
  for x,z,a in ((14.,23.,.065),(8.,14.,.108)):
   v.sq(x,42.+z,804.,888.,D,4.,a)
  v.sq(.0,42.,804.,888.,C,3.)
  v.sq(.0,42.,804.,888.,N,3.,1.,4.17)
  age=wind.exposure(u)
  # The album keeps the intact exposure. The moving view can hand its leaf
  # to a separate plane without leaving a second copy over the puppy.
  if age>=CLICK and not loose:wind.impression(v)
  else:wind.inside(v,age,loose)
  v.sq(.0,.0,720.,720.,N,0.,1.,2.86)
  for sign in (-1,1):v.line(sign*53.,421.,sign*323.,421.,N,2.2)
  pawseal(v,.0,425.,30.,-9.,R)
def first(v,u):
 z=arrive(v.t,60.59,.386)
 v.sing('pup',1269.,329.,159.,N,'m900',1.108,0,2,r=-5.4,how='bloom',amplitude=.75,lead=.19)
 v.flower(1495.,270.,39.*z,R,C,-25.+36.*z)
def words(v,u):
 for j,cc in enumerate([N,N,N,0xfff14934]):
  h=171.+11.*(j==3)
  p=1416.+192.*(j-1.5)
  v.sing('pup',p,568.-12.*(j==3),h,cc,'m900',1.08,j+2,j+3,
         r=.0 if j<3 else -6.,how='rise' if j<3 else 'hit',
         amplitude=.56 if j<3 else .43,lead=.192 if j<3 else .206)
 f=arrive(u,.823,1.525)
 q=shape((1116.,756.),(1319.,810.,1567.,792.,1729.,730.))
 if f>0.:
  v.trace(q,f,R,4.3)
  v.dot(1115.,755.,8.7*f,R)
def daylight(v,u):
 v.all(C)
 paper(v,u)
 first(v,u)
 words(v,u)
