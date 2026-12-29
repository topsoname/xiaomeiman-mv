"""Opt-in only for the small turning postcard. The stamp is an
actual square exposure of the live camera at 164.791 seconds, before
the lyric has been put on the print. No second drawing of the bench.
"""
from paper import Paper
import voyage_photos as photos
import voyage
class Exposure(Paper):
 def sing(self,*a,**kw):pass
def moonphoto(v,u=1.781):
 k=Exposure(v.c,163.01+u,v.k)
 # The old contact occupies (-216,-246)..(216,186) on the stock.
 # Register the upper and lower edges on the native film gate.
 with k.at(0.,-30.,.4):
  k.c.translate(-1296.,-540.)
  voyage.pier(k,u,3.13,u/3.13)
def install():
 if photos.moonphoto is moonphoto:return
 photos.moonphoto=moonphoto
 photos.memory.cache_clear()
