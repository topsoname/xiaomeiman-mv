"""Expose only daylight negative 05 from the updated whale, at its original angle.

Attach after sunprints26 and the reel-specific paper layers. No actor hook.
All three presentations still use the one frozen, footprint-sampled print.
"""
from copy import copy
from math import sin
import sys

from paper import mix
import sunprints26 as stock
from shore61_scene import pose


def _expose(whale):
    # The still uses a pitched view from the inlet. Keep its camera, its
    # clock, and the bright near blade. Hold the blue of the far blade at
    # the daylight stroke's highest density so it reads on the tiny card.
    w=copy(whale)
    w.v=copy(whale.v)
    density=.814
    meter=density*(.728+.272*sin(w.clock*2.13+1.74+.378))
    colours={
        mix(w.bright,w.mid,meter):mix(w.bright,w.mid,density),
        mix(w.mid,w.low,meter*.96):mix(w.mid,w.low,density*.96),
    }
    original=w.v.path
    def ink(path,c,sw=0.,a=1.):
        return original(path,colours.get(c,c),sw,a)
    w.v.path=ink
    return pose(w)


class _Plate:
    # A private adapter on the print module, never on the live whale.
    _shore62=True
    def __init__(self,source):
        self.source=source
    def __getattr__(self,key):
        return getattr(self.source,key)
    def drawcalf(self,v,t,w):
        if type(w) is stock.Milk and t==41.97:
            w=_expose(w)
        return self.source.drawcalf(v,t,w)


def install():
    if getattr(stock.calf,'_shore62',False):return
    stock.calf=_Plate(stock.calf)
    # The tilted strip may already have requested a lower-resolution tile.
    field=sys.modules.get('reelfield30')
    prints=stock.prints
    for fn in (prints.printglass,prints.masterpixels,prints.print_tile,
               stock.album.negative,getattr(field,'material',None)):
        if hasattr(fn,'cache_clear'):fn.cache_clear()
