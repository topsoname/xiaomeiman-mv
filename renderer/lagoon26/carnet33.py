"""Engraved shutter deck recovered from the calibrated 3-D take.
The lens has its own cue. The shutter, flutes and faceplate all ride on
the rising edge of the same case. They settle before the kitten looks in.
"""
from single33 import *
import single33 as stock
from pathlib import Path
import hashlib,json
from functools import lru_cache
folder=Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
@lru_cache(None)
def plate():
 h=folder/'blender'
 p=h/'Carnet01-curve.json'
 assert digest(p)=='ce3d9a6ce6eb53c144bdbf5a1039fda961a024ae5bc86be0ec3726f4b4c96134'
 src=json.loads(p.read_bytes())
 assert src['margin']>16 and src['projection']<.0001 and max(map(abs,src['gaps']))<.0001
 frames=src['keys']
 assert all(k['f']==103+i*.25 for i,k in enumerate(frames))and len(frames)==195
 return [f['deck']+[x for p in f['flutes']for x,y in p] for f in frames]
@lru_cache(64)
def readout(t):
 g=plate()
 x=max(1,min(len(g)-2.001,240*t-412))
 i=math.floor(x)
 u=x-i
 a,b,c,d=g[i-1:i+3]
 if u==0.:return b
 def hermite(a,b,c,d):
  return b+.5*u*(c-a+u*(2.*a-5.*b+4.*c-d+u*(3.*(b-c)+d-a)))
 return [hermite(*pts)for pts in zip(a,b,c,d)]
def grip(t,k):
 if k!=tests[7]:return setup.pose(t,k)
 if t>2.445:return [324.,190.5,206.,229.4,211.,0.,211.,0.]
 w,h,b,g,p,pa,q,qa=readout(t)[:8]
 if t>=2.287:w=324.
 if t>=2.227:h=190.5
 return [w,h,b,g,p,pa,q,qa]
def glint(v,t,m,parts):
 w,h,_,_,z0,a0,z1,a1=parts
 f=m.room
 if chosen[0]!=tests[7]:return original(v,t,m,parts)
 raw=readout(t)
 finish=S(t,2.309,2.439)
 with v.at():
  mask(v,m,h+5.96-35.*S(t,2.286,2.396))
  for x,width,z,a in [(-110.,75.,z0,a0),(239.,95.,z1,a1)]:
   q=m.p(x+(.882*(w-324.)if x>0 else .0),.0,z)
   b=q.imag;X=q.real;ax=lerp(4.,width*m.pitch,f)
   if z<h-3.:continue
   deck.cylinder(v,q,width,24.,ax,mix(N,U,.083*f),N,1.66*f)
   n=5 if x<0 else 6
   for j in range(n):
    mark=(-28.+j*14.)if x<0 else(-32.+j*13.)
    alpha=1. if x<0 else .67*f
    if x>0:
     # Let a cool glint travel with the plane of the rear dial, under
     # the level of the cream engravings at the focus of the action.
     l=2.136+.012*j
     alpha+=strength[0]*track.e(t,l,l+.077,l+.231)*(.63+.36*math.sin(j*.629))
    if not alpha:continue
    px=lerp(raw[(8 if x<0 else 13)+j],X+mark,finish)
    v.line(px,b+5.+ax*.42,px,b+16.+ax*.42,C,2. if x<0 else 1.8,alpha)
original=stock.wheels
strength=[.38]
def begin(preset):
 stock.active[0]=grip
 stock.wheels=glint
 fallback=deck.machine
 stock.begin(preset)
 wrapped=deck.machine
 def shot(v,t,u,z,r):
  if t>2.453 and t<2.501:return fallback(v,t,u,z,r)
  return wrapped(v,t,u,z,r)
 deck.machine=shot
def install():begin(tests[7])
