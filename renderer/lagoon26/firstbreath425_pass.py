"""A small smile from the shutter check to the lift at the end of the title.
Keep the sightline, finger, head pose and shutter timing of the incoming reel.
Only the jaw and the corners of the mouth respond, on the original face plate.
"""
from functools import wraps
from paper import S,lerp,shape
import dayeyes
from dayeyes import PEARL,NAVY,LIGHT,RED
import saltprint


def _paint(v,k,u,extra,bend):
    # Keep the original dayeyes.smile ribbons, nose, cheek mask and tooth timing.
    v.oval(611.,423.,19.,40.,PEARL)
    v.curve([(608.7,412.9),(609.9,417.,614.1,419.3,612.1,424.3),
             (612.2,421.,606.4,418.,608.7,412.9)],NAVY)
    with v.at(614.8,463.4,1.,-10.55):
        v.oval(1.,19.,126.,89.,PEARL)
        w=lerp(39.4+7.5*k,30.24,u)+extra
        h=24.3+29.9*k
        f=1.6+3.4*k
        with v.at(-.736*u,lerp(6.68-6.82*k,10.13,u)-9.4*bend,w/47.,3.3212*u,1.+bend):
            def ribbon(before,after):
                return shape(*(tuple(lerp(x,y,u)for x,y in zip(a,b)) for a,b in zip(before,after)),())
            lip=ribbon([(-47.,.23),(-44.,-5.,-14.,-8.8,5.,-7.81),
                        (22.,-7.68,46.,-4.6,48.,.13),(48.8,.26*h,27.,h,4.,h),
                        (-17.,h,-41.2,.61*h,-47.,.23)],
                       [(-47.,-.24),(-28.,6.1,-14.,7.47,1.,7.47),
                        (16.,7.47,35.,4.1,48.,-.44),(40.21,3.97,24.41,11.85,1.,11.85),
                        (-21.84,11.85,-40.76,4.71,-47.,-.24)])
            v.path(lip,NAVY)
            if u>=.992:
                return
            with v.at():
                inside=ribbon([(-45.25,.28),(46.21,.19),(46.8,.26*h,26.,h-1.61,4.,h-1.61),
                               (-16.,h-1.61,-39.65,.61*h,-45.25,.28)],
                              [(-35.,3.3),(35.,3.3),(34.,6.,19.,9.06,1.,9.06),
                               (-16.,9.06,-32.,5.75,-35.,3.3)])
                tooth=ribbon([(-36.6,.356),(-28.,-5.2,16.,-8.68,38.,-.84),
                              (33.,2.83,21.,f+.47,7.,f+.37),(-23.,f+.3,-33.,3.64,-36.6,.356)],
                             [(-17.,6.9),(-14.,8.7,12.,10.2,17.,6.9),
                              (15.,8.15,10.,8.71,5.,8.71),(-11.,8.71,-16.,7.92,-17.,6.9)])
                r=1.-S(u,.128,.645)
                if r>=1.:
                    v.path(tooth,LIGHT)
                elif r>.001:
                    cy=lerp(-1.84,8.14,u)
                    with v.at(.0,cy,.628+.372*r,0.,r):
                        v.c.translate(.0,-cy)
                        v.path(tooth,LIGHT)
                if u>0.:
                    v.clipshape(lip)
                v.clipshape(inside)
                top=lerp(f+2.57+h*.041,12.09,u)
                v.curve([(-48.,top+18.),(-32.,top-5.1,0.,top+1.12,20.,top-1.7),
                         (36.3,top-2.8,41.,top+4.8,43.,top+12.05),(47.,h+2.),(-50.,h+2.),()],RED)


def install():
    old=dayeyes.smile
    if getattr(old,'_firstbreath425',False):
        return

    @wraps(old)
    def smile(v,t):
        n=t*60.
        if not 705.19<n<787.44:
            return old(v,t)
        # Follow the downward glance. Let the second look widen the same
        # closed smile. Ease back to the original line as the camera rises.
        focus=S(n,705.19,723.58)
        answer=S(n,729.44,747.11)
        rest=1.-S(n,757.72,784.88)
        extra=focus*(3.27+6.64*answer)*rest
        bend=focus*(.04+.265*answer)*rest
        return _paint(v,dayeyes.MIRTH(t),focus,extra,bend)

    smile._firstbreath425=True
    dayeyes.smile=smile
    saltprint.flowers.cache_clear()
    saltprint.texture.cache_clear()
