"""Continue cloth and photograph motion on eight exact 60 Hz frames.
Use last in the original PaperSail01, Picturewheel01 and Skyboat01 specs.
The shutter pass is independent of the later lead6_focus pass.
"""
import shutter

# The sheet enters via daytide.cross on both sides of the first cut.
# Its second fold uses brine.lift throughout. The photo album spokes
# share eclipse.passage. The harbour card has not reached 'fall' yet.
_EXPOSURES={
 9373/60.:(11,.215),
 9374/60.:(11,.215),
 9468/60.:(11,.196),
 10307/60.:(9,.193),
 10308/60.:(9,.193),
 10403/60.:(7,.188),
 10404/60.:(7,.188),
 10585/60.:(5,.220),
}

def install():
 if getattr(shutter,'_lead6_hem',False):return
 prior=shutter.samples
 def samples(t):
  current=prior(t)
  return _EXPOSURES.get(t,current) if current==(1,0) else current
 shutter.samples=samples
 shutter._lead6_hem=True
