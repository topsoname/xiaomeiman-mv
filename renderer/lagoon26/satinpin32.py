"""Lacquered petals. Each blue face turns away from the sun; the inner
face takes its light. Use the girth of a real bead in the orthographic
silhouette so a side view never reads like a missing petal."""
import bicolor32 as pat
from flowerturn32 import *
from bicolor32 import use,state
one=cases[2].mod(start=6575.4,last=6612.4,width=.234,loft=6.,slant=5.,belly=11.,turn=-3.1,spread=.526,weight=9.,metal=.653,shadow=.094)
loop=(1.,.0,.25,.5,.75)
cells=[None,cases[4],one,one.mod(rank=loop,width=.286,flip=-1,spread=.647,belly=13.,turn=7.,metal=.77),
 one.mod(rank=circle,width=.292,flip=-1,belly=17.4,slant=7.,turn=5.6,spread=.571,metal=.573),
 one.mod(rank=rise,width=.334,spread=.461,flip=1,belly=9.,slant=8.,turn=2.,loft=-5.,weight=13.,metal=.448,shadow=.098),
 one.mod(rank=wind,width=.264,spread=.493,flip=-1,belly=7.,slant=5.,turn=-8.3,loft=-4.,weight=11.5,metal=.897,shadow=.063),
 one.mod(rank=wind,start=6574.,last=6616.8,width=.311,spread=.467,flip=1,belly=8.5,slant=4.,turn=1.4,loft=7.,weight=14.,metal=.732,shadow=.072),
 one.mod(rank=(.76,1.,.491,.0,.231),width=.268,spread=.47,flip=1,belly=8.,slant=2.,turn=10.,loft=2.,weight=11.,metal=.511,shadow=.053)]
tests=cells
def prepare(spec):pat.prepare(spec)
def install():pat.begin(tests[4])
