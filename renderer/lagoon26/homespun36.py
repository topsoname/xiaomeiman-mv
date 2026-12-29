"""Complete the transfer from the passing pin to the character cel.
At the registration point the same material stays in light throughout."""
import calico36 as cloth
import shore9_enamel as pin
from paper import S
def install():
 if getattr(pin,'_homespun36',False):return
 cloth.install()
 source=pin.paint
 def transfer(v,t,small,gain=1.,version=3):
  if not small and 123.956<t<124.345:
   gain=max(gain,S(t,123.956,124.032))
  return source(v,t,small,gain,version)
 pin._homespun36=True
 pin.paint=transfer
