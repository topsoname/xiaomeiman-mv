"""Fastener, slow blink and reply. Register after the original reel's layers."""
import stagebody,fitting,motion
from paper import Paper,S
from motion_eyes import _surface
import shore9_enamel as enamel
import shore9_reply as acting

def paint(a,t,small,mode,gain):
 if gain<=.0001 or not mode:return
 sf=_surface(a)
 enamel.paint(Paper(sf.getCanvas(),t),t,small,gain,mode)

def wire(versions):
 fitting_face=stagebody.animate_face
 touch_face=motion.animate_face
 acting.wire(versions)
 def face(name,t,a,*args,**kw):
  fitting_face(name,t,a,*args,**kw)
  if name=='fitting' and 116.793<t<120.485:
   paint(a,t,True,versions[1],versions[2])
 def near(name,t,a,outside,*args,**kw):
  touch_face(name,t,a,outside,*args,**kw)
  if name=='touch' and 123.956<t<127.292 and not outside(627,129,913,338):
   level=S(t,123.956,124.345)*(1.-S(t,126.277,127.292))
   paint(a,t,False,versions[1],versions[2]*level)
 stagebody.animate_face=face
 motion.animate_face=near
 fitting.materials.cache_clear()
 motion._rig.cache_clear()
def install():
 if getattr(motion,'_shore9',False):return
 wire((6,3,1.))
 motion._shore9=True
