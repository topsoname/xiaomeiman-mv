"""Carry the sky through the ferry layer so its thin rings keep one colour space.
At nightfall the handover is to the plain quay, exactly as at the next exposure.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from functools import wraps
from paper import sk
import harbor6_album as album
import evenfall as dusk
from harbor import watch
receiving=ContextVar('ferry_layer',default=False)
def install():
 sea=album.sea
 old=album.fade
 route=dusk.transfer
 if getattr(sea,'_velvet210',False):return
 @wraps(sea)
 def waves(v,t,*args,**kwargs):
  token=receiving.set(True)
  try:return sea(v,t,*args,**kwargs)
  finally:receiving.reset(token)
 @contextmanager
 def attached(v,k):
  if not receiving.get():
   with old(v,k):yield
   return
  # Black transparent layers round the warm gradients toward grey. Render on
  # the actual previous pass. At full opacity, skip the intermediate texture.
  a=round(255.*min(1.,max(.0,k)))
  if a==255 and v.t>=128.159:
   v.c.save()
  else:
   p=sk.Paint(Alphaf=a/255.)
   opt=sk.Canvas.kInitWithPrevious_SaveLayerFlag
   v.c.saveLayer(sk.Canvas.SaveLayerRec(None,p,opt))
  token=receiving.set(False)
  try:yield
  finally:
   receiving.reset(token);v.end()
 @wraps(route)
 def dock(v,m=3):
  if m==3 and album.B<=v.t<dusk.END+.00001:return watch(v)
  return route(v,m)
 waves._velvet210=True
 album.sea=waves
 album.fade=attached
 dusk.transfer=dock
