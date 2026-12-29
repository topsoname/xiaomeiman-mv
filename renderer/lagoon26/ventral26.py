"""Ventral pleats turn under the pectoral fin. Taper each stroke in
camera space to avoid exposing its cap against the foreshortened rim.
Drawing aid: Alaska Dept of Fish and Game, Humpback Whale, Wildlife
Notebook Series, side and ventral views (head to belly, uninked back).
"""
from paper import *
from voyage_whale import transverse,pathxy
import bluecalf26 as calf
def stroke(v,p,c,w,level,i):
 t=np.r_[.0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
 u=t/max(1.e-6,t[-1])
 n=np.gradient(p,axis=0)[:,::-1]*[-1.,1.]
 n/=np.maximum(.00001,np.linalg.norm(n,axis=1,keepdims=True))
 start=np.clip((u+.007)/.105,.0,1.)
 end=np.clip((1.-u)/(.246+i*.045),0.,1.)
 accept=(.5-.5*np.cos(np.pi*end))
 w=w*.5*(1.-.177*u*u)*np.sqrt(start*accept)
 v.path(pathxy(np.r_[p+w[:,None]*n,(p-w[:,None]*n)[::-1]],True),c,.0,level)
def lining(self):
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
  start=self.start+6+2*i; stop=(94,96,93,86)[i]
  theta=transverse(band,self.bottom,(.185,.373,.555,.719)[i])
  ribs=self.surface(theta)[start:stop]
  stroke(v,ribs,self.ink,self.stroke*(.599-.025*i),.738-.062*i,i)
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
 # The left end is a free smile, not a tangent with the side of the
 # head. If the camera looks along the cheek, trim using projected
 # distance to the original contour to keep a little ivory there.
 cheek=np.r_[self.upper[:35],self.lower[:35]]
 dist=np.linalg.norm(curve[:14,None]-cheek[None],axis=2).min(axis=1)
 gap=self.stroke*3.09
 if dist[0]<gap:
  j=next((m for m,r in enumerate(dist)if r>=gap),len(dist)-1)
  k=sat((gap-dist[j-1])/max(dist[j]-dist[j-1],.00001))
  curve=np.r_[lerp(curve[j-1],curve[j],k)[None],curve[j:]]
 v.path(pathxy(curve),self.ink,self.stroke*1.19)
 v.dot(*curve[-1],self.stroke*.67,self.ink)
 for x,a,r in [(-365,-.63,6),(-314,-.65,3),(-53,-.30,5),(-14,-.31,22),(13,-.51,4),(34,-.29,7),(156,-.06,4.6),(215,-.24,6.8),(252,-.21,3)]:
  if np.interp(x,self.stations,self.top)+.08<a<np.interp(x,self.stations,self.bottom)-.05:
   if r>5:v.star(*self.skin(x,a),r*self.scale,self.ink if r>10 else self.low,1,11,1.35)
   else:v.dot(*self.skin(x,a),r*self.scale,self.low)

def install():
 calf.abdomen=lining
