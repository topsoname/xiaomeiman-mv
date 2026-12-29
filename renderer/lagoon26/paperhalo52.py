"""The seventh print. Let the engraving dim behind the opening
before its reflected light clears the right-hand text."""
from paper import S,pt,arrive
import gilt27h as g,heliograph as h,afterglint as ink
from indicate import xy
off=(44.34,59.49)
stroke=(69.23,9.13,1.22)
# Animator's chart, in sixtieths from second 187. The brooch keeps the
# pre-existing cue. The last corner decelerates into the edge of the paper.
chart=(
 (45.06,0.,0.),
 (48.95,109.75939,43.732096),
 (51.08,205.301191,45.559337),
 (53.48,313.92177,44.336092),
 (55.74,408.809901,38.73964),
 (58.32,497.588435,30.48042),
 (60.17,551.027946,28.229297),
 (62.76,628.082321,32.401092),
 (64.78,703.255093,43.89298),
 (67.02,820.041636,59.1497),
 (70.25,1023.237465,62.090181),
 (73.88,1223.523798,47.41057),
 (77.78,1372.290075,28.869789),
 (81.97,1439.,0.))
def small_rays(v,x,y,z,col,angle,amt,width):
 f=v.t*60.-11220.
 if f>=80.98 or not (x==1486 and y==344 and z==124 and angle==-91):
  return original(v,x,y,z,col,angle,amt,width)
 # The middle line belongs to the accented syllable and the two flanks
 # spring off it. Start after the emerging matte has cleared all 3 roots.
 start,duration,skew=stroke
 for j,delay in enumerate((.72*skew,0.,1.46*skew)):
  k=arrive(f,start+delay,duration)
  if k<=0.:continue
  a=angle+(j-1)*23.
  b=(.78 if j%2==0 else 1.)*k
  v.line(*pt(x,y,z*.55,a),*pt(x,y,z*(.55+.45*b),a),col,width*k)

def light(v,t):
 if t<=h.START or t>=g.END:return g.old(v,t)
 c,r=g.gate(t)
 n=t*60.-11220.
 v.all(g.mix(g.N,0xff86baf7,g.LIGHT*S(t,187.814,188.178)))
 if n<off[1]:
  a=1.-S(n,*off)
  if a>0.:
   if a<1.:v.c.saveLayerAlpha(None,round(255*a))
   with v.at(h.CX,h.CY):h.housing(v,t,306.)
   h.beacon(v,t)
   if a<1.:v.c.restore()
 if t<188.01:h.titles(v,t,1.-S(t,187.903,188.009))
 if r>0.:
  g.passlight(v,c,r,t)
  with v.at():
   v.disc(*xy(c),r)
   h.paper(v,t)
  v.dot(*xy(c),r,g.P,S(t,g.FIRST,g.FIRST+.069)*S(t,188.199,188.029),9.3)
 h.arc_light(v,t)
 g.roundel(v,t)

def install():
 global original
 if getattr(g,'_paperhalo52',False):return
 assert h.through is g.reveal
 original=ink.heads
 g.XKEY=tuple((187.+a/60.,r,u*60.) for a,r,u in chart)
 g.END=187.+chart[-1][0]/60.
 g.gate.cache_clear()
 g.SPILL=0.209
 g.LIGHT=0.176
 ink.heads=small_rays
 h.through=light
 g._paperhalo52=True
