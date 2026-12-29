"""Interlude. Six photographs, nobody behind the camera."""
from prints import *
from cut import *

@cue(87.78,'frameline',.703,'冲洗 · 底片格子里还留着声音')
def filmroll(v,u,d,p):
 from daystrip import whole
 whole(v)
@cue(91.675,'cut',.29,'风翻过六张快照')
def bloomroll(v,u,d,p):
 from daystrip import whole
 whole(v)
@cue(94.785,'page',.43,'她在每一张相片外面')
def inspect(v,u,d,p):
 from lastslot import moment
 moment(v)
def arrest(u,a,b,c):
 # Accelerate only while the paw touches the print. Coast until friction prevails.
 if u<a:return 0.
 if u<=b:return (u-a)**2/((b-a)*(c-a))
 if u<c:return 1-(c-u)**2/((c-b)*(c-a))
 return 1.
def paper_load(u,amount=1.):
 catch=arrest(u,.792,.839,.929)
 release=arrest(u,.997,1.04,1.163)
 weight=S(u,.783,.873)*(1-S(u,.951,1.063))
 return ((-9.7*catch+15*release)*amount,(-16*catch+20*release)*amount,
    1-.006*weight*amount,(-.52*catch+.86*release)*amount)
@cue(96.72,'cut',.2,'空着的一格 · 猫的主意')
def missing(v,u,d,p):
 from imprint import layout,contact
 layout(v,u,paper_load(contact(u)))
@cue(98.354,'pawprint',.59,'一顶会呼噜的帽子')
def laughs(v,u,d,p):
 from dazzle import take
 take(v)
