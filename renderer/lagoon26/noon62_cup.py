"""First the forepaw, then her answering glance, then their noses.

Add after the installed reels. Only the distal section of the original
foreleg is animated here. The shoulder, muzzle, expression and supporting
elbow remain on their existing tracks, as in the later album portrait.
"""
from functools import wraps
import skia as sk
from acting_curves import C,S
from paper import shape,pm
from motion_eyes import _surface
import motion

LINE=0xff112341
FUR=0xfffef1e1
SHADOW=0xffec9871

# Isolate the old forepaw as far as the visible lower edge of the jaw.
RIM=shape((568.45,517.26),(598.32,517.26),
          (600.27,526.92,608.48,524.84,618.36,538.14),
          (623.48,544.35,631.9,554.48,640.8,563.98),
          (645.34,612.8),(521.65,612.8),
          (546.25,582.54,554.89,566.81,559.54,549.51),
          (562.46,539.89,564.39,527.69,568.45,517.26),())
OUT=sk.Paint(AntiAlias=True,BlendMode=sk.BlendMode.kClear)

# Her original glance begins at 124.36. Reach just before it.
AIR=C(123.64,1.,123.952,1.,124.117,.871,124.266,.35,
      124.403,.013,124.464,0.,125.981,0.,126.45,.097,126.821,.098,127.551,.08)
WARM=C(123.7,0.,124.231,.0,124.48,.66,124.818,.33,125.16,.71,125.418,1.,
       125.63,.947,126.06,.317,126.445,.205,126.858,.285,127.382,.262)
BRACE=C(123.714,.0,123.982,-.058,124.355,.363,124.637,.21,125.137,.852,125.382,1.,125.787,.723,126.342,.01,126.981,.072,127.525,.15)

def draw(t,out):
    # Independently eased pad, second toe and wrist. Resolve the gesture
    # before the cheek leans in, then keep contact as the forearm yields.
    u=AIR(t)
    x=-8.86*u
    y=15.88*u
    g=.978*WARM(t-.026)
    w=4.23*BRACE(t-.047)
    distal=WARM(t-.101)
    sf=_surface(out)
    canvas=sf.getCanvas()
    x0=600.01+x-.77*g
    y0=532.06+y+.88*g
    x1=622.33+x+.91*distal
    y1=546.48+y+1.04*distal
    x2=615.84+x+.82*g
    y2=533.89+y-.83*g
    body=shape((530.833,613.02),
        (544.13,596.29,554.08+.54*x+.49*w,570.38+.625*y,564.14+x+.26*w,554.88+.86*y),
        (572.67+x+.04*w,541.41+y,586.33+x,528.52+y,x0,y0),
        (605.19+x,530.65+y+.58*g,611.29+x,531.11+y+.09*g,x2,y2),
        (619.46+x+.75*g,536.84+y-.19*g,622.62+x+.96*g,541.99+y+.36*g,x1,y1),
        (628.48+x+.98*g,552.79+y,628.4+x+.31*w+1.51*g,563.91+.964*y,624.5+.86*x+.52*w+1.09*g,573.23+.76*y),
        (616.11+.456*x+.63*w,590.21+.45*y,604.06,593.62,598.37,613.02))
    canvas.save()
    canvas.clipRect(sk.Rect.MakeLTRB(517.,513.,644.,612.))
    canvas.drawPath(RIM,OUT)
    canvas.drawPath(body,pm(FUR))
    low=1.-S(1.,9.84,y-x)
    with_shadow=shape((600.14+x,531.75+y),
        (611.29+x,527.48+y,625.24+x,532.5+y,627.09+x+.77*g,556.12+y),
        (619.37+x,548.51+y+.54*g,614.67+x,539.22+y+1.97*g,600.14+x,531.75+y),())
    if low:
        canvas.save()
        canvas.clipPath(body,True)
        canvas.drawPath(with_shadow,pm(SHADOW,low*(.19+.147*g)))
        canvas.restore()
    canvas.drawPath(body,pm(LINE,1.,4.93))
    canvas.drawPath(shape((x0-.44,y0-1.47),
        (x0-7.82,y0+.04,x0-13.03-.64*distal,y0+10.27,x0-14.18-.89*distal,y0+17.13+.24*g),
        (x0-9.68,y0+8.21-.43*g,x0-3.44,y0+2.82,x0+2.31,y0+.62),
        (x0-.44,y0-1.47),()),pm(LINE))
    canvas.drawPath(shape((x1+1.55,y1-1.65),
        (x1-7.83,y1-5.61,x1-17.79,y1+2.13,x1-19.61+.56*distal,y1+11.04-.43*distal),
        (x1-14.96+.58*distal,y1+3.51,x1-6.57,y1-.28,x1+.47,y1+1.92),
        (x1+1.55,y1-1.65),()),pm(LINE))
    canvas.restore()
    sf.flushAndSubmit()


def install():
    previous=motion.animate_face
    if getattr(previous,'_noon62_cup',False):return

    @wraps(previous)
    def actor(name,t,out,outside,mirrored=False):
        result=previous(name,t,out,outside,mirrored)
        if name=='touch' and 123.643<t<127.87 and not outside(518,512,644,615):
            draw(t,out)
        return result

    actor._noon62_cup=True
    motion.animate_face=actor
