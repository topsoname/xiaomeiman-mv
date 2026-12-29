"""Three of the six earlier snapshots return to the dancing girl's side.

The live launch, the flower, its landing and the paper's four fixed planes
remain exactly as exposed. Only the three arriving planes borrow their
emulsions from the first carousel. Insert after the existing shot modules.
"""
from functools import lru_cache,partial
from paper import sk,Paper,C,N,xywh,sampler,pm
import voyage
import prints

# Prior print IDs label the planes, not the subjects. The new numbers are
# the zero-based exposures from the earlier numbered carousel.
_PLATES={5:3,4:4,3:2}

@lru_cache(12)
def _print(index,width):
    # Same scale, inner square and anti-aliased edge as voyage_photos.memory.
    s=sk.Surface(1440,1620)
    c=s.getCanvas(); c.clear(C); c.scale(3,3); c.translate(240,270)
    v=Paper(c,.6,3)
    v.sq(0,0,477,537,N,sw=3)
    with v.at(0,-3.6,.6):
        # Align the centre of print2d's square (-44) at -30 on the paper.
        # Expose its original number and stamp without touching our edge.
        v.clip(-376.,-418.,752.,846.)
        prints.print2d(v,index,border=False)
    plate=s.makeImageSnapshot()
    if width>=1440:return plate
    return plate.withDefaultMipmaps().resize(width,width*9//8,sampler('high'))

def _draw(card,index,v):
    if card.a<=0:return
    with card.plane(v):
        w=max(144,min(1440,round(90*card.footprint*v.k)*8))
        v.c.drawImageRect(_print(index,w),xywh(0,0,480,540),sampler('linear'),pm(C,card.a))

def install():
    if getattr(voyage.swept,'_shoreline173',False):return
    import postmarks,sunprints26,conch17_keepsake,noon29_charm,shore62_print
    for m in (postmarks,sunprints26,conch17_keepsake,noon29_charm,shore62_print):
        m.install()
    stage=voyage.swept
    def trio(u,p):
        for card,width in stage(u,p):
            if card.n in _PLATES:
                card.draw=partial(_draw,card,_PLATES[card.n])
            yield card,width
    trio._shoreline173=True
    voyage.swept=trio
