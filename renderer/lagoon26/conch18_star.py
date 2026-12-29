"""The first outside glint has already begun before the dial gives way.
Carry the original radius curve through its missing leading 160 ms. The
camera, cat and type are left in the hands of their own artists.
"""
import redmorning as dawn
import seaphoto as photo

def install():
    original=dawn.opening
    if getattr(original,'_c18_glint',False):return
    def opening(v,*args,**kwargs):
        original(v,*args,**kwargs)
        if 85.497<=v.t<85.657:
            age=photo.exposure(v.t-dawn.SNAP)
            radius=27.*photo.breath(age,.520-.217,.520,1.)
            v.star(378.,348.,radius,photo.C,1.,0.,1.13)
    opening._c18_glint=True
    dawn.opening=opening
