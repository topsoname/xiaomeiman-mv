"""Cat acting. Draw a slow blink, then let the muzzle reach her nose.
The further ear follows a few frames late. The paw remains on her chin.
The two silhouettes use independent foreground plates during contact.
"""
from functools import lru_cache
from math import radians,cos,sin
import numpy as np
import skia as sk
import cv2
from acting_curves import C,S,MOUTH
from acting_ink import erase,fill,oval,INK,MELON,TOOTH
CLOSE=C(123.72,.028,124.17,.038,124.33,.07,124.61,.98,124.74,1,125.96,1,
        126.27,.42,126.51,.34,126.82,1,127.98,1,
        194.27,.31,194.86,.13,195.19,.16,195.44,.42,195.66,1,
        196.63,1,197.34,1,197.5,1)
LEAN=C(123.73,-.74,124.28,-.56,124.63,-.19,124.97,.55,125.24,.97,125.61,1,125.83,.76,126.31,.18,
       126.57,.03,127.11,.27,127.93,.33,194.27,-.61,194.92,-.23,195.43,.61,195.77,1,196.12,1,
       196.37,.72,196.85,.13,197.31,.41,197.49,.37)
ACKNOWLEDGE=C(194.295,.037,194.739,.018,194.819,.24,194.944,.604,195.004,.566,
              195.202,.127,195.31,.173,195.455,.536,195.609,1.,197.265,1.,197.481,.207,197.63,.055,198.103,.072,
              198.265,.137,198.45,.97,198.692,1.,199.234,1.)
def purr(c,t,out):
    # A half blink, one last look at her nose, then the slow smile.
    erase(c,out,'touch_eye',(427,471,493,519))
    z=ACKNOWLEDGE(t)
    c.save()
    c.translate(462.,497.)
    c.rotate(-28.)
    a=S(.315,1.,z)
    w=15.05+9.64*a
    top=17.32*(1.-z)+13.93*a
    base=17.32*(1.-z)-6.75*a
    y=4.87*z+1.65*a
    path=fill(c,INK,(-w,y),
           (-w*(1.-.36*a),y-top*1.399,w*(1.-.336*a),y-top*1.309,w,y),
           (w*(1.-.38*a),y+base*1.351,-w*(1.-.47*a),y+base*1.29,-w,y))
    if z<.765:
        c.clipPath(path,True)
        v=S(.765,.34,z)
        oval(c,4.03,y-top*.412-2.1*a,4.05*v,6.02*v,19.,TOOTH)
        b=S(.655,.22,z)
        if b:oval(c,-6.89,3.11+.48*z,1.79*b,2.41*b,-7.,TOOTH)
    c.restore()

def blink(c,t,out):
    if t>194.:return purr(c,t,out)
    z=CLOSE(t)
    erase(c,out,'touch_eye',(427,471,493,519))
    c.save()
    c.translate(462,497)
    c.rotate(-28)
    # The oval of a curious look gives way to the original printed arch.
    thick=17.8*(1-z)+3.58*z
    half=14.9+11.2*z
    rise=7.13*z
    path=fill(c,INK,(-half,3*rise*.51),
        (-(1-.18*z)*half,-1.34*thick-1.42*rise,(1-.17*z)*half,-1.34*thick-1.32*rise,half,1.47*rise),
        ((1-.52*z)*half,1.333*thick-.95*rise,-(1-.39*z)*half,1.33*thick-.65*rise,-half,3*rise*.51))
    if z<.83:
        c.save()
        c.clipPath(path,True)
        v=S(.83,.52,z)
        oval(c,4,-7-2*z,4.12*v,5.96*v,19,TOOTH)
        oval(c,-7,3+.12*z,1.83*v,2.44*v,-7,TOOTH)
        c.restore()
    c.restore()
SQUINT=C(145.24,.12,145.586,.02,146.497,.05,146.672,1,146.827,1,
          147.022,.11,147.195,.05,147.496,0,147.837,.04,148.016,1.,148.316,1.)
def sea(c,t,out):
    z=SQUINT(t)
    erase(c,out,'swim_kitten',(401,437,427,468))
    c.save()
    c.translate(413.56-1.65*S(145.59,146.17,t)+1.9*S(147.41,147.84,t),452.11-1.96*S(147.439,147.78,t))
    c.rotate(25.6-5.1*z)
    r=5.04+3.34*z
    d=8.5-6.53*z
    h=2.84*z
    p=fill(c,INK,(-r,h),(-r,-1.336*d-1.61*h,r,-1.336*d-1.61*h,r,h),
                       (.81*r,1.336*d-1.28*h,-.94*r,1.336*d-1.28*h,-r,h))
    if z<.66:
        a=S(.66,.19,z)*(.81+.43*S(147.245,147.407,t)*S(147.8,147.463,t))
        c.clipPath(p,True)
        oval(c,-2.2,-2.98,1.54*a,1.82*a,-17,TOOTH)
    c.restore()

def smile(c,t,out):
    a=MOUTH['cat'](t)
    erase(c,out,'hug_cat',(305,569,380,655))
    c.save()
    c.translate(344,590)
    c.rotate(-21.7)
    dip=4.1+54.6*a
    width=21.4+5.1*a
    if a>.024:
        p=fill(c,INK,(-width,4),(-9,3,-2,0,0,-4),
               (7,3,10,6,width,5),(.965*width,.65*dip,7,dip,0,dip),
               (-8,dip,-.88*width,.61*dip,-width,4))
        c.save()
        c.clipPath(p,True)
        fill(c,MELON,(-width+2,9),(-width+7,9,0,3.5,1,1.5),
             (6,5,13,7,width-2,9),(width-4,.68*dip,6,dip-2,.3,dip-2),
             (-9,dip-2,-width+4,.58*dip,-width+2,9))
        c.restore()
    fill(c,INK,(-32,-6),(-33,-7,-32,-9,-30,-5),
         (-26,5,-8,5,0,-5),(9,5,25,9,32,-4),
         (32,12,9,11,0,0),(-9,11,-31,8,-32,-6))
    c.restore()

def coat(c,mirrored=False):
    """The kitten's right ear carries an ink spot, with a rim of cream fur.
    In the first jump the whole pose is reversed. Bind the mark in the
    unposed ear before the short flicks of the two hinges.
    """
    fur=0xFFFEF1E0
    ink=0xFF162746
    # The near triangular ear. Follow its existing outside contour, leaving
    # one brush-width for the outline and a soft taper into the crown.
    fill(c,fur,(588,265),(619,245,695,221,741,238),
         (771,249,721,364,652,414),(651,366,629,300,588,265))
    if mirrored:
        fill(c,ink,(606,273),(637,256,693,238,729,249),
             (744,255,713,333,661,383),(656,347,639,304,606,273))
    else:
        fill(c,ink,(721,254),(685,263,667,274,643,289),
             (670,294,687,314,695,338),(691,309,674,294,662,287),
             (677,275,695,265,721,254))
        # On this exposure the marked ear is the foreshortened one.
        fill(c,fur,(371,245),(389,204,408,168,426,144),
             (457,163,468,200,472,225),(423,223,390,235,371,245))
        fill(c,ink,(364,248),(373,223,402,170,421,152),
             (433,142,470,191,485,214),(450,210,400,225,364,248))

def leap_blush(c,t):
    # Keep the cheek on top of the independent paint under each lid.
    from paper import Paper
    v=Paper(c,t,1.)
    for x,y,k in ((352.,331.,.824),(484.,372.,1.)):
        c.save()
        c.translate(x,y)
        c.scale(k,k)
        for i in (-1.,0.,1.):
            v.line(10.*i-1.4,-7.,10.*i+1.4,6.4,0xfffa634c,4.45,.919)
        c.restore()

def leap(c,t,out,mirrored=False):
    coat(c,mirrored)
    a=MOUTH['jump'](t)
    erase(c,out,'jump_mouth',(357,321,456,455))
    c.save()
    c.translate(410,332)
    c.rotate(14.7)
    if 70.19<t<73.41:
        # The same little W and three strokes as the rail and viewfinder.
        from harbour import line as smile_line
        from paper import Paper
        v=Paper(c,t,1.)
        c.translate(.0,3.7)
        smile_line(v,.013+.824*a,.928)
        c.restore()
        return
    # Two short mews. The ear flick and the passing paws have independent timing.
    depth=9+108*a
    width=24+12.6*a
    path=fill(c,INK,(-width,9),(-16,10,-6,4,0,-3),
              (11,6,20,10,width,6),(width+3,.35*depth,.49*width,depth,0,depth),
              (-.66*width,depth,-width-3,.49*depth,-width,9))
    c.save()
    c.clipPath(path,True)
    if depth>13:
        w=width-5
        d=depth-4
        fill(c,MELON,(-w,19),(-.77*w,14,-7,10,1,9),
             (10,12,18,15,w,14),(w+3,.5*d,w*.47,d,0,d),
             (-.52*w,d,-w-3,.62*d,-w,19))
    c.restore()
    fill(c,INK,(-37,2),(-38,-1,-36,-2,-34,1),(-29,9,-14,10,0,-3),
         (9,5,27,11,37,1),(40,0,39,3,37,6),(29,17,14,14,0,2),
         (-13,13,-33,14,-37,2))
    c.restore()

@lru_cache(1)
def patch():
    x0,y0,x1,y1=184,365,611,768
    X,Y=np.meshgrid(np.arange(x0,x1,dtype='f'),np.arange(y0,y1,dtype='f'))
    poly=[(191,390),(445,390),(463,427),(475,444),(514,464),(540,468),(552,494),
          (562,510),(563,530),(554,550),(546,576),(533,597),(519,611),(518,629),
          (568,720),(568,755),(191,755)]
    mask=np.zeros_like(X,np.uint8)
    cv2.fillPoly(mask,[np.array(poly,np.int32)-np.array([[x0,y0]],np.int32)],255)
    # Follow the rotation at the base of the neck, tapering to zero on
    # the collar, so that the scarf knot always remains tied to the neck.
    ease=np.clip((Y-534.)/93.,0.,1.)
    influence=1-ease*ease*(3-2*ease)
    return np.s_[y0:y1,x0:x1],mask, X-x0,Y-y0, (X-334)*influence,(Y-623)*influence,influence

_component=None
def cat_mask(p,mask):
    global _component
    if _component is None:
        _,groups=cv2.connectedComponents(np.uint8((p[:,:,3]>0)&(mask>0)),8)
        _component=np.uint8(groups==groups[158,189])*255
    return _component

def approach(out,t):
    q=LEAN(t)
    if t>=197.338:
        q-=.37*S(197.338,197.727,t)+.206*S(197.87,198.512,t)
    if abs(q)<1e-4:return
    region,mask,X,Y,arm_x,arm_y,influence=patch()
    p=out[region]
    mask=cat_mask(p,mask)
    foreground=cv2.bitwise_and(p,p,mask=mask)
    p[mask>0]=0
    theta=radians(-1.31)*q
    # Inverse rigid-body motion in the plane of her profile.
    ax=X+(cos(theta)-1)*arm_x+sin(theta)*arm_y-20.*q*influence
    ay=Y-sin(theta)*arm_x+(cos(theta)-1)*arm_y+1.39*q*influence
    lay=cv2.remap(foreground,ax,ay,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    p[:]=np.minimum(255,lay.astype('uint16')+((p.astype('uint16')*(255-lay[:,:,3:]).astype('uint16')+127)//255)).astype('uint8')
