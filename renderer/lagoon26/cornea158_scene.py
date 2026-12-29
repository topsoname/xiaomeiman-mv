"""Transition from the sleepy eye to the bay. A single uninterrupted move.
Expose the existing cel and camera subframes over 3.15 to 3.37 milliseconds.
The eyelid and sky do not share a fixed blur or any neighbouring frame.
"""
from functools import wraps
from paper import S
import shutter
def install():
    get=shutter.samples
    if getattr(get,'_cornea158',False):return
    @wraps(get)
    def samples(t):
        v=get(t)
        n=round(t*60.)
        if v==(1,0) and 9336<=n<=9349 and abs(t*60.-n)<1.e-7:
            return (7 if n<=9338 else 9 if n<=9343 else 13,.189+.013*S(n,9335.,9350.))
        return v
    samples._cornea158=True
    shutter.samples=samples
