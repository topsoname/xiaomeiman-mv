"""Frame-accurate cut list, transitions, and composition."""
from graphics import *
from bisect import bisect_right
from dataclasses import dataclass
@dataclass
class Shot:
 start:float
 fn:object
 name:str
 join:str
 span:float
 text:str
 end:float=END
 @property
 def lead(self):
  if self.join=='shutter' and self.name=='windowsill':return .998/1.011
  if self.join=='film' and self.name=='snap':return 1.144/1.803
  if self.join=='pawprint':return .48
  if self.join=='flower' and self.name=='nap':return .51
  if self.join=='redmorning':return .691/1.154
  if self.join=='daylens':return .46/1.05
  if self.join=='warmprint':return 1.435/1.741
  if self.join=='hem':return .584/.939
  if self.join=='thread':return .478/1.024
  if self.join=='attentive':return .677/1.176
  if self.join=='evenfall':return .737/1.345
  if self.join=='silvered':return .827/1.134
  if self.join=='cottonwind':return .437/.895
  if self.join=='bottlesong':return .764
  if self.join=='melody':return .58
  if self.join=='terminal':return .345/.852
  if self.join=='reflection':return .620/.919
  if self.join=='wink':return .88/1.826
  if self.join=='handlight':return .874/1.458
  return .36
shots=[]
def cue(start,join='cut',span=.46,desc=''):
 def reg(fn):
  if shots:assert start>shots[-1].start;shots[-1].end=start
  shots.append(Shot(start,fn,fn.__name__,join,span,desc));return fn
 return reg
def colwipe(v,l,c=N):
 for y in range(-2,10):
  f=sc(l-.018*(y%3))
  v.box(0,135*y,1920*f,136,c)
def drawshot(v,shot):
 t=v.t;a=shot.start;d=shot.end-a
 ct=v.c.getSaveCount()
 v.push()
 shot.fn(v,t-a,d,res(t,a,a+d))
 v.c.restoreToCount(ct)
def draw(v):
 t=v.t;idx=max(0,bisect_right([s.start for s in shots],t)-1);cur=shots[idx]
 trans=None
 if idx and cur.join!='cut' and t<cur.start+cur.span*(1.-cur.lead):trans=idx
 elif idx+1<len(shots):
  nxt=shots[idx+1]
  if nxt.join!='cut' and t>=nxt.start-nxt.span*nxt.lead:trans=idx+1
 if trans is None:
  drawshot(v,cur);return
 A=shots[trans-1];Z=shots[trans];opn=Z.join
 s=sat((t-Z.start)/Z.span+Z.lead)
 f=sc(s)
 if opn=='frameline':
  from daystrip import whole
  whole(v)
  return
 if opn=='shutter' and Z.name=='windowsill':
  from sunfinder import opening
  opening(v)
  return
 if opn=='film' and Z.name=='snap':
  from sunfinder import opening
  opening(v)
  return
 if opn=='redmorning':
  from redmorning import opening
  opening(v)
  return
 if opn=='daylens':
  from firstroll import open_sea
  open_sea(v,lambda layer:drawshot(layer,Z))
  return
 if opn=='warmprint':
  from firstshore import turn
  turn(v)
  return
 if opn=='hem':
  from roundglass import change
  change(v)
  return
 if opn=='evenfall':
  from evenfall import transfer
  transfer(v)
  return
 if opn=='attentive':
  from pinwhorl import change
  change(v)
  return
 if opn=='thread':
  from spool import pass_by
  pass_by(v)
  return
 if opn=='silvered':
  from vanity import joined
  joined(v)
  return
 if opn=='cottonwind':
  from billow import breeze
  breeze(v,s,A,Z)
  return
 if opn=='pawprint':
  from pawshine import through
  through(v)
  return
 if opn=='bottlesong':
  from bottlesong import descend
  descend(v)
  return
 if opn=='melody':
  from pickup import reprise
  reprise(v)
  return
 if opn=='handlight':
  from throughhands import transfer
  transfer(v)
  return
 if opn=='wink':
  from finderpose import landing
  landing(v,s,A,Z)
  return
 if opn=='reflection':
  from reflection import Lens
  Lens(s,t-Z.start,Z.end-Z.start).film(v)
  return
 if opn=='terminal':
  from coastline import arrive_at_sea
  arrive_at_sea(v,t-Z.start,s,A.start,A.end-A.start)
  return
 if opn in ('lash','punch','red','soft','blue','night'):
  co={'lash':N,'red':R,'soft':C,'blue':U,'night':D,'punch':C}[opn]
  drawshot(v,cur)
  if opn=='punch':
   v.all(C,.72*sin(pi*s)**3)
   return
  c2=C if co!=C else R
  if s<.36:
   p=1-sc(s/.36)
   v.poly([(-600,-150),(2350-2650*p,-150),(1970-2650*p,1230),(-600,1230)],co)
   v.line(2350-2650*p,-150,1970-2650*p,1230,c2,8)
  else:
   p=sc((s-.36)/.64)
   v.poly([(-60,-60),(2450-2650*p,-60),(1970-2650*p,1140),(-60,1140)],co)
   v.line(2450-2650*p,-60,1970-2650*p,1140,c2,8)
  return
 if opn in ('blink','shutter','flash','aperture'):
  drawshot(v,cur)
  g=sc(s/.36) if s<.36 else 1-sc((s-.36)/.64)
  if opn=='flash':v.all(C,g*.88);return
  if opn=='aperture':
   r=(1-g)*1115
   with v.at():
    v.disc(960,540,r,True)
    v.all(N)
    lens(v,960,540,1960,110*s,(1-g)*.95,N,C,R,N)
   return
  h=541*g
  v.box(0,0,W,h,N);v.box(0,H-h,W,h,N)
  if opn=='shutter':
   v.line(0,h,W,h,R,4);v.line(0,H-h,W,H-h,R,4)
  return
 if opn in ('film','push','rpush','up','down'):
  dz=22 if opn=='film' else 0
  dx,dy={'film':(-W-dz,0),'push':(-W-1,0),'up':(0,-H-1),'down':(0,H+1),'rpush':(W+1,0)}[opn]
  v.all(N)
  for j,sh in enumerate((A,Z)):
   with v.at(dx*(f-j),dy*(f-j)):
    v.clip(0,0,W,H);drawshot(v,sh)
  if dz:
   xx=W-f*(W+dz)+dz/2
   for i in range(24):v.sq(xx,i*49+7,10,22,C,2)
  return
 if opn in ('wipe','reveal','sea','page','back','drip'):
  drawshot(v,A);v.push()
  if opn=='reveal' or opn=='back':
   x=960 if opn=='reveal' else 1440;r=f*max(1110,1570 if x==1440 else 0)
   v.disc(x,540,r);drawshot(v,Z);v.end()
   v.dot(x,540,r,R,1,14)
  elif opn=='sea':
   y=1230-f*1390
   p=[(i,y+90*sin(i/300+s*7)) for i in range(-80,2020,20)]
   v.clipshape(polygon(p+[(2010,1300),(-90,1300)]));drawshot(v,Z);v.end()
   v.poly(p,C,11)
  elif opn=='drip':
   p=sk.Path()
   for j in range(12):
    h=S(s,j*.029,.66+j*.029)*1270
    p.addRoundRect(rect4(j*160-1,-200,163,h+180),76,78)
   v.clipshape(p);drawshot(v,Z);v.end()
  else:
   x=2420*f-220
   pp=[(-400,-50),(x+206,-50),(x-206,1150),(-400,1150)]
   if opn=='page' and Z.name=='inspect':
    v.c.clipPath(polygon(pp),sk.ClipOp.kIntersect,False)
   else:v.clipshape(polygon(pp))
   drawshot(v,Z);v.end()
   if opn=='page' and Z.name=='inspect':
    # The same photograph exists on both sides of this cut. Keep it in
    # front of the moving boundary while her fingertips curl around it.
    from silver import grip
    with v.at():
     v.c.clipPath(polygon(grip(t)),sk.ClipOp.kDifference,True)
     if 94.768<t<94.846:
      from daystrip import pin_path
      v.c.clipPath(pin_path(t),sk.ClipOp.kDifference,True)
     v.line(*pp[1],*pp[2],C,14)
   else:
    v.line(*pp[1],*pp[2],R if opn=='wipe' else C,14)
  return
 if opn=='melt':
  drawshot(v,A)
  v.c.saveLayerAlpha(None,int(f*255));drawshot(v,Z);v.end();return
 if opn=='flower' and Z.name=='nap':
  from petalcatch import sleep
  sleep(v,s,A,Z)
  return
 if opn=='flower':
  drawshot(v,A)
  v.push()
  p=sk.Path()
  for i in range(5):
   x,y=pt(960,540,630*f,72*i-90+30*f)
   p.addCircle(x,y,805*f+.001)
  p.addCircle(960,540,440*f+.001)
  v.clipshape(p);drawshot(v,Z);v.end();return
 raise KeyError(opn)
def frame(t,cv,width):
 cnt=cv.getSaveCount()
 v=Paper(cv,t,width/1920)
 cv.save();cv.clear(C);draw(v);cv.restoreToCount(cnt)
