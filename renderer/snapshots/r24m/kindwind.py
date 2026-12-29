"""One wind for the hanging curls, the sailor knot and the lifted sleeves."""
from suncurve import *
# A first breeze before the arms separate, a gust on the arrival, then
# a quieter breath which runs through the tips on the last guitar note.
WIND=K(201.26,.18,202.166,.37,202.726,.16,203.237,.55,203.827,.33,
       204.322,.183,204.821,.376,205.45,.466,205.933,.382,
       206.314,.595,206.854,1.,207.31,.866,207.682,.554,
       208.535,.288,208.922,.371,209.615,.73,210.06,.596,210.84,.328,
       211.35,.191,211.93,.402,212.608,.626,213.11,.392,213.48,.349,
       214.513,.327)
@lru_cache(1)
def spring():
 ts=np.arange(199.*240,215.1*240)/240.
 k=np.array([21.2,14.4,12.68,9.13,7.63,10.35])
 damp=np.array([.662,.607,.536,.492,.471,.58])
 target=np.array([WIND(t)for t in ts])
 pivot=np.array([TILT(t)for t in ts])
 nod=np.array([NOD(t)for t in ts])
 pos=np.ones(6)*target[0]
 speed=np.zeros(6)
 record=[]
 for i,t in enumerate(ts):
  # Each free end follows an elastic root. The distal end remembers
  # the angle of its support, including the turn of the skull.
  turnback=(pivot[i]-pivot[max(0,i-27)])*.09
  head=(nod[i]-nod[max(0,i-52)])*.048
  signal=target[i]+np.array([.0,-.24*head,turnback+.27*head,
        .463*(pos[2]-target[i])+.4*turnback,.52*(pos[3]-target[i])+.392*head,.0])
  dv=k*k*(signal-pos)-2.*damp*k*speed
  speed+=dv/240.
  pos+=speed/240.
  record.append(np.r_[pos,speed])
 return np.asarray(record),ts[0]
def air(t):
 a,j=spring()
 x=(t-j)*240.
 i=max(0,min(len(a)-2,int(x)))
 p=x-i
 return a[i]+p*(a[i+1]-a[i])
SMILE=K(202.195,.247,202.839,.187,203.24,.305,203.693,.449,204.172,.443,
        204.546,.263,204.905,.282,205.69,.521,206.376,.591,206.874,.729,
        207.462,.98,207.952,1.,208.631,.842,209.86,.979,210.68,.868,
        211.27,.849,212.37,.948,213.41,.865,214.416,.897)
