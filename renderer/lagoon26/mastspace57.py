"""Keep the small horizontal whitecap at the edge of the moon road
from becoming an extension of the pole on the last print."""
from paper import *
import harborsigns28 as port
import accordions as paper, seafold as sea
from lampboat import Board
pick=1
class Wave:
    def __init__(self,v,t):
        self.v=v
        o=paper.right(t)
        x,y,z,b,c,roll=sea.rock(t)
        self.boat=Board(t,b,c)
        self.scale=sea.turn(roll)*z/o.size
        self.origin=complex(x-o.x,y-o.y)/o.size
        self.a=self.on(24.,-123.,0.)
        self.b=self.on(24.,-78.,0.)
        self.k=S(t,193.861,194.035)
    def on(self,*p):return self.origin+self.scale*complex(*self.boat.pt(*p))
    def __getattr__(self,n):return getattr(self.v,n)
    def oval(self,x,y,w,h,col,a=1.,sw=0.):
        if x>115. and 37.<y<54. and w==51.:
            r=min(1.,max(0.,(y-self.a.imag)/(self.b.imag-self.a.imag)))
            p=self.a+(self.b-self.a)*r
            d=x-.5*w-p.real
            # The crest turns to a shorter fleck. Leave the far edge
            # drifting in the same direction as the surrounding ripples.
            q=self.k*(1.-S(d,-7.,39.))
            if pick==1:
                s=.611*w*q
                x+=.5*s
                w-=s
                a*=1.-.483*q
            elif pick==2:
                x+=26.*q
            elif pick==3:
                a*=1.-q
        self.v.oval(x,y,w,h,col,a,sw)
def install():
    if getattr(port.orig.glint,'_quiet57',False):return
    prior=port.orig.glint
    def glints(v,t,cx,j):
        if j and pick and 193.861<=t<194.48:v=Wave(v,t)
        return prior(v,t,cx,j)
    glints._quiet57=True
    port.orig.glint=glints
