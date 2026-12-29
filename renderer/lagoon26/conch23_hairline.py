"""A screen-sized cut of the middle white line on the vermilion mirror.
Keep the existing paper tint, stem widths, voice cues and cap-height hierarchy.
All paths are temporary, with no changes to the stored typeface or glyph cache.
"""
from functools import lru_cache
import paper as p
import vanity

EM=99.
STEP=121.
GAIN=(2.35,2.40,1.60)

@lru_cache(maxsize=3)
def _ink(ch,j):
    # The local Noto Serif SC 600 master uses separate pen strokes.
    # Only move the contours adjacent to seven fine horizontal strokes.
    # Centre dots, solid uprights, lower hook, and curved entry strokes stay put.
    src,cx,cy,_=p.glyph(ch,'m600')
    if (src.countPoints(),len(src.getVerbs()))!=((74,50),(93,61),(138,95))[j]:return None
    pts=src.getPoints(src.countPoints())
    offset=.5*GAIN[j]*256./EM
    k=[.0]*len(pts)
    if j==0:
        # Gradual shoulder into each triangular serif.
        for a in (19,33):
            k[a:a+14]=[-1.,-1.,-.24,-.24,-.22,-.2,-.21,-.12,-.04,.13,.47,.84,1.,1.]
    elif j==1:
        k[0:4]=[-1.,-1.,1.,1.]
        k[4:9]=[-1.,-.96,-.43,-1.,-1.]
        k[27:30]=[-1.,-1.,-.43]
    else:
        # Use less gain around the two small counters.
        k[8:14]=[-1.,-.39,-1.,-1.,1.,1.]
        k[30:32]=[-1.,-.41]
        k[74:77]=[-1.,-1.,-.42]
        k[90]=-1.
        k[110:114]=[-1.,1.,1.,-1.]
        k[130:138]=[-1.,1.,1.,-1.,-1.,1.,1.,-1.]
    out=p.sk.Path()
    out.setFillType(src.getFillType())
    index=0
    for verb in src.getVerbs():
        ix=int(verb)
        if ix not in (0,1,2,4,5):return None
        count=(1,1,2,0,3,0)[ix]
        coords=[]
        if index+count>len(pts):return None
        for i in range(index,index+count):
            coords.extend([pts[i].x(),pts[i].y()+k[i]*offset])
        if ix==0:out.moveTo(*coords)
        elif ix==1:out.lineTo(*coords)
        elif ix==2:out.quadTo(*coords)
        elif ix==4:out.cubicTo(*coords)
        else:out.close()
        index+=count
    if index!=len(pts):return None
    return out,cx,cy

class _Line:
    def __init__(self,v):self.v=v
    def __getattr__(self,key):return getattr(self.v,key)
    def sing(self,*args,**kw):
        v=self.v
        if not (len(args)>=9 and args[0]=='daily' and args[7:9]==(2,5)):
            return v.sing(*args,**kw)
        text,times=p.Q['daily']
        art=[_ink(text[2+j],j)for j in range(3)]
        if any(a is None for a in art):return v.sing(*args,**kw)
        for j,(path,cx,cy) in enumerate(art):
            # Same rise in canvas pixels and same opacity as the main take.
            u=v.t-times[2]-(times[2+j]-times[2])+.15
            if u<=.0:continue
            y=531.+97.*.48*(1.-p.arrive(u,.0,.33))*.511
            with v.at(1457.+(j-1)*STEP,y,EM/256.):
                v.c.translate(-cx,-cy)
                v.path(path,p.C,.0,p.S(u,.0,.135))

def install():
    prior=vanity.words
    if getattr(prior,'_fine_serif',False):return
    def words(v,u):
        if 114.459<=v.t<116.874:v=_Line(v)
        return prior(v,u)
    words._fine_serif=True
    vanity.words=words
