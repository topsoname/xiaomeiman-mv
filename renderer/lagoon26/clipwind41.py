"""From the temple to the wind, on a single taking lens."""
from amberlens41 import sha,read,home,lru_cache,np
import vestige41 as stage
@lru_cache(1)
def plates():
 b=home/'blender'
 data=b/'WindComb01-motion.npz'
 for place,expected in ((data,'ad45183692e3a272da9b1996ab77bd2886176a43b6b6e767e7ca0ddf0caace80'),
   (b/'CitrineRoot41.npy','92545a06e5ec6c1b910dd9174cfb6934e9a5b9706a5f1a3994feb6170c49b770'),
   (b/'TradeWind41.npy','7a95d3aca5753e610b61d00cca5523210bcd6033c2c63c8d397c720b1f93c1ca')):
  if sha(place)!=expected:raise ValueError(place)
 with np.load(data,allow_pickle=False)as src:
  return [src[key].astype(float)for key in ('world','lamp','penumbra','offset','gain')]
def picture(t,k):return [read(r,(t-64.)*240.)for r in plates()[:3]]
def lens(t,k):return [read(r,(t-64.)*240.)for r in plates()[3:]]
def install():stage.act(stage.f.styles[9],picture,lens)
