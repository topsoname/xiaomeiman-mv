"""One camera on the pier, from the reflected dancer to the photographer.
Install after any harbour colour treatments. The older postmarks layer
supplies sky, water and ferry, but neither camera nor character needs it.
"""
START=181.666
STOP=188.010
def install():
 import surf6_glass,surf6_case,surf6_quay,surf6_paw,surf6_actor,surf6_pin,surf6_halo,surf6_return
 for layer in (surf6_glass,surf6_case,surf6_quay,surf6_paw,surf6_actor,surf6_pin,surf6_halo,surf6_return):
  layer.install()
