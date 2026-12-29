"""Quiet grip in the fitting room. Append after the Brooch50 layers.

Re-ink only the spaces between the fingers in the fitting cel. The same two
cloth anchors, thumb pads, nails and pressure vectors still belong to the rig.
The little and ring fingers read as one plane turning away behind the pinch.
"""
from functools import wraps

import fitting
import stagebody
from motion_eyes import _surface
from paper import Paper


INK = 0xff172846
SKIN = 0xfffcefdc
HALF = 0xfff5d4ba
ROUND = 0xfffbe7d2
SHADE = 0xffe4a685

# These small islands are internal to each hand. Units are those of the
# rest drawing and the fitting rig deforms them along with the forearm.
CLEAR_L=((179.,801.),(183.,793.,190.,785.,197.,781.),(220.,776.),
         (224.,792.),(214.,803.),(202.,811.),(194.5,818.),
         (189.2,824.4),(187.4,827.5),(182.8,824.),())
CLEAR_R=((759.,769.),(777.,761.,785.,760.,794.,769.),(811.,782.),
         (813.,788.,808.5,806.,804.3,805.),(801.9,803.8,798.,799.,794.,799.1),
         (769.,788.),())

# Keep one broad turn for the hidden fingers and a narrow contact shadow.
UNDER_R=((775.,781.),(781.,770.,790.,777.,801.4,787.),
         (802.4,802.),(787.,787.5),())
UNDER_L=((210.,796.),(204.,790.,195.,797.,186.,809.),(187.,826.),(199.,807.),())

# Two curved indices. Both end in the existing contact with the fabric.
_LEFT=((205.9,795.1),
    (200.5,793.2,191.6,801.4,185.8,807.5),
    (183.2,810.2,185.2,818.8,185.6,827.7),
    (188.6,830.3),(188.,822.,186.1,811.,188.1,809.2),
    (193.6,803.6,201.9,795.,209.7,798.2))
_RIGHT=((780.9,775.8),(786.4,774.,796.8,781.7,801.6,786.3),
    (803.3,787.9,803.4,794.,803.8,805.),
    (801.,804.),(800.6,796.,801.,789.2,799.5,787.9),
    (793.,782.7,786.5,776.7,777.,778.8))

INDEX_L=((211.5,797.),(208.,793.,205.6,792.,201.,791.3),
         (203.3,792.6,204.,793.3,*_LEFT[0]),*_LEFT[1:],
         (210.4,798.2,210.7,798.5),())
INDEX_R=((773.,780.6),(778.,774.,781.2,772.9,786.5,772.5),
         (784.,773.8,782.4,774.7,*_RIGHT[0]),*_RIGHT[1:],
         (776.,780.4,775.1,782.7),())

RETURN_L=((185.,821.5),(189.,820.1),(189.,831.),(186.1,827.6),(185.,821.5),())
MIDDLE_R=((783.,761.),(790.5,761.7,801.,771.8,810.2,780.6),
    (813.,783.3,810.6,796.4,808.5,805.6),
    (807.9,808.5,805.2,811.,801.,813.4),
    (804.1,809.8,805.1,807.5,805.7,804.2),
    (807.6,794.5,810.,784.4,808.,782.4),
    (799.5,773.2,791.6,766.2,783.,761.),())
THUMB_L=((218.1,787.4),(213.7,795.4,209.5,800.2,205.4,803.5),
    (195.3,811.4,191.6,816.3,190.,829.6),
    (186.7,828.7),(187.5,815.2,192.4,809.1,203.8,801.),
    (210.9,795.9,214.9,790.,218.1,787.4),())
THUMB_R=((763.6,772.3),(771.8,778.7,776.9,781.9,781.1,783.2),
    (793.8,787.2,800.,793.6,804.,804.9),
    (801.3,805.7),(797.,796.8,792.7,790.6,780.3,786.4),
    (773.5,784.1,767.2,778.8,763.6,772.3),())


def _clasp(v):
    v.curve(CLEAR_R, SKIN)
    v.curve(CLEAR_L, SKIN)
    v.curve(UNDER_R, HALF)
    v.curve(UNDER_L, HALF)
    v.curve(((778.,780.),(783.7,776.,792.,783.,793.5,789.8),
             (790.,786.9,782.,784.,778.,780.),()), ROUND)
    v.curve(((208.,797.),(204.6,791.,194.,802.7,194.1,807.9),
             (199.,803.2,204.,799.6,208.,797.),()), ROUND)
    v.curve(((793.,790.),(797.,788.5,801.2,793.,802.,798.),
             (802.,803.),(794.,793.),()), SHADE)
    v.curve(((192.,811.),(188.,812.,186.,818.,187.,822.),
             (188.,823.),(193.,813.),()), SHADE)
    v.curve(INDEX_L, INK)
    v.curve(INDEX_R, INK)
    v.curve(RETURN_L, INK)
    v.curve(MIDDLE_R, INK, a=.93)
    v.curve(THUMB_R, INK)
    v.curve(THUMB_L, INK)


def install():
    previous = stagebody.animate_face
    if getattr(previous, '_sprig123', False):
        return

    @wraps(previous)
    def expose(name, t, out, *args, **kwargs):
        result = previous(name, t, out, *args, **kwargs)
        if name == 'fitting' and 7009.54 < t * 60. < 7214.82:
            surface = _surface(out)
            _clasp(Paper(surface.getCanvas(), t))
        return result

    expose._sprig123 = True
    stagebody.animate_face = expose
    # An in-memory viewer may already have the requested time cached.
    if fitting.materials.cache_info().currsize:
        fitting.materials()[1].faceset.time = None
