"""Follow one broad highlight along the free petal and let it die away
as it comes to rest. A short warm contact edge on toe 3."""
from burnet196 import *
import burnet196 as run
def luster(v,n,S0,g,shine,h,f,edge):
 # A single shallow, curved rim on the lobe facing the light.
 # Only the tip-facing half of its enamel sees the window.
 tip=S0[0,:2];x,y=tip
 a=degrees(atan2(y,x))
 vis=(x*.594-y*.805)/max(.01,np.linalg.norm(tip))
 gloss=g[:,1]
 weight=np.maximum(gloss,0.)**34
 r=np.argmax(gloss)
 var=S(vis,.21,.91)
 power=S(max(weight),.11,.85)
 alpha=shine*(.12+.88*var)*(.317+.65*power)*(.57+.43*edge)
 if alpha<=.026:return
 where=S0[0,:2]*.75+S0[4,:2]*.25
 # The ink taper stays inboard even as the near side curls toward us.
 with v.at(*where,.8*h,a):
  pool(v,-13.,0.,29.,42.,0xffffbb6c,.32*alpha)
  v.curve([(-7.,-22.),(-2.5,-13.,-2.6,6.,-8.4,13.),
       (-10.2,15.4,-12.8,14.,-11.5,9.6),(-7.6,1.4,-7.7,-10.6,-8.63,-18.4),
       (-9.,-22.3,-8.6,-24.1,-7.,-22.),()],0xffffedc0,a=min(.89,.87*alpha))
def land(f,opts):
 if len(opts)>7 and 10653.<f<10677.:
  d=sample(f,opts[0])[-1]
  gain=S(f,10653.,10659.6)*(1.-S(f,10671.06,10677.))
  return turn(d[4]-18.)*(opts[7]+opts[8]*d[8])*gain
 if len(opts)<7 or f<=10682. or f>=10713.:return 0j
 data=sample(f,opts[0])[-1]
 k=opts[6]*S(f,10682.,10690.2)*(1.-S(f,10698.,10713.))
 return -k*data[3]*turn(data[5])*(.033+.165j)
run.anchor=land
def match_pearl(q,data,f):
 # The noon shot is already an illustration. Lower the dome to its
 # contact point as the print settles back into the drawn exposure.
 ease=S(f,10692.,10702.7)
 if ease<=0.:return q
 ang,pitch,wear=data[5:8]
 a=turn(ang)
 cs=cos(pitch*pi/180.)
 sn=sin(pitch*pi/180.)
 mid=-1j*.168*.46*sn*wear
 behind=.224*(cs+.105*wear*(1.-cs))
 z=(q[:,0]+1j*q[:,1])*a.conjugate()
 z-=z.mean()
 old=z.real*(.224*(1.+.056*wear)*2./np.ptp(z.real))+1j*z.imag*(behind*2./np.ptp(z.imag))
 flat=(old+mid)*a
 return (1.-ease)*q+ease*np.c_[flat.real,flat.imag,q[:,2]]
def margin(v,p,tip,f,t,z,r,e,wear,edge):
 # The pad and the flower share the outside edge of a single cutout.
 # Only hide the cream keyline where the actual third toe covers it.
 if f<10649. or f>10682. or not tip:
  return halo(v,e,r,wear,edge)
 import catline as cat
 q=pin.action(t)
 m=cat.arm(q,0)
 b,s,heading,k=cat.paw(q,0,m)
 xy0=b+turn(heading+21.-90.)*14.2*k*s
 outer=(5.1+1.9*k)*s+tip*1.956*q.s
 before=v.c.getTotalMatrix()
 with v.at():
  # Do the clip in object units using the print projection. Its origin
  # is the live shot and its ink is outlined before any flower is added.
  v.c.scale(100./r,100./r)
  v.c.translate(-z.real,-z.imag)
  with p.plane(v):
   v.disc(*xy(xy0),outer,True)
   v.c.setMatrix(before)
   return halo(v,e,r,wear,edge)
def polish(v,t,p,f,opts):
 id,contrast,edge,shine,nib,squeeze,*slot=opts
 if not slot:return sweep(v,t,p,f,opts)
 z,r,spin=pin.floating(t,p);e,light,hub,pad,data=sample(f,id)
 wear=data[7];load=data[8]
 # Avoid resting on the lifted upper eyelash. Return exactly before
 # the cat starts to tuck, keeping the photo negative unmodified.
 diff=land(f,opts)
 z+=diff
 if load>.0:pad=pad-np.r_[diff.real/r,diff.imag/r,0.]
 w=S(f,10632.,10658.)*(1.-S(f,10688.,10711.))
 border=1.-S(t,pin.FREE+.029,pin.PIN-.013)
 lit=contrast*(.657+.343*w)
 pE=e*100.
 order=np.argsort(e[:,2,:,2].mean(1))
 with v.at(*xy(z),r*.01):
  margin(v,p,opts[9]if len(opts)>9 else 0.,f,t,z,r,pE[:,0],wear*.667,border)
  for n in order:
   front=loop(pE[n,0]);other=loop(pE[n,1])
   normal=light[n,:,0]
   sep=max(0.,.87-normal.mean())
   c=mix(R,0xffbc2333,min(1.,(.16*(1.-normal.mean())+.291*sep)*lit))
   v.path(other,0xffd22c22,a=.58*edge)
   v.path(front,c)
   with v.at():
    v.clipshape(front)
    a=normal**4
    x,y=np.average(pE[n,3,:,:2],axis=0,weights=a)
    pool(v,x,y,56.,60.,0xffff9e58,.29*lit*normal.max()**3)
    ax=(pE[n,0,0,0],pE[n,0,0,1])
    if n==1 and load>.0001:
     px,py=pad[:2]*100.
     with v.at(px,py,1.,spin-18.):
      v.oval(17.6,.0,54.,55.,0xffbd2627,squeeze*.641*load)
      pool(v,9.,.0,27.,36.,0xffa71f25,squeeze*.657*load)
    luster(v,n,pE[n,0],light[n],shine,nib,f,w)
   strip(v,front,-2.26,3.41,0xffffc371,.411*edge)
   strip(v,front,2.24,-3.75,0xffb8211e,.34*edge)
  hub=match_pearl(hub,data,f)
  core=outline(v,hub)
  with v.at(-.91,3.4):
   v.path(core,0xffb32426,a=.38*edge)
  v.path(core,kitlook.GLOW)
  with v.at():
   v.clipshape(core)
   x,y=hub[:,:2].mean(0)*100.
   v.dot(x+5.9,y-7.21,6.26,WH,.96)
   strip(v,core,2.3,-4.33,0xffffcd79,.34)
variants=list(run.examples)+[('A',.93,.85,1.48,.89,.91,.61),('B',.96,.91,1.57,1.14,1.1,1.1),
 ('B',.62,.71,1.036,1.03,.95,.89),('C',.84,.92,1.438,1.12,.8,.81),
 ('A',1.14,1.,2.16,1.26,1.,1.26),
 ('A',.88,.817,1.53,1.,.91,1.56),('B',.76,.77,1.56,1.09,.85,1.62),
 ('A',.72,.92,1.148,1.13,.74,1.84),('C',.86,.91,1.5,1.02,.91,1.485),
 ('A',.88,.817,1.53,1.,.91,1.56,1.82,1.05),
 ('A',.88,.817,1.53,1.,.91,1.56,1.32,.66),
 ('A',.88,.817,1.53,1.,.91,1.56,2.48,1.13)]
variants+=[variants[i]+(g,) for i,g in ((15,1.),(16,.86),(15,.51),(17,.96),(16,1.08))]
def install():
 run.sweep=polish;run.examples=variants
 run.install()
