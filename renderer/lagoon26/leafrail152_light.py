"""The paper leaf, its turn and the album spin already use continuous shots.
The original editorial marks are under those plates. Restore the short
shutter at those marks alone. All strokes still come from their actual
poses. No neighbouring finished frames or dissolved titles.
"""
from functools import wraps
import shutter
times={3763:.199,3856:.21-.013/3.,3857:.21-.026/3.,10403:.188,10404:.188}
def install():
    get=shutter.samples
    if getattr(get,'_leafrail152',False):return
    @wraps(get)
    def samples(t):
        v=get(t)
        n=round(t*60.)
        if n not in times or v!=(1,0) or abs(t*60.-n)>1.e-7:return v
        return 9,times[n]
    samples._leafrail152=True
    shutter.samples=samples
