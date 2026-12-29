"""Cradle the lens on the thenar and first finger of the left hand.
The short camera body rests on her palm, the ring remains visible."""
from dayblouse import *
from indicate import xy,stamp
HEEL=local(706.,911.,392.)
class Support(Plate):
 def __init__(self,q,mode=0):
  self.q=q
  self.mode=mode
  self.view=q.box
  self.twist=.0
  Plate.__init__(self,move=self.skin)
  self.heel=(self(760.,894.),self(660.,927.))
 def skin(self,x,y):
  # The top of each finger wraps the front of the focusing ring.
  # Its base and the thumb are further from the spectator.
  z=465.-72.*smooth(y,833.,916.)-37.*smooth(x,684.,763.)*smooth(y,840.,755.)
  return self.view(local(x,y,z))
 def edge(self,outer,inner):
  # Close the palm directly onto the two wrist tangents. The support
  # hand and its forearm have one silhouette, including during the lift.
  a,b=self.heel
  path=self.controls([(760.,894.),(752.,867.,778.,839.,768.,799.),
     (761.,780.,756.,762.,748.,745.),
     (742.,735.,724.,732.,714.,731.),
     (705.,731.,705.,742.,711.,750.),
     (715.,757.,723.,763.,730.,767.),
     (733.,778.,736.,796.,731.,806.),
     (723.,828.,692.,838.,677.,838.),
     (654.,836.,632.,833.,614.,828.),
     (603.,825.,588.,814.,577.,804.),
     (570.,797.,560.,799.,561.,807.),
     (562.,817.,570.,822.,575.,829.),
     (566.,825.,564.,832.,570.,841.),
     (573.,846.,579.,852.,588.,857.),
     (582.,857.,583.,865.,594.,872.),
     (599.,875.,604.,878.,612.,880.),
     (610.,887.,621.,892.,626.,894.),
     (645.,904.,654.,920.,660.,927.)])
  path[1]=(*xy(a+outer*24.),*path[1][2:])
  path[-1]=(*path[-1][:2],*xy(b+inner*21.),*xy(b))
  return [(*control[2:4],*control[:2],*dest[-2:])for control,dest in zip(path[:0:-1],path[-2::-1])]
 def ink(self,v):
  self.mark(v,[(572.,826.),(585.,836.,599.,845.,615.,849.),
     (633.,852.,661.,857.,677.,867.),
     (647.,856.,628.,859.,607.,851.),(590.,846.,574.,832.,572.,826.)])
  self.mark(v,[(584.,854.),(593.,858.,605.,866.,621.,869.),
     (641.,871.,648.,876.,654.,880.),
     (634.,872.,618.,877.,596.,867.),(586.,861.,587.,859.,584.,854.)])
  self.mark(v,[(719.,825.),(730.,816.,734.,805.,733.,787.),
     (739.,805.,734.,819.,719.,825.)])
  self.mark(v,[(608.,878.),(623.,883.,641.,888.,650.,899.),
     (637.,891.,617.,886.,608.,878.)])
  self.mark(v,[(711.,734.),(717.,741.,728.,747.,731.,742.),
      (733.,740.,732.,738.,732.,737.),
      (736.,744.,728.,750.,711.,734.)])
  self.mark(v,[(563.,804.),(568.,811.,579.,817.,580.,809.),
     (581.,815.,574.,820.,563.,804.)])
