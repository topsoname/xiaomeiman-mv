"""Restore the held smile's paper tone before projection in the closing portrait.

Append after dove131_veil. The matte coordinates and all samples are fixed to
the original seamist sheet. The smile, blush strokes, lids and tear remain
the animated marks from the incoming portrait.
"""
from functools import lru_cache

import skia as sk
import bluehour as bh
import raingaze as rg
from paper import shape, sampler


# Only the old, baked smile needs covering. Keep the original cheek bounds.
_SMILE = ((389.,760.),(419.,764.,452.,748.,476.,738.),
          (483.,736.,490.,749.,485.,756.),(464.,771.,420.,787.,395.,781.),
          (388.,779.,383.,773.,389.,760.))
_SWATCH = {
    ((380.,730.),(488.,720.),(499.,780.),(399.,795.),(381.,786.)): (_SMILE,-4,-48),
    ((492.,679.),(522.,631.),(585.,622.),(577.,651.),(552.,680.)): (None,-69,7),
    ((280.,719.),(278.,706.),(291.,681.),(333.,672.),(331.,696.),(311.,718.)): (None,65,-69),
}


@lru_cache(maxsize=1)
def _paper(skin):
    # Bring back only the one-to-four levels of paper missing from the
    # straight lower edge of the forehead cel. Zero coverage above the lids.
    cut = bh.imagefile('seamist').makeSubset(sk.IRect.MakeLTRB(397,784,529,851))
    shade = cut.makeShader(sk.TileMode.kMirror,sk.TileMode.kMirror)
    r,g,b = [(skin >> k & 255)/255. for k in (16,8,0)]
    rise = sk.ColorFilters.Matrix([1,0,0,0,-r, 0,1,0,0,-g, 0,0,1,0,-b, 0,0,0,1,0])
    axis = .187
    length = (624.-565.)/(1.+axis*axis)
    ends = [(425.,565.),(425.+axis*length,565.+length)]
    fall = sk.GradientShader.MakeLinear(ends,[0x00000000,0xff000000])
    fibre = sk.Shaders.Blend(sk.BlendMode.kDstIn,shade.makeWithColorFilter(rise),fall)
    return sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kPlus,Shader=fibre)


def _lay(fill,c,col,*ps):
    if col == rg.SK and ps and ps[0] == (195.,505.8) and ps[-1][-2:] == ps[0]:
        base = fill(c,col,*ps)
        c.drawPath(shape(*ps,()),_paper(col))
        return base

    sample = _SWATCH.get(ps) if col == rg.SKIN else None
    if sample is None:
        return fill(c,col,*ps)
    path,dx,dy = sample
    cover = shape(*(path or ps),())
    c.save()
    try:
        c.clipPath(cover,True)
        c.drawImage(bh.imagefile('seamist'),-dx,-dy,sampler('linear'))
    finally:
        c.restore()
    return cover


def install():
    incoming = rg.clean
    if getattr(incoming,'_linen135',False):
        return

    def clean(c,t,wind):
        # The first few reel frames pass the heldbreath portrait clock.
        if not 199.06 < t < 201.44:
            return incoming(c,t,wind)
        mark = rg.fill
        def ink(canvas,col,*ps):
            return _lay(mark,canvas,col,*ps)
        try:
            rg.fill = ink
            return incoming(c,t,wind)
        finally:
            rg.fill = mark

    clean._linen135 = True
    rg.clean = clean
