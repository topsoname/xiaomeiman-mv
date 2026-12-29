"""Install the sixth print alone. No change to either of the adjacent shots."""
from paper import *
import petalcatch as cat
import flutter6_pose as pose
import flutter6_sky as sky

def exposure(v):
 sky.air(v)
 sky.floret(v)
 pose.held(v)

@lru_cache(1)
def negative():
 rec=sk.PictureRecorder()
 c=rec.beginRecording(sk.Rect.MakeLTRB(-478.,-478.,478.,478.))
 v=Paper(c,cat.SNAP)
 cat.snap(v)
 exposure(v)
 return rec.finishRecordingAsPicture()

def impression(v):
 v.c.drawPicture(negative())

def install():
 if cat.impression is impression:return
 import prints,album,voyage_photos
 cat.impression=impression
 cat.negative=negative
 for fn in (prints.printglass,prints.masterpixels,prints.print_tile,album.negative,voyage_photos.memory):
  if hasattr(fn,'cache_clear'):fn.cache_clear()
