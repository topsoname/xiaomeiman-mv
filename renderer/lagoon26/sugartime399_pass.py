"""Finish setting the second red syllable under the still closed hand.

Shorten the lead-in by three exposures. Return to the original easing before
the blue portrait wipes the type. No change in the hand, petal or candy rig.
"""
from functools import wraps
from paper import Paper,S

def install():
 before=Paper.sing
 if hasattr(before,'_sweet399'):return
 @wraps(before)
 def word(self,key,*args,**kw):
  f=60.*self.t
  if (key=='candy' and 2229.5<f<2249.65 and len(args)>=8
      and args[6:8]==(5,7) and kw.get('lead')==.178):
   kw['lead']=(.178,.178+.050*S(f,2249.65,2240.25))
  return before(self,key,*args,**kw)
 word._sweet399=before
 Paper.sing=word
