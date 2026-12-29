"""A breath before xiao. Keep the unpainted line smile, then open on
the long vowel and let the lower eyelid rise with the cheek.
"""
from acting_ink import fill,oval,TOOTH,MELON,INK
from acting_curves import Curve
from paper import S

# Breath, consonant, open vowel, taper off. The second word has less
# weight, then she throws her head back for the longer last vowel.
BREATH=Curve(196.9,0.,197.162,0.,197.299,.112,197.375,.15,197.461,.04,
       197.558,.184,197.702,.891,197.785,.9,197.907,.412,197.979,.149,
       198.036,.206,198.122,.541,198.257,.307,198.332,.249,
       198.415,.516,198.526,.937,198.618,.954,198.751,.697,
       198.844,.349,198.983,.129,199.129,.023)
SMILE=Curve(196.881,0.,197.206,0.,197.358,.185,197.541,.661,
            197.721,1.,197.958,.68,198.157,.759,198.316,.669,
            198.543,1.,198.737,.92,198.992,.521,199.143,.321)
CHEEKS=Curve(197.388,0.,197.479,.3,197.717,1.,197.925,.775,198.108,.88,
             198.263,.823,198.543,1.,198.707,.967,198.951,.61,199.191,.31)
def exhale(c,t):
 a=BREATH(t)
 k=SMILE(t)
 c.save()
 w=15.85+10.17*k
 deep=27.8
 cx=617.+8.28*k+6.82*a
 cy=499.-4.74*k-3.55*a
 c.translate(cx,cy)
 c.rotate(-36.+14.7*k+3.83*a)
 arch=3.56-7.29*k
 base=arch+3.51+(deep-arch)*a
 rim=1.83
 point=fill(c,INK,(-w,0.),(-.96*w,-.87,-.45*w,.89*arch,.025*w,arch),
          (.65*w,arch,.97*w,-.81,w,-.7),
          (.987*w,.29*base,.558*w,base,-.33*w,base),
          (-.88*w,base+.15,-.97*w,.45*base,-w,0.))
 c.save()
 c.clipPath(point,True)
 if a>.02:
  tooth=4.35*S(a,.115,.49)
  lo=base-2.18
  hi=arch+rim
  if tooth>.03:
   fill(c,TOOTH,(-w*.85,hi+tooth),(-.59*w,hi-.13,-.63*w,hi,.01*w,hi),(.56*w,hi,.78*w,hi+.54,.89*w,hi+tooth),
         (.49*w,hi+tooth*1.04,-.58*w,hi+tooth*.91,-.85*w,hi+tooth))
  hi+=tooth+1.43
  mid=hi+.33*(lo-hi)
  if hi<lo:
   fill(c,MELON,(-.87*w,mid),(-.79*w,hi+.08,-.42*w,hi-.79,.01*w,hi),
            (.55*w,hi,.8*w,hi+.16,.848*w,mid-.09*lo),
            (.66*w,.263*mid+.737*lo,.13*w,lo,-.346*w,lo),
            (-.752*w,lo,-.79*w,.719*lo+.281*mid,-.87*w,mid))
 c.restore();c.restore()

def lashes(q,t):
 k=CHEEKS(t)
 happy=(656.,386.,638.,363.,599.,371.,574.,399.)
 return tuple(x+(y-x)*k for x,y in zip(q,happy)),1.+.15*k
