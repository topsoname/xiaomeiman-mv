"""Test the placements of a cobalt harbour in both views.
The four corners of every facade and rooftop are projected in perspective.
The window cells are drawn with a salon palette to stay quiet on phones.
"""
from paper import *
import promenade235 as arch
import morninglane235 as drawing
from functools import lru_cache
PARCH=0xfffff5df
RUST=0xffee553b
SHUT=0xff294b7c
INDIGO=0xff2c548b
DEEP=0xff20467a
BLUE=0xff4078b8
GREEN=0xff548fd0
ICE=0xffd9e9f4
FOG=0xffb6d5f0
def stripe(a,n,early):
 layer=a.band
 warm=a.color=='tile'
 near=layer==2 or a.style in ('tower','alto')
 middle=layer==1
 haze=(.18, .115, .058)[layer]
 flip=a.x>960.
 base={'tile':R,'dark':N,'slate':0xff6597d1,'blue':BLUE,'milk':0xff94c0ec,'sky':J}[a.color]
 if a.color=='slate' and layer==2:base=0xff658ed2
 if layer==0:
  main=ICE if a.color=='sky' else 0xffeff4ef
  flank=FOG if a.color=='sky' else 0xffaccde9
  line=0xff9bbfe6
 else:
  main=C if near else 0xffe5eff7
  flank=(0xff94c2eb if near else 0xffa7cef0)
  line=N if near and a.color!='slate' else 0xff588fc8 if near else J
 if n in ('wall','brick'):c=main
 elif n in ('wall_e','brick_e'):c=flank
 elif n=='arch':c=line
 elif n in ('roof','ridge','slope'):c=base
 elif n=='roof_e':c=mix(base,N,.31 if near else .145)
 elif n=='pane':c=line
 elif n=='shade':c=mix(line,flank,.478)
 elif n=='pine':c=mix(BLUE,INDIGO,.281)
 elif n=='gleam' or n=='sol':c=0xffffc875
 elif n.startswith('lip'):c=mix(base,N,.28 if near else .09)
 elif n.startswith('bar') or n.startswith('iron'):c=SHUT
 else:c=flank
 if early and n=='wall_e' and a.x<960.:c=mix(c,X,.15)
 return mix(c,FOG,haze*(.19 if n=='wall' else 1.))
def hedge(v,u,early,b):
 a=b.site
 def pt(x,y,z):
  return arch.view(b.world(x,y,z),u,early)
 def trunk(left,right,wind,height,c):
  # Taper towards small rounded cypress crowns instead of sharp needles.
  dx=.5*(left+right)
  def q(x,h):
   return pt(x+wind*h**2,9.,-(1.-h)*height)
  vec=[q(left,-.85),q(left,.13),q(left,.611)+q(.89*left,.983)+q(dx,1.),
       q(.728*right,1.03)+q(right,.611)+q(right,.192),q(right,-.85),()]
  v.curve(vec,c)
 w=.5*a.w
 wind=2.85*sin(2.51*v.t-a.x*.062)
 trunk(-w,w,wind,a.r,0xff5692d0)
 trunk(-w,.1*w,wind,.922*a.r,0xff477bb8)
def focus(v,u):
 t=v.t
 early=t<10.
 c=drawing.pick
 if c in "0ABCDE":return coarse(v,u)
 for b in arch.scene(c,early):
  a=b.site
  dx=arch.cam(u)*a.spot/120.
  if not -234.<a.x-dx<2168.:continue
  if a.style=='cypress' and c!='F':
   hedge(v,u,early,b);continue
  for name,pts in b.faces:
   v.poly([arch.view(p,u,early)for p in pts],stripe(a,name,early))
 return True
coarse=drawing.village
def install():
 drawing.village=focus
 drawing.install()
