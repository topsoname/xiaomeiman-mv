"""The last tear carries the flower back to the quiet portrait."""
import tearglass as tear
import wellwater as pond
import dew6_glass as drop
import dew6_plane as surface
import dew6_splash as pool
from indicate import xy
from functools import partial
original=pond.draw

def develop(v,t,Q):
 if t<tear.BREAK or t>=202.655:return original(v,t)
 u=t-tear.LAND
 cam,c=pond.sky(t)
 with v.at(*xy(c)):
  surface.silence(v,t,cam,Q)
  drop.looking_glass(v,t,Q)
  if u<.0:return drop.glass(v,t,Q)
  surface.skyshine(v,cam,t,Q)
  pin=surface.passage(t,c)
  for i in range(3):surface.ridge(v,cam,t,i,Q,pin)
  pool.beads(v,cam,u,Q,False)
  pool.sheet(v,cam,u,Q,True)
  pool.hollow(v,cam,u,Q)
  pool.descent(v,cam,t,Q)
  pool.jet(v,cam,t,Q)
  pool.sheet(v,cam,u,Q,False)
  pool.beads(v,cam,u,Q,True)

def install():
 pond.draw=partial(develop,Q=drop.GLASS)
