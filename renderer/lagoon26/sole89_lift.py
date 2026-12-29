"""Foot contact in the fitting-room cel, registered in the local floor plane.

Use the same transform and exposure as spool.plate and opalturn45.front.
The model holds both soles still while she tests the hem. Only their parent
moves. One low wash joins the footprints and each sole casts one tapered
shape, shallower under the arch and denser against the heel and toes.
"""
import spool
from paper import N, op, shape, sk

GROUND=((809.68,1015.12),
        (809.68,1007.27,882.43,1003.79,935.19,996.91),
        (958.67,993.85,982.72,986.37,1002.78,986.37),
        (1035.04,986.37,1126.92,1004.53,1126.92,1014.96),
        (1126.92,1023.4,1042.76,1028.95,966.89,1028.95),
        (884.15,1028.95,809.68,1023.54,809.68,1015.12),())
FRONT=((869.4,1018.52),
       (869.56,1015.08,882.4,1011.42,897.08,1011.25),
       (913.4,1011.06,925.87,1013.51,930.12,1016.53),
       (938.3,1022.35,918.71,1025.95,903.14,1025.95),
       (883.55,1025.95,869.21,1022.72,869.4,1018.52),())
SIDE=((990.25,991.32),
      (990.84,989.41,997.48,989.15,1002.22,990.08),
      (1009.48,991.5,1015.12,993.46,1017.67,995.22),
      (1022.14,998.28,1025.82,999.56,1028.63,1000.13),
      (1032.75,1000.97,1038.57,1004.82,1042.75,1005.42),
      (1051.1,1006.62,1086.89,1003.65,1094.78,1008.13),
      (1102.39,1012.45,1087.05,1017.29,1070.52,1017.08),
      (1052.39,1016.85,1044.28,1011.37,1034.21,1005.91),
      (1025.13,1000.99,1022.51,1001.36,1012.26,999.58),
      (1002.07,997.81,989.26,994.52,990.25,991.32),())
LEFT=((.0,.089),(.153,.151),(.31,.184),(.535,.199),(.705,.181),(.883,.136),(1.,.086))
RIGHT=((.0,.106),(.125,.176),(.22,.195),(.257,.18),(.336,.062),(.375,.057),
       (.443,.097),(.532,.161),(.673,.194),(.79,.197),(.886,.175),(1.,.11))


def tint(v,lines,x0,x1,stops):
    paint=sk.Paint(AntiAlias=True)
    wash=sk.GradientShader.MakeLinear([(x0,0.),(x1,0.)],
                [op(N,y)for _,y in stops],[x for x,_ in stops])
    paint.setShader(wash)
    v.c.drawPath(shape(*lines),paint)


def shade(v):
    # Compose all three shapes in the same local film layer on the way
    # in, in the fitting hold and on the way out. The host switches its
    # paper stock twice, and separate alpha roundings would mark the hold.
    v.c.saveLayer(sk.Rect.MakeLTRB(805.,982.,1132.,1034.),None)
    try:
        v.curve(GROUND,N,0.,.06)
        tint(v,FRONT,869.4,931.82,LEFT)
        tint(v,SIDE,990.25,1096.68,RIGHT)
    finally:
        v.c.restore()


def install():
    prev=spool.shade
    if getattr(prev,'_sole89',False):
        return

    def local(v):
        if 7010. < v.t*60. < 7220.:
            return shade(v)
        return prev(v)

    local._sole89=True
    spool.shade=local
