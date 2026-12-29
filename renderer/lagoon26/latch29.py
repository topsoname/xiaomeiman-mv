"""Review a temporary pencil test by name, in the native drawing stack."""
import crossover as c,accordions
import json
from pathlib import Path
from functools import lru_cache
from paper import polygon
def join(keys):
 @lru_cache(None)
 def on(k):
  q=keys[str(k)]
  path=[(-219.,-158.),(-219.,1025.),(q[-1][0],1025.),*q[::-1],(q[0][0],-158.)]
  return polygon(path)
 c.matte=on
 accordions.negative.cache_clear()
