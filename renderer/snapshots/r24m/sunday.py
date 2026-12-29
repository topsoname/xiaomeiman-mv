"""The girl holding the cat. Free her sleeve from the scarf.
Both panels of neckerchief fall between them and are hidden by her wrist."""
from paper import *
from softlight import LINE as INK, SKIN
from stagebody import matte
def cloth(v,i=0):
 # Keep all the way up to the inside of the sleeve ink. Beyond it,
 # the cape ends at x1089 y774 and the side seam continues at 996,942.
 aperture=shape((972.,816.),(979.,783.),(1016.,748.),(1048.,750.),
    (1088.9,774.),(1142.,748.),(1261.,754.),(1304.,490.),(1550.,490.),
    (1550.,1033.),(1012.,1033.),(1002.,953.),(992.,947.),
    (960.,906.),(957.,880.),(964.,846.),())
 v.c.drawPath(aperture,sk.Paint(BlendMode=sk.BlendMode.kClear))
 # Continuous garment silhouette under the existing sleeve.
 paper=sk.Paint(BlendMode=sk.BlendMode.kDstOver)
 v.c.saveLayer(None,paper)
 v.curve([(962.,739.),(1036.,732.),(1088.87,774.),
     (1063.1,794.,1046.,805.,1043.,823.),
     (1038.,868.,997.,910.,996.,947.1),
     (983.,948.),(956.,911.),(940.,879.),(956.,800.),()],INK)
 if i==0:
  neck=[(1016.9,768.),(1040.,843.,985.,900.,985.3,940.)]
 elif i==1:
  neck=[(1016.9,768.),(1058.,847.,987.,904.,985.3,940.)]
 else:
  neck=[(1016.9,768.),(1033.,824.,1001.,890.,985.3,940.)]
 v.curve(neck+[(978.,939.),(960.,901.),(966.,883.),
    (976.,845.,1009.,798.,1016.9,768.)],SKIN)
 v.curve([(980.,791.),(979.,757.),(1013.5,740.),
    (1010.,780.,989.,804.,978.,818.),(980.,791.)],SKIN)
 v.curve([(973.,887.),(977.,866.,992.,850.,1007.,824.),
        (999.,848.,978.,871.,973.,887.)],INK)
 v.end()
 v.curve([(965.,868.),(968.,849.,978.,795.,988.,739.),
    (986.,778.,979.,815.,965.,868.)],INK)
 # Let the axillary crease taper into the already drawn sleeve.
 v.curve([(954.,910.),(952.,923.,974.,891.,984.,862.),
    (972.,903.,973.,912.,970.,934.),(954.,933.),()],SKIN)
 v.curve([(945.,918.),(964.,874.,963.,881.,985.,835.),
    (951.,942.),(942.,957.),(945.,918.)],INK)
 v.curve([(968.,865.),(961.,877.,949.,918.,943.,944.),
     (964.,911.,970.,884.,968.,865.)],INK)
 # Continuous return across the side and lower sleeve.
 v.curve([(986.,936.),(991.,926.),(996.37,941.),
      (997.,946.,994.,963.,989.,974.),(984.,963.),()],INK)
 v.curve([(972.,931.),(981.,923.),(985.,920.),
      (986.,939.,989.,948.,982.,966.),
      (973.,966.),()],SKIN)
 v.curve([(951.,941.),(958.,924.,967.,897.,974.,883.),
      (974.,930.),(960.,947.),()],SKIN)
def back(v,img,i):
 v.c.drawImage(img,.0,.0)
 cloth(v,i)
@lru_cache(maxsize=4)
def shirt(i=0):
 return matte(imagefile('touch'),lambda v,img:back(v,img,i))
