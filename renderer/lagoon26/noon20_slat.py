"""A trace of bounced light under the lip of the daytime pier.
Affects only the two 3D shin materials, before depth and ink resolve.
"""
from functools import wraps
import numpy as np
import wharf
from paper import rect4,sampler

CUT=(13.,24.,26.)
def light(model,camera):
    x0,y0,f=camera
    bottom=wharf.Seat(camera).uv(0.,1054.,84.)[1]
    for vertices in model.vertices:
        if vertices[0,6] not in (2.,6.):continue
        # Depth of the swinging leg beyond the far plank. The tone is
        # strongest on the face nearest the wood and softens into daylight.
        y,z=vertices[:,1],vertices[:,2]
        far=np.clip((-z-239.)/216.,0.,1.)
        h=y0+(y-y0)/(1.-z/f)-bottom
        x=np.clip((h+4.+far*14.)/79.,0.,1.)
        k=(1.-x*x*(3.-2.*x))*(1.-.172*far)
        k*=np.clip((h+62.)/31.,0.,1.)  # No spill above the apron.
        vertices[:,3:6]-=k[:,None]*np.float32(CUT)/255.

def install():
    original=wharf.calves
    if getattr(original,'_noon20',False):return
    @wraps(original)
    def calves(v,cam,scene,t,edge=5.2,window=wharf.WINDOW):
        if scene!='day' or not 55.284<v.t<59.316 or abs(v.t-t-55.034)>.0001:
            return original(v,cam,scene,t,edge,window)
        world=wharf.model(scene,t)
        light(world,cam)
        img=wharf.studio().image(world,edge,window,cam)
        v.c.drawImageRect(img,rect4(*window),sampler('best'),None)
    calves._noon20=True
    wharf.calves=calves
