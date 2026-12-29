"""Smooth display envelope, calibrated in 1/120 s intervals against the source."""
from pathlib import Path
import numpy as np
# End the pull-down on the transients. The last 63 ms are deceleration.
FILM_GATE=(88.507,89.287,90.067,90.852,91.247)
PATH=Path(__file__).parent/'music.npz'
with np.load(PATH) as key:
 e=key['e'].astype('float32')/255
 b=key['b'].astype('float32')/150
def bands(t):
 i=min(len(e)-2,max(0,int(120*t)));a=max(0,min(1,t*120-i))
 return e[i]+(e[i+1]-e[i])*a
def hit(t):
 i=min(len(b)-2,max(0,int(t*120)))
 return min(1,float(b[i]))
