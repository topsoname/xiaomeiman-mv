"""HD insert for the two shins on the night pier. Rasterise their cel at
two samples per axis, including the actual offset on the display grid,
then resolve before the plank hides the tops of the socks.
"""
from copy import copy
from math import floor, ceil

import cv2
import numpy as np
from paper import sk
import wharf
import pier7_frame

RGBA = sk.ColorType.kRGBA_8888_ColorType
PRE = sk.AlphaType.kPremul_AlphaType


def region(v, window):
    c = v.c
    m = c.getTotalMatrix()
    x, y, width, height = window
    if pier7_frame.START < v.t < pier7_frame.END and window == wharf.WINDOW:
        x -= 192.
    sx, sy = m.getScaleX(), m.getScaleY()
    tx, ty = m.getTranslateX(), m.getTranslateY()
    clip = c.getDeviceClipBounds()
    left = max(floor(tx+sx*x)-2, clip.left()-2)
    top = max(floor(ty+sy*y)-2, clip.top()-2)
    right = min(ceil(tx+sx*(x+width))+2, clip.right()+2)
    bottom = min(ceil(ty+sy*(y+height))+2, clip.bottom()+2)
    return left,top,right-left,bottom-top,tx-left,ty-top,sx,sy


def install():
    if getattr(wharf,'_pier7_ink',False):
        return
    pier7_frame.install()
    wharf._pier7_ink=True
    old=wharf.calves

    def ink(v,cam,scene,t,edge=5.2,window=wharf.WINDOW):
        if scene!='dusk' or not 162.789 < v.t < 166.124 or abs(v.k-1.)>.001:
            return old(v,cam,scene,t,edge,window)
        x,y,w,h,tx,ty,sx,sy=region(v,window)
        if w<=0 or h<=0:
            return
        rgba=np.zeros((2*h,2*w,4),np.uint8)
        tile=sk.Surface.MakeRasterDirect(sk.ImageInfo.Make(2*w,2*h,RGBA,PRE),
                                         rgba,rgba.strides[0])
        sub=copy(v)
        sub.c=tile.getCanvas()
        sub.k=2.
        sub.c.scale(2.,2.)
        sub.c.translate(tx,ty)
        sub.c.scale(sx,sy)
        old(sub,cam,scene,t,edge,window)
        # Keep transparent edges premultiplied during the box resolve.
        rgba=cv2.resize(rgba,(w,h),interpolation=cv2.INTER_AREA)
        cel=sk.Image.frombytes(rgba.tobytes(),(w,h),RGBA,PRE)
        with v.at():
            v.c.resetMatrix()
            v.c.drawImage(cel,x,y)

    wharf.calves=ink
