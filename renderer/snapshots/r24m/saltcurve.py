"""The paper seafront bends with the railway. Positive offset is into the water."""
from paper import *
from types import SimpleNamespace
import coastline as bay
import numpy as np
OX,OY,SCALE=-26.,-27.,.978
def real(x,y):return OX+SCALE*x,OY+SCALE*y

# A ruled contour on the sand, in real distance along the rail. A second set of
# distances along the outside edge prevents stretched ripples near the headland.
@lru_cache(None)
def survey(track):
 n=int(np.ceil((track.full+624.)/5.))
 s=np.linspace(0.,track.full+624.,n+1)
 data=np.array([track.at(q) for q in s])
 n=np.array([-np.sin(data[:,2]),np.cos(data[:,2])]).T
 p=data[:,:2]
 wave=p+n*132.
 dist=np.r_[0.,np.cumsum(np.hypot(*np.diff(wave,axis=0).T))]
 return s,p,n,dist
def shore(line,k):
 s,p,n,d=survey(line)
 if type(k) not in (int,float):k=k[:,None]
 return p+k*n
def land(v,line,d,c):
 points=shore(line,d)
 v.poly(np.vstack((points,[[2350.,-896.],[2220.,1310.],[-72.,1383.]])),c,close=True)
def town(v,u,line):
 fog=.54*(1.-S(u,-.187,.741))
 air=mix(L,C,.65)
 bluebell,mist,navy,horizon=[mix(c,air,fog) for c in (J,L,N,U)]
 # Mass the houses into groups. The track and the rocking boat must read
 # before individual windows and evergreens in the distance.
 v.curve([(-78,612),(115,630,194,705,371,699),(519,681,571,678,687,704),
          (819,701,971,675,1063,666),(1262,597,1322,677,1441,613),
          (1559,560,1675,482,1762,288),(2076,444),(2082,1213),(-63,1315),()],mix(mist,C,.382))
 def cypress(x,y,w,h,col):
  v.curve([(x-w,y+6.),(x-w*1.39,y-h*.406,x-w*.41,y-h,x,y-h),
           (x+w*.56,y-h,x+w*1.19,y-h*.26,x+w,y+6.),()],col)
 def unit(x,y,w,h,side,blue,seed):
  roof=mix(horizon,navy,.24) if blue else bluebell
  wall=mix(mist,C,.32) if blue else mist
  if seed%4==1:roof=mix(bluebell,horizon,.43)
  v.box(x,y,w,214,wall)
  off=w*(.58 if side else .42)
  if seed%4==2:
   v.box(x+w*.67,y-h-5,w*.095,h+6,roof)
  v.path(shape((x+off,y-h),(x+w+4,y+2),(x-4,y+2),()),roof)
  v.box(x+w*.75,y+1,w*.25,212,mix(roof,bluebell,.64))
  if w>53:
   for j in range(2):
    if seed%3!=0:v.box(x+11.+j*.281*w,y+14.,.128*w,16.,roof,1.3)
  if seed%5==2:
   v.box(x-3.,y-2.,w+6.,3.8,C)
 for i,(x,y,w,h) in enumerate([
    (-29.,676.,98.,48.),(67.,704.,83.,29.),(150.,688.,99.,39.),(241.,730.,68.,24.),
    (409.,753.,84.,32.),(501.,731.,89.,24.),(591.,723.,66.,28.),(643.,749.,54.,19.),
    (827.,733.,74.,33.),(899.,712.,63.,18.),(960.,695.,88.,36.),(1045.,688.,80.,30.),
    (1120.,663.,76.,27.),(1189.,699.,89.,37.),(1274.,674.,79.,27.),(1343.,649.,81.,27.),
    (1415.,627.,63.,21.),(1475.,591.,77.,19.),(1540.,547.,87.,27.),(1599.,491.,113.,26.)]):
  unit(x,y,w,h,i%2,i%5==0 or i in (13,16),i)
 for j,(x,y,w,h) in enumerate([(85,779,17,67),(309,783,18,85),(348,764,21,99),
                                 (487,800,18,73),(813,786,18,78),(953,777,14,109),
                                 (1072,749,17,73),(1098,766,14,119),(1317,746,24,89),(1503,638,16,77)]):
  cypress(x,y,w,h,bluebell if j%3 else mix(bluebell,horizon,.63))
 # A cap of chalk separates the scenery and sleepers.
 s,p,n,d=survey(line)
 v.poly(np.vstack((p+(-59.+10.*np.sin(.021*d)+5.*np.cos(.049*d))[:,None]*n,[[2350,-896],[2155,1206],[-97,1254]])),bluebell)
 land(v,line,-41.,C)
@lru_cache(None)
def glitter():
 rng=rseed(20745)
 return [(rng.uniform(-50.,2103.),rng.uniform(813.,1191.),rng.uniform(.21,1),rng.uniform(-8.,9.),rng.uniform(0.,tau),rng.randrange(6))for i in range(101)]
def shorebreak(v,u,line):
 # Ease off the fine foam and wall contrast until the camera settles.
 early=1.-S(u,-.148,.626)
 edge,wall=mix(C,J,.48*early),mix(N,J,.63*early)
 shallows,sea=mix(L,J,.48*early),mix(U,J,.32*early)
 s,p,n,d=survey(line)
 # A steady supporting wall. The foam, backwash and deep water have
 # separate clocks. Only the bay is moving, never the railway bed.
 land(v,line,34.,wall)
 land(v,line,43.,shallows)
 w=8.4*np.sin(.021*d-3.*u)+4.4*np.sin(.032*d-3.37*u+.36)+1.93*np.cos(.073*d-4.72*u)
 foam=66.+w+7.5*np.sin(.008*d-4.03*u)
 land(v,line,foam,edge)
 land(v,line,foam+9.+3.0*np.sin(.145*d-5.4*u),J)
 first=foam+21.+3.3*np.cos(.034*d+2.1*u)
 land(v,line,first,sea)
 second=122.+6.*np.sin(.023*d-2.86*u+.72)+4.1*np.cos(.039*d-.43-4.02*u)
 land(v,line,second,mix(sea,J,.64))
 land(v,line,second+5.,sea)
 land(v,line,269.+24.*np.sin(.013*d+2.15*u)-5.62*np.cos(.041*d-1.37*u),mix(sea,wall,.26))
 far=polygon(np.vstack((shore(line,first+13.),[[2350.,-896.],[2280.,1366.],[-188.,1393.]])))
 far.close()
 with v.at():
  v.clipshape(far)
  for x,y,z,dx,r,j in glitter():
   s=.5-.5*cos(3.2*u+r)
   v.bar(x+u*dx,y+1.94*sin(.030*x-3.061*u+r),z*(16.+67.*s),.0,edge if j>1 else wall,1.2+1.72*z,.24+.61*s)
  for i in range(21):
   y=929.-52.*i
   x=1829.+54.*sin(i*22.5+u*.167)
   v.bar(x,y+u*4.,18.+13.*cos(5.*u+i),-2.1,edge,3.,.51)
def harbour(v,u):
 # The very same silhouettes seen through the window, on the same side
 # of the frame. Close enough that the alternating red stripe survives.
 x=442.+75.*u
 y=1062.+7.*sin(3.81*u)
 with v.at(157.,1082.,.658):
  bay.rock(v,SimpleNamespace(pier=(0.,0.),u=u-.314))
 with v.at(x,y,.783):
  bay.ferry(v,SimpleNamespace(ferry=(0.,0.),u=u-3.543))
