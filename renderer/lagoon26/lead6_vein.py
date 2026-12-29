"""Reserve the last warmth for the moment the meteor brushes the blade.
All edges, veins and expressions are still drawn by the original leaf rig.
Install after ns_scene.
"""
START=144.21
CONTACT=144.356
LAG=.155
SPAN=.107
END=144.62
WARM=.367
GLOW=.61

def install():
 from copy import copy
 from paper import S,mix,sat,op,sk
 import laurel,prismdog as dog
 if getattr(dog,'_lead6_vein',False):return
 dog._lead6_vein=True
 class Blade(laurel.Enamel):pass
 cold=dog.PEARL
 gold=dog.tree.SUNNY
 stops=[i/24. for i in range(25)]
 original=dog.dye
 base=laurel.ornament
 # Match both value and slope of the first cool-to-ivory wash.
 u=(START-144.093)/.332
 c0=S(u)
 slope=6.*u*(1.-u)/.332
 def light(x,t):
  delta=WARM-c0
  rising=1.-sat((t-START)*slope/(3.*delta))
  early=WARM-delta*rising**3
  h=CONTACT+LAG*(1.-x)
  return early+(1.-early)*S(t,h,h+SPAN)
 def ink(key,x,t):
  tint=mix(getattr(cold,key),getattr(gold,key),light(x,t))
  if key=='vein':
   h=CONTACT+(1.-x)*.203
   heat=GLOW*S(x,.68,.78)*S(t,h,h+.063)*(1.-S(t,h+.063,h+.147))
   tint=mix(tint,0xfffff8cc,heat)
  return tint
 def dye(q,t,j):
  a,b=original(q,t,j)
  if not j and START<t<END:
   # The stalk uses the colour at the stem. The eyes and blush keep
   # their own original exposure, including the start of the smile.
   q.col=Blade(**{**vars(q.col),**{key:ink(key,0.,t)for key in ('face','vein','dark')}})
  return a,b
 def ornament(v,g,*args,**kw):
  if not isinstance(g,Blade):return base(v,g,*args,**kw)
  paper=copy(v)
  table={}
  inks={g.face:'face',g.dark:'dark',g.vein:'vein'}
  def stroke(path,col,sw=.0,a=1.):
   if sw or col not in inks:return v.path(path,col,sw,a)
   if col not in table:table[col]=[ink(inks[col],x,v.t)for x in stops]
   colors=[op(c,a)for c in table[col]]
   if min(colors)==max(colors):return v.path(path,colors[0])
   p=sk.Paint(AntiAlias=True)
   p.setShader(sk.GradientShader.MakeLinear([(0.,0.),(460.,0.)],colors,stops))
   v.c.drawPath(path,p)
  paper.path=stroke
  return base(paper,g,*args,**kw)
 dog.dye=dye
 laurel.ornament=ornament
