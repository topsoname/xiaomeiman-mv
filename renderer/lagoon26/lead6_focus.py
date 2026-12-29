"""Keep the moving camera's physical shutter open at three cut-list seams.
Install after each reel's picture modules. No other frame is resampled.
"""
import shutter

# At 60 Hz the first and third integrations end before the listed cut.
# At 181.666 both shots already draw the same shorefocus.towards track.
# The value on either side is the same in the active reel's shutter map.
_EXPOSURES={
 10771/60.:(11,.188),
 10900/60.:(9,.218),
 11061/60.:(13,.366),
}

def install():
 if getattr(shutter,'_lead6_focus',False):return
 previous=shutter.samples
 def samples(t):
  current=previous(t)
  return _EXPOSURES.get(t,current) if current==(1,0) else current
 shutter.samples=samples
 shutter._lead6_focus=True
