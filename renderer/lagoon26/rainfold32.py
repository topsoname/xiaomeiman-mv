"""Only the window below the cloud is on the rain truck.
The old drawing held the *sun* on that moving sky plane for its
first 125 ms. A sliver broke free on the far side of the cloud for
three frames even though the sun was completely occulted at 31.651.
Release the far card on full cover, well before the foreground tilts.
"""
import thunderhead as th
RELEASE=32.357
def install():
 before=th.red
 def sun(v,t):
  if t>=RELEASE:return
  return before(v,t)
 th.red=sun
