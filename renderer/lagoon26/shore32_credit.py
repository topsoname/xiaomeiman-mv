"""A single Chinese byline for the opening card. Append after corona31.

Use the existing lettering pass so the same wave masks both byline and
title. Only this two-word credit and its pair of rules are intercepted.
"""
from functools import wraps
from paper import S,N
import portrait_title,windward

class _Heading:
    def __init__(self,v):
        self.v=v

    def __getattr__(self,name):
        return getattr(self.v,name)

    def line(self,x,y,X,Y,*args,**kw):
        if y==Y==745.:return
        return self.v.line(x,y,X,Y,*args,**kw)

    def word(self,text,*args,**kw):
        if text=='周深':return
        return self.v.word(text,*args,**kw)

    def latin(self,text,*args,**kw):
        if text=='VOCAL':return
        return self.v.latin(text,*args,**kw)

def install():
    previous=portrait_title.lettering
    if getattr(previous,'_shore32',False):return

    @wraps(previous)
    def lettering(v,x,y,scale,t):
        if t<=9.236 or t>=13.32:
            return previous(v,x,y,scale,t)
        previous(_Heading(v),x,y,scale,t)

        # Keep the original entrance, centreline and 13-unit settling motion.
        # Shorter rules let the title's hand-drawn underline dominate.
        a=S(t,9.236,9.757)
        for d in (-1.,1.):
            q=507.+121.*d
            v.line(q,766.,q+90.*d*a,766.,N,4.1,a)
        v.word('周深',507.,764.+13.*(1.-a),82.,N,'m810',1.32,a)

    lettering._shore32=True
    if windward.lettering is previous:windward.lettering=lettering
    portrait_title.lettering=lettering
