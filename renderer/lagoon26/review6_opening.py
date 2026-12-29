"""Two isolated shutter dips in FirstLight01 and BlueRain01."""
import shutter
def install():
 if getattr(shutter,'_review6_opening',False):
  return
 previous=shutter.samples
 def exposure(t):
  result=previous(t)
  if t==129/60. and result==(5,.175):
   return 5,.289
  if t==2265/60. and result==(1,0):
   return 5,.1885
  return result
 shutter.samples=exposure
 shutter._review6_opening=True
