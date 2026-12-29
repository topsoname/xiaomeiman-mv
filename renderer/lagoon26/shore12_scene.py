"""Append to Pawseal01 / Ecstatic01 / Inkwell01 at the 60 fps crown insert."""
import motion
import shore12_laugh

def install():
 if getattr(motion,'_shore12',False):return
 shore12_laugh.wire()
 # Workshop usually binds the rig immediately after the complete install.
 # A stills session may already have consulted it while comparing frames.
 if getattr(motion._rig,'cache_clear',None):motion._rig.cache_clear()
 motion._shore12=True
