"""The rangefinder seen from waist and then eye level. Each ring,
engraving and highlight has a depth on the same camera body."""
from dayblouse import *
import dayfinger as df
from indicate import xy
def inset(m,v,p,w,h,r,c,b=0.,edge=NAVY):
 x,y=p
 a=x+w;l=y+h;k=.5522847498307936
 f=r*k
 return m.paint(v,[(x+r,y),(a-r,y),(a-r+f,y,a,y+r-f,a,y+r),
  (a,l-r),(a,l-r+f,a-r+f,l,a-r,l),(x+r,l),(x+r-f,l,x,l-r+f,x,l-r),
  (x,y+r),(x,y+r-f,x+r-f,y,x+r,y),()],c,b,edge)
def ellipse(m,v,x,y,rx,ry,r,c,b=0.,edge=NAVY):
 k=.5522847498307936
 o=complex(x,y)
 a=d.turn(r)*rx;h=d.turn(r+90.)*ry
 return m.paint(v,[xy(o+a),stamp(o+a+k*h,o+h+k*a,o+h),
    stamp(o+h-k*a,o-a+k*h,o-a),stamp(o-a-k*h,o-h-k*a,o-h),stamp(o-h+k*a,o+a-k*h,o+a),()],c,b,edge)

def camera(v,q):
 # Two shoulders with radiused corners and a gently stepped top plate.
 front=Plate(q.box,428.)
 deck=Plate(q.box,410.)
 back=Plate(q.box,359.)
 back.paint(v,[(502.,673.),(515.,655.),(709.,651.),(738.,665.),
   (738.,826.),(502.,828.),()],DEEP,2.6)
 deck.paint(v,[(677.,662.),(688.,648.),(717.,648.),(730.,662.),()],LIGHT,3.)
 deck.seam(v,[(685.,654.9),(722.,654.9)],2.46)
 inset(deck,v,(573.,648.67),45.9,16.1,4.83,SKIN,3.34)
 for j in range(10):
  deck.seam(v,[(578.+j*3.92,651.),(578.+j*3.92,664.)],.98)
 cap=Plate(q.box,409.)
 inset(cap,v,(511.,658.8),54.2,8.11,3.56,SKIN,3.2)
 ycap=df.CAP+q.drop
 inset(cap,v,(521.,ycap),34.54,10.72-q.drop,2.46,SKIN,2.83)
 for j in range(8):
  cap.seam(v,[(524.7+j*3.93,ycap+2.8),(524.7+j*3.93,657.2)],.911)
 inset(cap,v,(519.53,ycap-.137),37.6,3.23,1.54,RED,.904)
 inset(front,v,(492.6,662.8),249.32,173.1,8.34,DEEP,2.14)
 front.paint(v,[(493.5,709.),(493.5,671.3),(493.5,667.,498.,665.,502.,665.),
    (570.,665.),(574.63,659.),(734.,659.),
    (740.,659.,742.,663.8,742.,667.),(742.,704.),(515.,704.),()],LIGHT,3.66)
 inset(front,v,(682.,668.),41.42,27.1,2.19,DEEP)
 inset(front,v,(631.,668.2),32.,20.7,.76,LIGHT,2.72)
 ellipse(front,v,605.,679.8,5.05,5.05,0.,LIGHT,2.6)
 ellipse(front,v,568.27,716.1,6.61,6.61,0.,LIGHT)
 inset(front,v,(511.,819.02),222.36,10.31,5.15,LIGHT)
 for i,(z,r,c) in enumerate(((429.,69.73,DEEP),(432.,66.05,LIGHT),(438.,62.47,DEEP),
                              (447.,59.14,LIGHT),(453.,53.66,DEEP),(457.,45.05,LIGHT),
                              (459.,43.41,DEEP))):
  f=Plate(q.box,z)
  ellipse(f,v,635.,759.8,r,r,0.,c)
 k=q.lift
 # The sunlight crosses the convex glass a little later than the hand.
 a=-43.5+7.28*k
 glass=Plate(q.box,462.)
 clock=getattr(q,'emulsion',q.t)
 if hasattr(q,'emulsion'):
  from sunfinder import glass as morning
  morning(v,q)
 elif q.t>15.273:
  from glass_view import miniature
  miniature(v,q)
 focus=S(clock,15.23,15.945)
 e=1.-.609*focus-.391*S(clock,15.818,16.077)
 ellipse(glass,v,620.85+3.91*k-8.*focus,735.55+5.66*k-4.3*focus,18.33*e,10.64*e,a,LIGHT)
 ellipse(glass,v,657.05+2.71*k-1.4*focus,778.6+2.13*k+3.8*focus,14.*e,7.99*e,a-1.66,LIGHT)
 y=S(q.t,12.208,12.61)
 g=event(q.t,12.39,.564)
 with v.at(*xy(glass(658.56,741.74)),1.,0.):
  if g>.005:v.star(.0,.0,g*11.27,LIGHT,1.,5.*y,1.2)
SKIN=0xfffff4e5
