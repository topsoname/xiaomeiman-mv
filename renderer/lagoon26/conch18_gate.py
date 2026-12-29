"""Reveal film grain only after the first inward motion begins.
Use the same native kitten artwork and shutter as the preceding still.
The gate remains the sole source of scale and timing. The hand-over
finishes before the corners start to open at 87.616.
"""
import daystrip
import seaphoto as photo
from paper import S
from brises import wash

def install():
    base=daystrip.filmgate
    if getattr(base,'_c18_transfer',False):return
    film=base.__globals__['film']
    def gate(v,t):
        if not 87.526919<=t<87.613:return base(v,t)
        amount=S(t,87.542,87.613)
        if amount>0.:base(v,t)
        with wash(v,1.-amount):
            _,scale,_,y=film(t)
            radius=360.*scale
            v.all(photo.R)
            v.dot(960.,y,radius+19.,photo.C)
            with v.at(960.,y,radius/500.):
                v.disc(.0,.0,500.)
                v.c.translate(-500.,-500.)
                photo.scene(v,photo.SNAP)
            with wash(v,1.-S(t,87.537,87.746)):
                photo.lockup(v,photo.SNAP)
    gate._c18_transfer=True
    daystrip.filmgate=gate
