"""One turn, two independent actions. Keep the kitten in front of the sailor collar.
The last rise of the laugh tips into a turn led by her eyes and a separate arm descent."""
from paper import *
from indicate import xy
import liftcoat as act, brighten as profile, lowtide as inward, yearbook as book
from moonwake import blend
import os
SPLIT=shape((-40,329),(478,329),(543,357),(569,392),(578,465),(587,555),(592,629),(585,701),(575,740),(502,917),(-40,930),())
STOP=199.083
def kitten(v,t):
 if not 198.60<t<199.639:return
 s=min(t,199.064)
 d,q=profile.sweep(s)
 if t>199.064:
  d0,q0=profile.sweep(199.064)
  d,q=d0,q0
 # Dip her forearms as she breathes in. The tail tip is the last to follow.
 k=S(t,198.724,199.559)
 little=event(t,198.756,.302)
 theta=4.85*sin(pi*k)-2.07*little
 h=82.*k-11.*sin(pi*k)
 drop=480.*k**1.331-9.*little
 mat=act.exposure(s)
 with v.at(d.real+h,d.imag+drop,q*(1.-.087*k)):
  with v.at(393.,546.,1.,theta):
   v.c.translate(-393.,-546.)
   with v.at():
    v.clipshape(SPLIT)
    act.paw.chest(v,mat,act.neckline)
   act.paw.curl(v,clamp(t,198.60,199.224))
def clamp(t,a,b):return max(a,min(b,t))
def near(v,t):
 v.dot(1288.,511.,578.,R)
 d,q=profile.sweep(t)
 bone=act.atlas(t)
 tex=act.exposure(t)
 with v.at(*xy(d),q):
  act.fitted(v,bone)
  with v.at():
   v.clipshape(SPLIT,True)
   act.paw.chest(v,tex,act.neckline)
  act.profile().draw_head(v,tex,bone,t)
def solo(v,t):
 inward.printface(v,t,False)
def two(v,t,base):
 if not (198.699<t<199.639):return base(v,t)
 v.all(C)
 if t<STOP:near(v,t)
 else:solo(v,t)
 kitten(v,t)
 book.letters(v,t)
 book.printcard(v,t)
def install():
 if getattr(book,'_turn',False):return
 book._turn=True
 prev=book.develop
 book.develop=lambda v,t:two(v,t,prev)
