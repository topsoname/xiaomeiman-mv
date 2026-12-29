"""Keep the same four hairs turning with the lid from first blink to squeeze."""
import eyelid
import dawneye

def tufts(g,c,co=1.):
    # In the fully open pose both formulas have precisely the same cubic
    # controls. Now all tips foreshorten at the same point as their roots.
    for j in range(4):
        yield dawneye.curve_fan(g,c,j)

def install():
    if getattr(eyelid,'_turnsilk28',False):
        return
    existing=eyelid.upperlid
    def together(v,g,c,ink,co=1.):
        if co<1. or not 50.094<v.t<50.221:
            return existing(v,g,c,ink,co)
        previous=eyelid.fan
        try:
            eyelid.fan=tufts
            return existing(v,g,c,ink,co)
        finally:
            eyelid.fan=previous
    eyelid.upperlid=together
    eyelid._turnsilk28=True
