"""A mirrored eye ray for each small facet of the water.
Only the few that return a piece of paper or the little charm are inked."""
from chochin import *
def unit(v):
 w=np.array(v,float)
 return w/np.linalg.norm(w,axis=-1,keepdims=True)
def mirror(N,L):
 return 2.*np.sum(N*L,axis=-1,keepdims=True)*N-L
@lru_cache(None)
def rain(rows,cols,seed):
 rng=np.random.default_rng(seed)
 i,z=np.meshgrid(np.arange(cols),np.arange(rows))
 i,z=i.ravel(),z.ravel()
 phase=rng.random((6,len(i)))
 arrival=((z+.36+.56*phase[1])/rows)**1.36
 x=(i+.12+.76*phase[0]-.5*cols)*(1.+.61*arrival)
 return arrival,x,phase
def project(t,y,x0,seed):
 rows,cols,ripple,F=29,9,.082,1760.
 z,b,phase=rain(rows,cols,seed)
 x=x0+b*(426./cols)+17.*np.sin(6.28*phase[5]+t*2.61)
 h=y+5.+z*(1142.-y)+4.*z*np.cos(2.3*t+5.1*phase[3])
 off=(.66+.5*phase[3])*3.51*t+tau*phase[2]
 slope= .71*np.sin(off)+.52*np.sin(off*1.77+phase[5]*pi)
 yaw=(.71*np.sin(2.4*t+phase[4]*tau)+.43*np.cos(.57*t+off))*.093
 Nn=unit(np.column_stack([yaw,np.ones_like(x),slope*ripple]))
 V=unit(np.column_stack([960.-x,h-y,-F*np.ones_like(x)]))
 Rr=mirror(Nn,V)
 light=960.+F*Rr[:,0]/Rr[:,2]+1j*(y-F*Rr[:,1]/Rr[:,2])
 visible=np.clip((V*Nn).sum(1)/.031,0.,1.)
 visible=visible*visible*(3.-2.*visible)
 return x,h,light,visible,z,phase[4]
def reflection(v,t,y,lamp,j,f=1.):
 if f<=.001:return
 xx,yy,z,ok,p,h=project(t,y,497.+j*922.,301+j)
 rad=122.
 alpha=((z-lamp.center)/spin(lamp.angle))
 val=(alpha.real/rad)**2+(alpha.imag/(165.+lamp.q*40.))**2
 strength=ok*np.maximum(0.,1.-val*.71)**1.68
 glimmer=ok*np.maximum(0.,1.-((z.real-lamp.star.real)/72.)**2-((z.imag-lamp.star.imag)/95.)**2)**1.22
 amount=f*np.maximum(strength,.89*glimmer)
 for i in np.where(amount>.027)[0]:
  size=p[i]
  power=amount[i]
  # The reflected glint takes on the charm's yellow continuously where
  # both sources are visible on the same little facet.
  warm=glimmer[i]/max(.001,glimmer[i]+strength[i])
  ink=P if j else mix(C,P,S(warm,.253,.781))
  r=(38.+46*size)*(.58+h[i]*.82)*sqrt(power)
  v.bar(xx[i],yy[i],r,0.,ink,2.+4.5*size+1.7*power,power*.99)
  if h[i]>.76 and power>.36:v.star(xx[i]-5.,yy[i],(power-.36)*24.*S(yy[i]-y,9.,25.),C,power,0.,1.36)
 return np.sum(amount>.15),np.sum(amount)
