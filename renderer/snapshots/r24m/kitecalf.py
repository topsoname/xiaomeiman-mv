"""The little whale inside the window. Borrow the spine of the whale
in the final verse, round the brow and let the tail keep its length."""
from paper import *
from voyage_whale import Whale,body_arrays,pathxy,transverse,rotation
from indicate import xy,keys,turn
from curiosity import close

class Calf(Whale):
 @staticmethod
 @lru_cache(1)
 def sections():
  x,r,dx,dr,q=body_arrays()
  r=r*(1.+.324*(1.-q*q))
  return x,r,dx,np.gradient(r),q
 def abdomen(self):
  v=self.v
  w=np.clip((self.stations+497)/821,0,1)
  h=np.clip((self.stations+481)/231.,0,1.)
  f=np.sin(np.pi*h)**2
  h=h*h*(3.-2.*h)
  scl=.054
  front=(.0+.293*h+scl*f+.12*np.sin(np.pi*w*1.57)+.08*np.sin(2*np.pi*w)).clip(0,1)
  band=np.clip(front,self.top,self.bottom)
  low=(self.bottom*2+band)/3
  under=self.surface(band)
  deep=self.surface(low)
  bottom=self.lower[::-1]
  v.path(pathxy(np.r_[under[self.start:],bottom],True),self.mid)
  v.path(pathxy(np.r_[deep[self.start:],bottom],True),self.low,0,.37)
  for i in range(4):
   start=self.start+7+3*i; stop=110-i*2
   theta=transverse(band,self.bottom,(i+1)/5.)
   ribs=self.surface(theta)[start:stop]
   v.path(pathxy(ribs),self.ink,self.stroke*.56,.71)
  lip=under[self.start:69]
  v.path(pathxy(lip),self.ink,self.stroke*.67)
  # The ink tapers as it meets the cool, uninked part of the flank.
  line=under[68:131]
  diff=np.gradient(line,axis=0)[:,::-1]*[-1.,1.]
  normal=diff/np.maximum(1.e-6,np.linalg.norm(diff,axis=1,keepdims=True))
  weight=self.stroke*.319*(1.-np.linspace(.0,1.,len(line))[:,None]**1.3)
  v.path(pathxy(np.r_[line+weight*normal,(line-weight*normal)[::-1]],True),self.ink,0,.94)
  start=np.searchsorted(self.stations,-443)
  last=np.searchsorted(self.stations,-286.)
  blip=np.clip((self.stations+439.)/(self.stations[last]+439.),.0,1.)
  edges=band-.09-(.141+.048*event(v.t,40.69,.94))*blip**2.6
  simple=self.surface(np.clip(edges,self.top,self.bottom))
  curve=simple[max(self.start,start):last]
  v.path(pathxy(curve),self.ink,self.stroke*1.19)
  v.dot(*curve[-1],self.stroke*.67,self.ink)
  for x,a,r in [(-365,-.63,6),(-314,-.65,3),(-53,-.30,5),(-14,-.31,22),(13,-.51,4),(34,-.29,7),(156,-.06,4.6),(215,-.24,6.8),(252,-.21,3)]:
   if np.interp(x,self.stations,self.top)+.08<a<np.interp(x,self.stations,self.bottom)-.05:
    if r>5:v.star(*self.skin(x,a),r*self.scale,self.ink if r>10 else self.low,1,11,1.35)
    else:v.dot(*self.skin(x,a),r*self.scale,self.low)
 def eye(self):
   x,y=self.skin(-257,.009)
   coor=self.skin(-222,.009)
   k=hypot(*(coor-[x,y]))/35.
   shut=close(self.v.t,42.439,.074,.053,.16)
   with self.v.at(x,y,k,degrees(atan2(coor[1]-y,coor[0]-x))):
    v=self.v
    if shut<.99:
     v.oval(0,0,32.,38.*(1.-shut),self.ink)
     v.dot(-4,-5*(1-shut),5.6*(1-shut),self.bright)
    if shut>.5:v.curve([(-13.,1.),(0,2+15*shut,14.,1.)],self.ink,6.,S(shut,.5,.97))
    for j in range(3):v.line(14.+10.*j,24.,8.+10.*j,34.,self.accent,5.)
def posture(t):
 x=keys(t,((39.08,829.,-469.),(39.663,534.,-271.),(40.768,438.,0.),
     (41.331,488.,192.),(42.37,918.,422.),(43.063,1156.,46.),
     (43.346,1140.,-157.),(43.79,1031.,-194.),(44.84,827.,-194.)))
 y=keys(t,((39.08,348.,-104.),(39.478,325.,0.),(40.392,446.,66.),
     (40.595,454.,0.),(41.31,392.,-22.),(41.96,447.,107.),
     (42.232,470.,0.),(42.612,391.,-386.),(43.18,186.,-47.),
     (43.534,176.675,-25.),(44.84,144.,-25.)))
 y-=376.*S(t,43.548,44.581)
 angle=keys(t,((39.0,16.,0.),(39.78,4.,-17.),(40.24,-4.,0.),
     (41.095,10.,0.),(41.904,-3.,-9.),(42.18,-4.,0.),
     (42.701,5.,0.),(43.29,-6.1,0.),(44.2,11.9,0.)))
 z=keys(t,((39.192,.456,.372),(39.881,.706,.043),(40.94,.729,0.),
     (41.32,.751,.162),(42.119,.967,0.),(42.65,.883,-.449),
     (43.32,.444,0.),(44.39,.317,0.)))
 # Let the last fluke cross the rim on arrival. Leave enough
 # space between the brow, both passing clouds and the rim.
 a=S(t,39.352,40.176)*(1.-S(t,41.126,42.041))
 b=S(t,39.286,39.785)*(1.-S(t,41.13,42.053))
 hold=S(t,41.157,41.723)*(1.-S(t,41.795,42.589))
 return x+29.*a-98.*hold,y+16.*a,z-.059*b-.073*hold,angle-1.2*b

def puppy(v,t,params=None):
 x,y,z,a=posture(t) if params is None else params
 u=t-39.4
 whale=Calf(v,x,y,z,.6+u*.985,-9.+5.*sin(u*1.89),-4.-8.*sin(u*1.54),a,
            1888.,strength=.741)
 whale.stroke=z*4.23
 return whale
