"""Scoped lighting for the moving jaw while passing the cat.
Use after heldbreath and summerreel. No exposure, caption or print edits."""
from paper import *
import cut,heldbreath as hb,arcface,bluehour as bh,lowtide as drop
from indicate import xy
A=198.874
B=201.441
CLOSE=201.44
def mount(key,face,detail):
 stamp='_nacre6_'+key
 if getattr(cut,stamp,False):return
 before=cut.draw
 def exposure(v):
  if not A<=v.t<B:return before(v)
  base=hb.Face
  artist=bh.ink
  def ink(p,t):
   artist(p,t)
   if 199.071<t<CLOSE:detail(p,t)
  try:
   hb.Face=face
   bh.ink=ink
   return before(v)
  finally:
   bh.ink=artist
   hb.Face=base
 cut.draw=exposure
 setattr(cut,stamp,True)
def pigment(v,path,col):
 # Paint returned by paper.pm is cached. Use a private blend state.
 p=sk.Paint(AntiAlias=True,Color=int(col),BlendMode=sk.BlendMode.kSrcATop)
 v.c.drawPath(path,p)
INK=0xff162749
LIGHT=0xfffdf0e1
def apricot(t):
 u=S(t,199.234,199.746)
 return mix(0xfff7c8a9,0xfff6d3bc,u)
def cheek(v,t):
 # Coordinate space of the animated material, before the joint turns.
 shade=apricot(t)
 half=bh.PITCH(t)
 pigment(v,shape((485.,892.),(534.,865.,581.,837.,621.,807.),
        (623.,810.,626.,812.,629.,817.),(589.,870.,553.,932.,522.,952.),
        (511.,953.),(506.,935.,501.,923.,495.,913.),(485.,909.),()),LIGHT)
 cast=shape((490.,905.),(531.,884.,571.,853.,605.,834.),
        (563.,866.,548.,896.,526.,914.),
        (518.,921.,510.,928.+.56*half,501.,926.+.55*half),
        (496.,917.,493.,913.,490.,905.),())
 pigment(v,cast,shade)
 jaw=shape((445.,894.),(456.,900.5,463.,905.,472.,905.),
           (484.5,905.,494.4,899.3,520.4,884.4),
           (557.4,862.5,599.1,831.8,631.,804.),
           (631.,812.3),(600.,838.,559.,870.,523.4,891.1),
           (495.3,907.04,487.55,913.2,472.,913.4),
           (461.,913.2,455.6,909.4,445.,903.3),())
 # Maintain a single, continuous contour into the existing side line.
 edge=shape((485.,905.),(495.,903.,497.,915.,502.,927.),
            (505.,936.,508.,943.),(501.,946.),(485.,911.),())
 pigment(v,edge,INK)
 pigment(v,jaw,INK)
class Turn(arcface.Face):
 def suit(self):
  # Hidden hair under the nape. Covers the moving gap between the two
  # curls, without touching the paper outside the contour.
  q=self.path('M1320 502 L1496 532 Q1476 618 1462 678 L1334 685 Z',
   'M1219 569 L1415 621 Q1375 751 1324 838 L1252 843 Z',
   self.coat,lift=-3.)
  self.v.path(q,self.dark)
  return super().suit()
 def path(self,a,b,*args,**kw):
  p=super().path(a,b,*args,**kw)
  if a.startswith('M1048 1152 C1129'):self.shirtline=p
  if a.startswith('M1252 685 C1293'):
   self.neck=p
   q=super().path('M1275 838 L1379 803 L1370 895 L1271 932 Z',
       'M1008 933 L1133 895 L1136 1001 L1009 1008 Z',self.coat)
   with self.v.at():
    self.v.clipshape(self.shirtline)
    self.v.clipshape(q)
    self.v.path(self.shirtline,self.dark,22.,S(self.u,.174,.365))
  return p
 def draw(self,a,b,c=None,*args,**kw):
  # Both loose curls are carried by the windward contour below.
  if a.startswith(('M1412 481','M1474 591','M1367 517')):return
  if a.startswith('M1155 266 C1085'):
   a=a.replace('L1268 685','Q1261 699 1268 685')
   b=b.replace('C896 813 993 859 1039 862 L1140 787',
    'C927 813 958 858 995 852 Q947 848 948 774')
  if a.startswith('M1175 485 C1175'):
   b=('M877 548 C890 713 963 863 1050 871 Q1018 865 1016 828 '
        'C1039 846 1059 857 1083 858 Q1082 790 877 548 Z')
   with self.v.at():
    self.v.clipshape(self.neck,True)
    return super().draw(a,b,c,*args,**kw)
  if a.startswith('M1519 174 C1727'):
   # Each pair of curl tips and hollows must correspond across the
   # turn. Unmatched tangents previously made a cusp about halfway.
   b=(b.split(' C1333 851 1294')[0]+
      ' C1323 861 1302 867 1288 850 Q1263 866 1217 841 Q1281 867 1305 784'
      ' C1297 809 1266 824 1233 810 Q1295 808 1321 711 L1250 332 Z')
  if not a.startswith('M1235 709 L1282'):return super().draw(a,b,c,*args,**kw)
  # This shaded patch is clipped by the neck, then concealed by the
  # turning cheek. Its deepest point rises by the time she faces camera.
  v=self.v
  h=self.path('M1215 674 C1298 652 1341 665 1379 620 C1357 685 1322 730 1293 731 Q1247 723 1215 674 Z',
    'M1043 811 C1101 801 1187 764 1274 709 C1181 797 1126 862 1096 867 Q1063 875 1043 811 Z',
    self.turn,roundness=.254,lift=2.)
  with v.at():
   v.clipshape(self.neck)
   v.path(h,apricot(v.t),.0,S(self.u,.039,.432))
  v.path(self.neck,self.dark,6.98)
def install():mount('cut',Turn,cheek)
