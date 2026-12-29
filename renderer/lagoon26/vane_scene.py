"""Flight, live harbour print, one turn.
No dependency on other shots' colour or photograph patches. The earlier
negative oa_photo may be installed separately with its own dependency set.
"""
START=173.39
STOP=181.666
def install():
 import vane_flight,vane_ride,vane_calico,vane_port,vane_turn,vane_silk,vane_cel
 for layer in (vane_flight,vane_ride,vane_calico,vane_port,vane_turn,vane_silk,vane_cel):
  layer.install()
