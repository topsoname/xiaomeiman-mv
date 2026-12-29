"""Live camera only. Load after the existing ocular/postmarks or
jetty/floatlight layers in their original reels. The negative for print
five has a separate optional oa_photo.install() entry.
"""
START=151.625
END=171.6
def install():
 import oa_cradle,oa_linen,oa_dawn,oa_skiff,oa_lantern
 import oa_breach,oa_spray,oa_crown
 for m in (oa_cradle,oa_linen,oa_dawn,oa_skiff,oa_lantern,oa_breach,oa_spray,oa_crown):
  m.install()
