from props import *
from cut import *
from curiosity import act
from singalong import daylight

# First chorus. A new exposure on each of the little sounds.
@cue(60.116,'warmprint',1.741,'快照一 • 小狗')
def dog(v,u,d,p):
 if v.t>=62.035:
  from turnleaf import onboard
  return onboard(v)
 daylight(v,u)

@cue(62.716,'cut',.2,'快照二 • 会笑的树叶')
def foliage(v,u,d,p):
 if v.t<63.66:
  from turnleaf import onboard
  return onboard(v)
 if v.t>=63.944:
  from brises import score
  score(v);return
 from sunbranch import chorus
 chorus(v)

@cue(64.274,'cut',.2,'风穿过头发')
def air(v,u,d,p):
 if v.t>=66.631:
  from instamoment import play
  play(v);return
 from brises import score
 score(v)
@cue(67.137,'cut',.2,'取景 • 一秒')
def second(v,u,d,p):
 from instamoment import passing
 passing(v)
@cue(70.558,'cut',.2,'扑向花瓣')
def muddle(v,u,d,p):
 from instamoment import passing
 passing(v)
 v.sing('romantic',1457,415,115,N,'m800',1.24,0,4,how='float',r=4,lead=(.065,.117,.15,.15))
 v.sing('romantic',1249,633,81,N,'m650',1,4,5,how='bloom')
 v.sing('romantic',1548,621,205,R,'m900',1.05,5,how='float',r=-8)
 v.star(1779,767,32*arrive(u,1.53,.44),R,1.,-13.,1.24)
 vf(v,N,R,None,.74*S(u,.0,.241))
@cue(72.731,'flower',.765,'午睡')
def nap(v,u,d,p):
 from daydoze import bedroom
 bedroom(v,u,p)
@cue(75.031,'cottonwind',.895,'风把字吹上床单')
def linen(v,u,d,p):
 if v.t>76.043:
  from sunthrough import light
  light(v);return
 v.all(L)
 v.dot(1449,286,187,P)
 wave(v,u,915,46,927,U,0,132)
 wave(v,u,1042,98,1196,N,0,159)
 flock(v,u,229,141,.66,N,167)
 from clothesline import hang
 hang(v,u)
@cue(76.744,'cut',.2,'暖阳')
def heat(v,u,d,p):
 if v.t<77.473:
  from sunthrough import light
  light(v);return
 from sandthought import tide
 tide(v)

@cue(79.088,'cut',.26,'不去想')
def letgo(v,u,d,p):
 from sandthought import tide
 tide(v)

@cue(81.986,'cut',.55,'把秒针放慢')
def dials(v,u,d,p):
 from sandthought import tide
 tide(v)
@cue(85.194,'redmorning',1.154,'答案在照片里')
def answer(v,u,d,p):
 from seaphoto import answer
 answer(v,u)
