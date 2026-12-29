"""Held smile and easing neckerchief in the final single shot.
Install after the Baysong01 base stack from tide02."""
import shore10_smile
import shore10_fold
from endface import Head

def install():
 if getattr(Head,'_shore10',False):return
 stages=(6,5)
 shore10_smile.wire(stages)
 shore10_fold.wire(stages)
 Head._shore10=True
