"""Two lines at the window. Let the sea breathe under one continuous
shot. A smaller silhouette pads along the near edge of the sill."""
from paper import *
from sunroad import Bay,scenery
from graphics import trail
from moonwake import blend
from indicate import keys,xy
import baypose,lantern
from windowcat import visitor

def hands(v,t):
 ink,small,dot=N,C,C
 u=t-20.
 turn=19.06+u
 # Begin at an airy ten and ten. A single thin sweep is the only
 # continuous movement after the numbers have seated themselves.
 for j,(a,dist,c,w) in enumerate([(-145.+turn/120.,137.,ink,25.),(-30.+turn/10.,189.,ink,19.),(6.*turn-90.,267.,small,6.8)]):
  f=S(t,20.193+j*.073,20.802+j*.083)
  if f<.0001:continue
  end=dist*f
  v.line(*pt(.0,.0,(51. if j==2 else 13.)*f,a+180.),*pt(.0,.0,end,a),c,w*S(f,.0,.35))
 h=S(t,20.133,20.461)
 if h>.0:v.flower(.0,.0,42.5*h,dot,R,-6.+20.*(1.-h))

def dial(v,t,x,y,r,pulse=1.):
 # The red glass stays in the same place as the sun.
 with v.at(x,y,r/360.):
  v.dot(.0,.0,360.,R)
  if t<=19.741 or pulse<=0.:return
  frame=S(t,19.741,20.497)*pulse
  ring=S(t,19.932,20.59)*pulse
  main=mark=num=C
  v.dot(.0,.0,355.,C,frame,5.)
  v.dot(.0,.0,342.,C,frame,2.2)
  v.dot(.0,.0,374.,R,ring,3.)
  for j in range(60):
   ma=j%5==0
   s=min(j,60-j)/30.
   f=S(t,19.795+.591*s,20.275+.638*s)
   if f<.0001:continue
   a=j*6.-90.
   h,w=((36.,8.16) if ma else (16.7,3.763))
   v.line(*pt(.0,.0,317.-f*h,a),*pt(.0,.0,317.,a),main if ma else mark,w*(.692+.308*f),S(f,.0,.482))
  for j,(x,y,n) in enumerate(((0.,-1.,'12'),(1.,0.,'3'),(-1.,0.,'9'),(0.,1.,'6'))):
   f=S(t,20.104+.128*j,20.542+.128*j)
   if f>.0:
    v.latin(n,x*(230.+11.*(1.-f)),y*(230.+11.*(1.-f)),63.*(.848+.152*f),num,'monob',-.043,f)
  hands(v,t)

def late(v,t):
 v.sing('wish',910.,434.,151.,[0xffdf4435,N,N],'m900',1.086,3,how='bloom',lead=.178,amplitude=.55)
 mark=keys(t,((18.377,.0,.0),(18.81,.309,.951),(19.11,.666,1.014),(19.426,.855,.64),(19.821,1.,.0)))
 if mark>0.:trail(v,[(682.,573.),(796.,553.,903.,604.,1025.,571.),
               (1101.,554.,1068.,515.,1047.,557.),(1024.,603.,1096.,611.,1159.,551.)],0xffdf4435,4.9,mark)
def words(v,t):
 if t<17.4:return
 if t<20.476:blend(v,1.-S(t,19.924,20.476),late,t)
 if t<19.93:
  v.sing('wish',902.,249.,91.,N,'m700',1.194,0,3,how='rise',amplitude=.542,lead=.168)
  return
 x=820.
 sz=102.
 for j,i in enumerate((0,2,3)):
  x0=902.+(j-1)*91.*1.194
  x1=x+(i-1.5)*sz*1.136
  l=S(t,19.997+.036*j,20.837+.021*j)
  k=event(t,Q['rush'][1][i]-.14,.363)
  v.sing('rush',lerp(x0,x1,l),249.+34.*l-4.6*k,lerp(91.,sz,l)+1.52*k,
         N,'m700',1.,i,i+1,how='hold',base=1.)
 v.sing('rush',x-.5*sz*1.136,283.,sz,N,'m700',1.,1,2,how='rise',lead=.175,amplitude=.55)
 v.sing('rush',x+7.,481.,155.,[N,N,0xffdf4435],'m900',1.071,4,how='bloom',amplitude=.7,lead=.171)

def seat(t):
 if t<18.:return keys(t,((16.311,-837.,481.),(16.693,-586.,621.),(17.352,-163.,588.),(17.934,.0,.0)))
 return -152.*S(t,19.632,20.893)
def woman(v,t,x):
 mag=.614-.032*x/600.
 with v.at(469.+x,947.1,-mag,.0,mag):
  v.c.translate(-504.,-1013.)
  baypose.lady().act(v,baypose.scene(t))
def balcony(v,t,dy=.0):
 if t<=16.277:return
 # The arms rest on the back edge. The camera sees the walkway
 # in front, so feet never cross her elbows even at full stride.
 with v.at(.0,dy+223.*(1.-S(t,16.124,17.582))):
  v.box(-3.,899.,2076.,192.,C)
  v.line(-4.,899.,2147.,899.,N,3.)
  left=seat(t)
  if left>-634. and dy<813.:
   with v.at(.0,-37.):
    v.oval(335.+left,908.,485.,14.4,N,.12)
    woman(v,t,left)
  v.box(-3.,908.,2076.,185.,N)
  v.box(-3.,910.,2076.,117.,C)
  v.line(-5.,1036.,1931.,1036.,C,2.28)
  if t>18.092 and dy<467.:visitor(v,t)
def clock(v,q):
 dial(v,q.t,q.sx,q.sy,q.r)
def open_air(v,t,show=True):
 q=Bay(t)
 scenery(v,q,clock if show else (lambda w,z:None))
 v.box(-55.,q.h+1.,2020.,1090.-q.h,C,a=.205*q.sweep)
def casting(v,t):
 d=S(t,23.082,23.876)
 z,r,a=lantern.sign(t)
 z+=(complex(1420.,399.)-lantern.CENTER)*(1.-d)
 r+=(291.-404.)*(1.-d)
 g=S(t,23.386,23.876)
 if t>=23.876:return lantern.lamp(v,t)
 lantern.fixture(v,t,z,a)
 f=1.-S(t,23.303,23.847)
 if f<1.:v.dot(*xy(z),r,R)
 if f>.0:blend(v,f,dial,t,*xy(z),r,f)
 if g>.0 and f>.0:v.dot(*xy(z),r*g,R)
 if t>23.751:
  with v.at(*xy(z),lantern.Z,a):lantern.corona(v,t)
def background(v,t,dy):
 with v.at(.0,dy):open_air(v,t,False)
def departure(v,t):
 # Pitch up along the cat's glance. Carry the sea by a fraction of
 # the rise of the sill. Only the red disc holds the screen.
 lift=keys(t,((22.783,.0,.0),(23.056,53.,384.),(23.347,263.,1002.),
       (23.739,676.,879.),(23.948,805.,.0)))
 air=1.-S(t,23.086,23.827)
 if air<1.:lantern.shorelight(v,t)
 blend(v,air,background,t,.431*lift)
 if t<23.568:blend(v,1.-S(t,23.086,23.567),words,t)
 casting(v,t)
 if t<23.949:balcony(v,t,lift)
 if t>23.681:lantern.lettering(v,t)
def film(v):
 t=v.t
 if t>=24.161:return lantern.view(v,t)
 if t>=22.774:return departure(v,t)
 open_air(v,t)
 balcony(v,t)
 words(v,t)
