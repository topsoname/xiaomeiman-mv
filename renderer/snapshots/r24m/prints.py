"""The six prints on her roll. Image plane coordinates are 720 x 720.
Paper may turn in three dimensions around a point on the film gate."""
from props import *
from music import hit

PAD=((-57,45),(-66,12,-35,-8,-19,-22),(-4,-35,23,-30,37,-4),
     (76,35,61,77,16,63),(-21,47,-44,81,-57,45))
TOES=((-67,-14,-25),(-31,-55,-11),(19,-61,8),(63,-24,25))
def pawseal(v,x,y,r,angle=-16,ink=R):
 with v.at(x,y,r/100,angle):
  v.curve([*PAD,()],ink)
  for xx,yy,rr in TOES:
   with v.at(xx,yy,1,rr):v.oval(0,0,35,50,ink)
@lru_cache(maxsize=6)
def printglass(i):
 # One still for the film, the carousel, the table, the moon and the
 # stack underneath the last exposure. No water, lights or wheels drift.
 s=sk.Surface(1800,1800)
 c=s.getCanvas()
 c.clear(L)
 c.translate(900.,900.)
 c.scale(2.5,2.5)
 v=Paper(c,(87.299,88.567,62.525,90.133,90.917,71.296)[i],2.5)
 if i in (1,3,4):
  from baynegative import waterprint
  waterprint(v,i)
 else:
  if i==0:from seaphoto import impression
  elif i==2:from saltwind import impression
  elif i==5:from petalcatch import impression
  impression(v)
 return s.makeImageSnapshot()

@lru_cache(maxsize=6)
def masterpixels(i):
 a=np.array(printglass(i))
 a.flags.writeable=False
 return a
@lru_cache(maxsize=36)
def print_tile(i,x,y):
 # Sample a tilted print according to its projected footprint, even
 # as it goes edge-on in the grip. Preserve vertical resolution on turns.
 if x==y==1800:return printglass(i)
 import cv2
 img=printglass(i)
 data=cv2.resize(masterpixels(i),(x,y),interpolation=cv2.INTER_AREA)
 return sk.Image.fromarray(data,img.colorType(),img.alphaType())
def stock(v,i):
 a,b,x,c,d,y,p,q,w=v.c.getTotalMatrix().get9()
 k=720.*1.419/(w*w)
 def edge(val):return min(1800,max(24,round(val*k/12.)*12))
 return print_tile(i,edge(hypot(a*w-x*p,c*w-y*p)),edge(hypot(b*w-x*q,d*w-y*q)))
def snapshot(v,i,t=0):
 if 0<=i<6:
  v.c.drawImageRect(stock(v,i),rect4(-360.,-360.,720.,720.),sampler('best'),pm(WH))
  return
 # Local aperture centered on the origin. A print is a slightly different view of an earlier scene.
 v.push()
 v.clip(-360,-360,720,720)
 v.c.translate(-960,-540)
 v.all(L)
 if i==6:
  v.all(N)
  corners(v,960,540,582,590,C,51,4)
  v.flower(960,534,66,R,C,6+9*t)
 elif i==7:
  v.all(P)
  v.dot(970,524,323,R)
  v.art('hug',961,945,770,.5,1,0)
  glints(v,960,520,600,601,9,C,8,2)
 elif i==8:
  v.dot(981,441,236,R)
  cloud(v,1170,335,261,C)
  sea(v,562,U,C,N,t,488,65,941)
  v.box(413,680,1189,336,N)
  v.art('together',959,685,531,.5,.619)
 elif i==9:
  v.all(P)
  v.art('crown',963,949,739)
 v.end()
def print2d(v,i,t=0,bg=C,border=True,num=True,back=False,shadow=False):
 if shadow:v.sq(13,23,802,887,D,3,.19)
 v.sq(0,0,804,896,bg,5)
 if border:v.sq(0,0,804,896,N,5,1,5)
 with v.at(0,-44):
  if back:
   v.sq(0,0,723,727,N,1)
   v.sq(0,0,697,700,C,1,.3,1.5)
  else:snapshot(v,i,t)
 if num:
  v.latin(f'{i+1:02d}',-330,381,33,N,'mono',.08)
  v.line(-280,381,263,381,N,2)
 if i in (7,9):pawseal(v,319,381,53)
 elif num:v.flower(318,380,26,R,bg,-11)
def sheet3d(v,i,x,y,z=1,roll=0,yaw=0,tilt=0,t=0,border=True,shadow=False,follow=False):
 from silver import draw
 draw(v,i,x,y,z,roll,yaw,tilt,t,border,shadow,follow,print2d)
def printstrip(v,offset=0,steps=5,t=0):
 for i in range(-2,steps+3):
  x=(i-offset)*762
  if abs(x)>1980:continue
  with v.at(x,0):
   k=i%(steps+1)
   v.sq(0,0,765,944,N)
   for j in range(10):
    v.sq(-342+76*j,-423,40,30,C,4)
    v.sq(-342+76*j,423,40,30,C,4)
   snapshot(v,k,t)
   v.latin(f'{k+1:02d}',333,383,23,C,'mono',.10)
   v.poly([(-342,376),(-327,384),(-342,391)],R)
   v.line(-308,383,184,383,C,1,.4)
