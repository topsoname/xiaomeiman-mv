"""Wake on the morning ferry. The light stays behind her cornea as
the eyelid opens. The white sky catches the brief tip of each lash."""
from paper import *
import saltshade39 as sea,willow39 as rig,powder39 as brush,dawneye as dawn
track=('WillowEye01','32326c17ea221f36d1347c48c050eda179d5694356f55ca25772a8cdd170df02')
haze=sea.Print(body=.171,base=.115,spread=1.095,hair=.121,amber=.145,guide=1.13,soften=2.51,depth=.814,ink=0xff43639e,cap=.612,multiply=True)
def install():
 if getattr(dawn,'_dawnshade39',False):return
 rig.install()
 brush.night()
 old=dawn.lashes
 def paint(v,t,d,inside=None):
  u=rig.roll(t,rig.model)*S(1.-d.c,.011,.184)*(1.-S(t,155.698,155.877))
  if u<.0005 or not inside:return old(v,t,d,inside)
  def catch(v,t,d):
   inside(v,t,d)
   sea.bounce(v,dawn.guides(d)[1],d,u,haze)
   sea.rim(v,t,d,u,haze,track)
  old(v,t,d,catch)
 dawn.lashes=paint
 dawn._dawnshade39=True
