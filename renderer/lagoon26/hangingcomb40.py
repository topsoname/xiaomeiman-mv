"""Ink the five petal conics in the same exposure as the near eye."""
from baypin40 import *
import orchard40 as tree
from orchard40 import preset
def linings(q):
 if q.night:
  return ((606.2,134.93,15.68),(579.9,148.42,15.74),(628.61,154.54,16.23),
          (587.,177.34,16.92),(617.,180.,17.21),(603.8,159.1,26.83))
 return ((556.57,167.66,12.54),(537.,180.68,13.15),(574.84,182.92,12.68),
    (543.16,202.88,13.48),(566.27,203.99,13.43),(555.4,187.,19.28))
def foundation(v,q):
 for x,y,w in linings(q):v.dot(x,y,w,0xff152542)
def model(u,q):
 m=tree.transform(u,q);l=tree.lamp(u,q)
 return m,l,tree.shadow(m,l,u,q)
def reflection(v,c,a,m,L,u,q,k):
 # Incidence is evaluated in face space, before the projection onto the cel.
 # A sliver of light on the outward, topmost portion of the facing petal.
 ray=L[:2]*np.array((1.,-1.))
 ray/=np.linalg.norm(ray)
 facing=np.dot(c,ray)/(np.linalg.norm(c)+1.e-8)
 w=k*tree.gleam(u,q)*S(facing,.552,.982)
 if w<.0008:return
 z=a.T@ray;z/=np.linalg.norm(z)
 with v.at():
  v.c.concat(ink.matrix(a,c));v.disc(0.,0.,1.)
  v.c.rotate(degrees(atan2(z[1],z[0])))
  v.curve([(.307,-1.02),(1.52,-.43,1.152,1.011,.392,.944),
         (.982,.309,.998,-.407,.307,-1.02),()],0xffffc561,a=.634*w)
  v.curve([(.684,-.667),(1.,-.434,1.084,.188,.852,.46),
         (.949,-.013,.875,-.413,.684,-.667),()],C,a=.892*w)
def draw(v,t,q,provider=model,shine=1.):
 u=t-q.zero
 foundation(v,q)
 m,l,sh=provider(u,q)
 c,a,g=tree.lenses(m)
 with v.at(*q.xy,q.size):
  shadow=sk.Path()
  for arr in sh:shadow.addPath(pathxy(arr,True))
  v.path(shadow,0xff081735,a=.497*q.ink)
  for i in np.argsort(m[:5,2,3]):
   v.path(ink.covpath(c[i],a[i]),R)
   enamel(v,1.,c[i],a[i],m[i],l,u,q.light)
   reflection(v,c[i],a[i],m[i],l,u,q,shine)
  # An ivory eyelet sits on the common pin; it is partly occluded by
  # a very short red collar opposite the key.
  shadow=c[5]+np.array((.026,.047))
  v.path(ink.covpath(shadow,a[5]*1.092),0xffb22420,a=.55*q.ink)
  v.path(ink.covpath(c[5],a[5]),C)
  v.dot(*(c[5]+np.asarray([-.05,-.073])),.074,WH,.957)

def act(table,provider=model,shine=1.):
 prior=motion.animate_face
 def pin(name,t,out,outside,mirrored=False):
  prior(name,t,out,outside,mirrored)
  if name not in table:return
  q=table[name]
  if not (q.zero-.147<t<q.zero+q.count/60.):return
  if outside(*q.block):return
  surf=motion_eyes._surface(out)
  v=Paper(surf.getCanvas(),t)
  draw(v,t,q,provider,shine)
  surf.flushAndSubmit()
 pin._oring40=True
 motion.animate_face=pin
def install():act({'sail':preset('sail',6),'swim':preset('swim',5)})
