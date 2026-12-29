"""Reexpose the two warm prints in the rotation from the same actors
and projected glass as their source. Keep the shutter of the host shot."""
def install():
 import shutter,dayframe26,salthouse,voyage_photos,motion
 hold=shutter.samples
 salthouse.install()
 dayframe26.install()
 shutter.samples=hold
 voyage_photos.memory.cache_clear()
 motion._rig.cache_clear()
