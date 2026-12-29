"""Carry the unique red ink of the dog exposure onto photo 03.
Use the same vector die and slant as the earlier unnumbered print. Draw in
the print's coordinate space before perspective, occlusion or motion blur.
Only the isolated front of photo 03 changes. No retouch of a rendered frame.
"""
import prints
import album

_RADIUS=30.
class _DogStock:
    def __init__(self,v):self._paper=v
    def __getattr__(self,key):return getattr(self._paper,key)
    def flower(self,x,y,r,*args,**kwargs):
        if (x,y,r)==(318,380,26):
            # In firstshore and singalong the paw's local origin is four
            # paper units below the rule. Keep that optical registration.
            return prints.pawseal(self._paper,318.,385.,_RADIUS,-9.,prints.R)
        return self._paper.flower(x,y,r,*args,**kwargs)

def _front(v,i,t=0,bg=prints.C,border=True,num=True,back=False,shadow=False):
    if i==2 and num and not back:v=_DogStock(v)
    return _paper_face(v,i,t,bg,border,num,back,shadow)

def register(radius):
    global _RADIUS,_paper_face
    _RADIUS=float(radius)
    if prints.print2d is not _front:
        _paper_face=prints.print2d
        if album.print2d is not _paper_face:
            raise RuntimeError('The print and album front renderers differ')
        prints.print2d=album.print2d=_front
    album.negative.cache_clear()

def install():register(30.)
