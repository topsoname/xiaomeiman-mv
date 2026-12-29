"""The little finger under the peace sign. Install after cuffed26.
The original wrist, two raised fingers, arm motion and timing pass through.
The thumb and little finger flex on the same curve as the original gesture.
All drawing is in the sign's local paper space, before camera exposure.
"""
import cuffed26 as base
import slantstep as actor
from paper import S

def _pads(draw):
    draw(3,
        'M235 745 Q247 698 274 701 Q290 703 318 725 C327 740 339 764 339 773 C337 789 321 786 306 776 Q276 746 239 754 C267 742 301 767 315 778 C326 783 336 781 335 771 Q330 754 315 727 Q280 702 268 704 Q247 712 235 745 Z',
        'M229 760 Q231 701 272 700 Q286 699 316 717 C329 739 342 755 343 766 C345 779 328 788 308 777 Q274 742 229 754 C267 737 282 763 316 775 C325 779 338 783 338 764 Q328 739 313 720 Q287 703 265 704 Q239 710 229 760 Z')
    draw(4,
        'M235 754 Q270 727 279 735 Q303 747 311 759 Q334 791 322 800 Q299 796 263 774 Q245 780 234 781 Z',
        'M229 757 Q249 724 282 733 Q300 741 314 754 Q342 784 324 792 Q298 805 254 772 Q248 772 230 778 Z',
        base.BONE)
    draw(5,
        'M235 754 C252 740 267 730 278 733 C286 735 304 745 312 754 C320 764 331 781 330 791 C330 804 318 805 308 801 C289 795 269 780 255 778 C274 775 299 795 315 798 C325 799 328 795 325 786 C317 766 306 753 289 744 C279 738 272 735 263 739 Q248 746 235 754 Z',
        'M226 759 C240 742 254 729 273 732 C287 733 304 743 314 751 C322 759 336 777 336 784 C336 795 327 800 313 797 C295 792 272 778 255 774 C273 772 300 792 316 793 C327 793 331 790 330 781 C319 761 308 752 290 743 C278 738 268 733 259 737 Q240 742 226 759 Z')
    draw(6,
         'M375 743 Q353 706 339 716 Q328 722 311 726 Q296 736 321 751 Q346 761 366 754 Z',
         'M380 745 Q367 697 343 706 Q332 708 307 721 Q286 736 312 750 Q347 770 371 754 Z',
         base.BONE)
    draw(7,
     'M365 724 C351 714 346 715 338 719 Q307 728 308 734 C312 751 336 756 357 752 C354 755 349 756 344 757 C350 764 359 769 367 772 C356 771 347 764 339 758 Q305 754 304 734 C304 723 318 723 338 714 Q352 709 365 724 Z',
     'M383 720 C372 706 355 704 345 709 Q304 719 304 728 C302 746 332 757 362 751 C359 753 355 755 349 755 C354 761 364 768 370 771 C357 769 348 763 343 757 Q301 754 300 729 C299 719 312 714 343 704 Q365 697 383 720 Z')
    draw(11,
        'M300 799 C318 808 336 826 341 850 C332 826 314 811 300 799 Z',
        'M296 795 C315 803 339 822 345 844 C336 822 314 806 296 795 Z')
    draw(14,
        'M289 685 Q302 682 309 676 Q302 687 289 687 Z',
        'M291 658 Q304 657 312 646 Q306 661 291 661 Z')

def _contact(draw,shade):
    # Run the cast colour along the underside of the finger. The
    # dark crease ends in a point before the hollow of the palm.
    draw(51,
        'M264 779 C286 781 310 806 326 798 C317 817 286 793 277 791 Q268 787 254 796 C264 789 265 785 264 779 Z',
        'M259 774 C280 777 315 802 334 791 C326 809 287 792 274 788 Q262 784 248 793 C258 786 261 780 259 774 Z',
        base.EDGE,shade)
    draw(31,
        'M306 735 C315 747 331 754 350 753 Q347 764 330 764 C319 764 311 751 306 735 Z',
        'M304 726 C311 743 326 752 352 752 Q347 764 326 760 C314 758 306 753 304 726 Z',
        base.EDGE,shade)
    draw(52,
        'M270 781 Q269 789 252 797 Q266 793 275 783 Z',
        'M265 776 Q263 785 247 792 Q258 790 270 779 Z')

def _fold(t,u):
    table={}
    # Same squeeze as the actor. The far knuckles remain still,
    # while the moving fingertip settles slightly after the flex.
    grip=base.CURL(t-.013)*(1.-u)
    strength=1.44*grip
    shade=.738+.124*grip
    def draw(i,a,b,c=base.PEN,alpha=1.):
        modes,pts=actor.knots(a,b,u)
        if i in (3,4,5,51,52,11):
            for position in pts:
                x,y=position
                offset=S(x,238.,324.)*S(843.-y,0.,36.)*S(y,706.,762.)*strength
                position[0]-=2.65*offset
                position[1]+=1.36*offset
                if i in (5,51):
                    k=S(y,755.,785.)*S(x,278.,326.)
                    position[0]-=2.32*k
                    position[1]+=1.1*k
        if i in (6,7,31):
            for position in pts:
                x,y=position
                offset=S(x,380.,344.)*strength
                position[0]-=1.84*offset
                position[1]+=2.37*offset
        table[i]=(actor.line(modes,pts),c,alpha)
    _pads(draw)
    _contact(draw,shade)
    table['nail']=(-1.84*strength,2.37*strength)
    return table

class Relief:
    # cuffed26.sign paints the hand silhouette twice, then fills and inks
    # the ring finger, little finger and thumb in that order. Keep the
    # thumbnail's three source strokes together at the moving nail bed.
    def __init__(self,v,table):
        self.v=v
        self.table=table
        self.i=0
    def __getattr__(self,name):return getattr(self.v,name)
    def stroke(self,i):
        p,c,o=self.table[i]
        self.v.path(p,c,.0,o)
    def path(self,p,c,sw=.0,a=1.):
        i=self.i
        self.i+=1
        if i in (8,9,10):
            with self.v.at(*self.table['nail']):
                return self.v.path(p,c,sw,a)
        if i in self.table:
            if i in (3,5):
                self.stroke(i*10+1)
            self.stroke(i)
            if i==5:
                self.stroke(52)
            return
        return self.v.path(p,c,sw,a)

def install():
    previous=actor.sign
    if getattr(previous,'_coda113',False):
        return
    if previous is not base.sign:
        raise RuntimeError('Install coda113_promise after cuffed26 on its sign drawing.')
    def sign(v,u):
        # CombPrint02 still sees the web at the bottom of the frame.
        # broad() stops drawing the hand at 189.795 s, inside this reel.
        if not 11255.5<v.t*60.<11387.5:
            return previous(v,u)
        return previous(Relief(v,_fold(v.t,u)),u)
    sign._coda113=True
    actor.sign=sign
