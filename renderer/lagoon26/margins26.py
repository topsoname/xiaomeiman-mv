"""Carry the short lock past the collar fold on the two extreme poses.
Keep each cut under the moving crossover, in the cel's own coordinates."""
from paper import *
import crossover,slantstep as torso,accordions
from slantstep import PEN,BONE,IVORY,EDGE
from relay import pool
from slantstep import line,ops,penclip,layer
def old(v,t,b):
 # Hold the native open eyes until they close. The lower tresses are
 # independent of the hand so that nothing is erased as the fingers drop.
 if b:
  with v.at():
   penclip(v,'M6 -34 L1310 -34 L1310 782 L939 755 L708 769 L705 737 L678 752 L636 777 L574 753 L507 723 L500 775 L484 763 L282 780 L6 784 Z')
   torso.headink(v,t,1)
 else:
  with v.at():
   penclip(v,'M0 -6 L1374 -6 L1374 689 L894 684 L811 689 L769 697 L719 740 L694 732 L683 747 Q663 786 616 770 L507 721 L454 710 L383 696 L340 522 L276 489 L209 505 L177 557 L0 546 Z')
   torso.headink(v,t,0)
  # Back of the hair freed by the fingers of the near hand.
  k=layer(v,0.)
  def f(p,c=PEN):v.path(line(*ops(p)),c)
  f('M165 525 Q61 561 113 611 Q49 578 157 510 L228 486 Q282 478 340 481 Q362 551 358 590 Q343 627 394 648 Q422 670 463 642 Q470 687 499 697 Q443 744 374 696 C319 710 282 667 302 615 C270 636 275 668 298 694 Q249 682 259 578 C173 699 236 739 275 671 Q236 729 190 672 Q152 623 199 551 C168 603 109 648 155 673 C112 663 129 621 189 560 L195 514 Q151 540 180 576 Q149 561 176 524 Z')
  f('M259 625 Q273 562 331 513 Q299 542 259 625 Z',BONE)
  f('M311 604 Q313 566 356 528 Q323 564 311 604 Z',BONE)
  f('M329 604 Q312 665 367 692 Q312 670 329 604 Z',BONE)
  f('M388 653 Q394 678 422 688 Q380 696 388 653 Z',BONE)
  f('M364 620 Q338 666 387 703 Q350 652 364 620 Z',BONE)
  f('M328 508 Q366 512 334 563 Q349 529 376 505 Z')
  f('M243 516 C258 490 304 490 324 455 Q298 501 243 516 Z',BONE)
def far(v,t,b):
 if b:old(v,t,b)
 else:
  with v.at():
   v.clipshape(shape((28.,529.),(111.,523.),(163.,502.),(194.,494.),(185.,525.),
     (182.,549.),(184.,565.),(157.,588.),(131.,628.),(27.,621.),()),True)
   old(v,t,b)
 if b:
  # One cut following the nape. Close the paper pinholes under the curl.
  v.curve([(493.,696.),(505.94,699.42),(507.4,721.,503.3,749.,498.22,775.2),
     (483.,774.),(491.,752.,495.,729.,493.,696.),()],PEN)
  v.curve([(506.2,699.97),(513.7,705.),(516.,764.),(499.92,768.5),(504.,744.,505.,722.,506.2,699.97),()],BONE)
  v.curve([(482.,724.),(480.,742.,490.,752.,484.8,774.),
     (499.,783.,500.,746.,501.,724.),()],PEN)
  v.curve([(479.,778.),(495.,768.,511.,770.,534.,774.),
     (516.,773.,503.,776.,496.,782.),(475.,784.),()],PEN)
  v.curve([(706.6,728.),(705.,735.,702.,747.,698.,761.),
     (710.,746.,713.,738.,715.,729.),()],PEN)
 else:
  # Continue the long forelock below the holdout at y=546.
  f=3.7*sin(4.783*(t-188.291))+1.37*sin(6.283*t)
  v.curve([(238.,460.),(224.,494.,167.,493.,135.,516.),
     (96.+f,537.,64.+f,588.+f,113.+f,611.+f),
     (80.+f,578.+f,113.+f,531.,169.,521.),
     (196.,516.,224.,510.,241.,486.),()],PEN)
  v.curve([(189.,494.),(160.,523.,151.+f,549.,177.,575.),
     (155.+f,536.,174.,528.,208.,499.),()],PEN)
  # A continuous inner edge from the cheek towards the blouse.
  v.curve([(485.,711.),(509.,709.),(515.7,725.),(531.1,781.),(492.,744.),()],PEN)
  v.curve([(505.8,701.67),(523.,713.),(541.,771.),(537.6,821.1),
    (527.63,781.82,516.4,731.32,505.8,701.67),()],BONE)
def install():
 if getattr(crossover,'_lasting',False):return
 crossover._lasting=True
 crossover.far=torso.far=far
 crossover.matte.cache_clear()
 accordions.negative.cache_clear()
